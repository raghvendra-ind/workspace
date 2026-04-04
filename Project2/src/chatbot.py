"""
AI-Powered HR Policy Chatbot
Uses RAG (Retrieval Augmented Generation) to answer questions based on Nestle HR Policy PDF
"""

import os
import numpy as np
from pathlib import Path
from typing import List, Tuple
import gradio as gr

# PDF Processing
from pypdf import PdfReader

# Embeddings and Search
from sentence_transformers import SentenceTransformer
import faiss

class HRPolicyChatbot:
    def __init__(self, pdf_path: str, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the chatbot with PDF document and embedding model.

        Args:
            pdf_path: Path to the HR policy PDF
            model_name: Name of the sentence transformer model to use
        """
        self.pdf_path = pdf_path
        self.model_name = model_name

        # Initialize components
        self.embedding_model = SentenceTransformer(model_name)
        self.documents = []
        self.embeddings = None
        self.faiss_index = None

        # Process PDF
        self._load_and_process_pdf()
        self._create_embeddings()
        self._build_faiss_index()

        print(f"✓ Chatbot initialized with {len(self.documents)} document chunks")

    def _load_and_process_pdf(self):
        """Extract text from PDF and chunk it into smaller pieces."""
        print(f"Loading PDF: {self.pdf_path}")

        reader = PdfReader(self.pdf_path)
        full_text = ""

        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                full_text += f"\n--- Page {page_num + 1} ---\n" + text

        # Split into chunks (roughly 300-400 characters per chunk)
        chunk_size = 400
        chunk_overlap = 100

        self.documents = []
        for i in range(0, len(full_text), chunk_size - chunk_overlap):
            chunk = full_text[i:i + chunk_size]
            if len(chunk.strip()) > 50:  # Only keep meaningful chunks
                self.documents.append(chunk)

        print(f"✓ Extracted {len(self.documents)} text chunks from PDF")

    def _create_embeddings(self):
        """Generate embeddings for all document chunks."""
        print("Creating embeddings...")
        self.embeddings = self.embedding_model.encode(
            self.documents,
            convert_to_numpy=True,
            show_progress_bar=True
        )
        print(f"✓ Created embeddings with shape: {self.embeddings.shape}")

    def _build_faiss_index(self):
        """Build FAISS index for fast similarity search."""
        print("Building FAISS index...")
        self.faiss_index = faiss.IndexFlatL2(self.embeddings.shape[1])
        self.faiss_index.add(self.embeddings)
        print("✓ FAISS index built successfully")

    def search_relevant_docs(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """
        Search for the most relevant documents for a query.

        Args:
            query: User question
            top_k: Number of top results to return

        Returns:
            List of (document_chunk, similarity_score) tuples
        """
        # Encode query
        query_embedding = self.embedding_model.encode([query], convert_to_numpy=True)

        # Search in FAISS index
        distances, indices = self.faiss_index.search(query_embedding, top_k)

        results = []
        for idx, distance in zip(indices[0], distances[0]):
            similarity_score = 1 / (1 + distance)  # Convert distance to similarity
            results.append((self.documents[idx], similarity_score))

        return results

    def build_context(self, query: str, top_k: int = 3) -> str:
        """Build context from relevant documents for the query."""
        results = self.search_relevant_docs(query, top_k)
        context = "RELEVANT INFORMATION FROM HR POLICY:\n" + "=" * 50 + "\n"

        for i, (doc, score) in enumerate(results, 1):
            context += f"\n[Source {i} - Match: {score:.2%}]\n"
            context += doc[:300] + "...\n" if len(doc) > 300 else doc + "\n"

        return context

    def answer_query(self, query: str) -> Tuple[str, str]:
        """
        Answer a user query based on the HR policy document.

        Args:
            query: User question

        Returns:
            Tuple of (answer, context_used)
        """
        # Get relevant context
        context = self.build_context(query, top_k=3)

        # Build response
        response = f"Question: {query}\n\n"
        response += context + "\n"
        response += "\nANSWER:\n" + "=" * 50 + "\n"

        # Simple answer generation based on matching
        results = self.search_relevant_docs(query, top_k=1)
        if results and results[0][1] > 0.3:  # If confidence > 30%
            response += f"Based on the HR policy document:\n\n{results[0][0]}"
        else:
            response += "I couldn't find specific information about this in the HR policy document. "
            response += "Please try asking about:\n- Company policies\n- Benefits\n- Code of conduct\n- HR procedures"

        return response, context


# Initialize chatbot
PDF_PATH = "the_nestle_hr_policy_pdf_2012.pdf"

def load_chatbot():
    """Load or create chatbot instance."""
    global chatbot
    if 'chatbot' not in globals():
        chatbot = HRPolicyChatbot(PDF_PATH)
    return chatbot


def chat(message: str, history: List[List[str]]) -> str:
    """Chat interface function for Gradio."""
    chatbot = load_chatbot()
    response, context = chatbot.answer_query(message)
    return response


def create_interface():
    """Create Gradio interface for the chatbot."""

    with gr.Blocks(title="HR Policy Chatbot", theme=gr.themes.Soft()) as demo:
        gr.HTML("""
            <div style="text-align: center; margin-bottom: 20px;">
                <h1>🤖 Nestle HR Policy Assistant</h1>
                <p>Ask any questions about the HR policy. I'll search the document and provide relevant information.</p>
            </div>
        """)

        with gr.Row():
            with gr.Column(scale=3):
                chatbot_interface = gr.Chatbot(
                    label="Conversation",
                    height=400,
                    show_copy_button=True
                )

                msg = gr.Textbox(
                    label="Your Question",
                    placeholder="Ask me about HR policies, benefits, code of conduct, etc...",
                    lines=2
                )

                with gr.Row():
                    submit_btn = gr.Button("📤 Ask", variant="primary")
                    clear_btn = gr.Button("🗑️ Clear Chat")

            with gr.Column(scale=1):
                gr.HTML("""
                    <div style="background-color: #f0f0f0; padding: 15px; border-radius: 8px;">
                        <h3>📋 Quick Tips</h3>
                        <ul style="font-size: 12px; line-height: 1.6;">
                            <li>Ask about policies</li>
                            <li>Ask about benefits</li>
                            <li>Ask about HR procedures</li>
                            <li>Ask about code of conduct</li>
                            <li>Be specific for better answers</li>
                        </ul>
                    </div>
                """)

        gr.HTML("""
            <div style="text-align: center; margin-top: 20px; padding: 15px; background-color: #e8f4f8; border-radius: 8px;">
                <p><strong>ℹ️ Note:</strong> This chatbot uses semantic search to find relevant information from the HR policy PDF.</p>
            </div>
        """)

        def respond(message, chat_history):
            """Process user message and update chat history."""
            chatbot_obj = load_chatbot()
            response, _ = chatbot_obj.answer_query(message)
            chat_history.append([message, response])
            return "", chat_history

        def clear_history():
            """Clear chat history."""
            return [], ""

        msg.submit(respond, [msg, chatbot_interface], [msg, chatbot_interface])
        submit_btn.click(respond, [msg, chatbot_interface], [msg, chatbot_interface])
        clear_btn.click(clear_history, outputs=[chatbot_interface, msg])

    return demo


if __name__ == "__main__":
    print("Starting HR Policy Chatbot...")
    print("Loading PDF and creating embeddings (this may take 1-2 minutes on first run)...\n")

    interface = create_interface()
    interface.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )
