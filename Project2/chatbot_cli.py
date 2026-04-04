"""
HR Policy Chatbot - Command Line Interface Version
For testing and development without web server
"""

import os
from pathlib import Path
from typing import List, Tuple
 
# PDF Processing
from pypdf import PdfReader

# Embeddings and Search
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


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

        print(f"\n✓ Chatbot initialized with {len(self.documents)} document chunks\n")

    def _load_and_process_pdf(self):
        """Extract text from PDF and chunk it into smaller pieces."""
        print(f"📄 Loading PDF: {self.pdf_path}")

        reader = PdfReader(self.pdf_path)
        full_text = ""

        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                full_text += f"\n--- Page {page_num + 1} ---\n" + text

        # Split into chunks (roughly 400 characters per chunk)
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
        print("🔢 Creating embeddings...")
        self.embeddings = self.embedding_model.encode(
            self.documents,
            convert_to_numpy=True,
            show_progress_bar=True
        )
        print(f"✓ Created embeddings with shape: {self.embeddings.shape}")

    def _build_faiss_index(self):
        """Build FAISS index for fast similarity search."""
        print("🔍 Building FAISS index...")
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

    def answer_query(self, query: str) -> Tuple[str, List[Tuple[str, float]]]:
        """
        Answer a user query based on the HR policy document.

        Args:
            query: User question

        Returns:
            Tuple of (answer, results_with_scores)
        """
        # Get relevant results
        results = self.search_relevant_docs(query, top_k=3)

        # Build response
        answer = ""

        if results and results[0][1] > 0.3:
            answer += f"Based on the HR policy document:\n\n"
            answer += f"{results[0][0]}\n\n"
            answer += f"[Relevance Score: {results[0][1]:.1%}]"
        else:
            answer += "I couldn't find specific information about this topic in the HR policy document.\n\n"
            answer += "Try asking about:\n"
            answer += "  • Leave policies\n"
            answer += "  • Employee benefits\n"
            answer += "  • Code of conduct\n"
            answer += "  • Working hours\n"
            answer += "  • Grievance procedures\n"
            answer += "  • HR policies"

        return answer, results


def main():
    """Main CLI loop."""
    pdf_path = "the_nestle_hr_policy_pdf_2012.pdf"

    # Check if PDF exists
    if not Path(pdf_path).exists():
        print(f"❌ Error: {pdf_path} not found in current directory")
        print(f"Current directory: {Path.cwd()}")
        exit(1)

    print("=" * 60)
    print("🤖 Nestle HR Policy Chatbot - CLI Version")
    print("=" * 60)

    # Initialize chatbot
    chatbot = HRPolicyChatbot(pdf_path)

    print("\n" + "=" * 60)
    print("💬 Chat Started")
    print("=" * 60)
    print("\nType your questions about the HR policy.")
    print("Type 'quit' or 'exit' to end the session.")
    print("Type 'help' for tips.\n")

    conversation_history = []

    while True:
        try:
            user_input = input("\n👤 You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\n🤖 Chatbot: Goodbye! Thank you for using the HR Policy Assistant.")
                break

            if user_input.lower() == 'help':
                print("\n📋 Example questions you can ask:")
                print("  • What are the leave policies?")
                print("  • How much annual leave do employees get?")
                print("  • What is the code of conduct?")
                print("  • What are the benefits?")
                print("  • How do I file a grievance?")
                print("  • What are the working hours?")
                continue

            # Get answer
            answer, results = chatbot.answer_query(user_input)

            print("\n🤖 Chatbot:")
            print("-" * 60)
            print(answer)
            print("-" * 60)

            # Show additional context
            if len(results) > 1:
                print("\n📚 Additional relevant information:")
                for i, (doc, score) in enumerate(results[1:], 2):
                    print(f"\n  [{i}] Relevance: {score:.1%}")
                    print(f"      {doc[:150]}...")

            conversation_history.append({
                'user': user_input,
                'bot': answer
            })

        except KeyboardInterrupt:
            print("\n\n🤖 Chatbot: Session interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try again or type 'quit' to exit.")

    # Save conversation summary
    if conversation_history:
        print(f"\n✓ Conversation with {len(conversation_history)} exchanges completed.")


if __name__ == "__main__":
    main()
