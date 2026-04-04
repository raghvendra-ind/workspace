# QUICKSTART GUIDE

## 🎯 What You Need to Do

This is a **Conversational AI Chatbot** for the Nestle HR Policy PDF. Follow these 3 simple steps:

## Step 1️⃣: Install Dependencies

Open terminal/command prompt and run:

```bash
pip install -r requirements.txt
```

**What it installs:**
- Gradio (web interface)
- PyPDF (reads PDF files)
- Sentence-Transformers (converts text to numbers)
- FAISS (fast searching)
- PyTorch (AI engine)

## Step 2️⃣: Test Your Setup

Run the verification script:

```bash
python test_setup.py
```

**Expected output:**
```
✓ Gradio (Web UI)
✓ PyPDF (PDF Processing)
✓ Sentence Transformers (Embeddings)
✓ FAISS (Vector Search)
✓ NumPy (Numerical Computing)
✓ PyTorch (Deep Learning)
✓ PDF found and readable
```

## Step 3️⃣: Run the Chatbot

### Option A: Web Interface (Recommended) 🌐

```bash
python chatbot.py
```

Then open your browser: `http://localhost:7860`

### Option B: Command Line 💻

```bash
python chatbot_cli.py
```

Type your questions directly in the terminal.

---

## 📚 How It Works (Technical Overview)

```
1. PDF Document
   ↓
2. Extract Text (PyPDF)
   - Remove images, keep text only
   - Split into chunks (400 chars)
   ↓
3. Convert to Numbers (SentenceTransformer)
   - Each chunk → 384-dimensional vector
   - Captures semantic meaning
   ↓
4. Build Search Index (FAISS)
   - Fast lookup table for vectors
   - O(1) search time
   ↓
5. Process User Query
   - Convert question to vector
   - Find top 3 similar document chunks
   ↓
6. Provide Answer
   - Return most relevant information
   - Show confidence score
```

---

## 🎓 Learning Outcomes

By completing this project, you've learned:

1. **Text Extraction** - PyPDF for PDF processing
2. **Embeddings** - Converting text to numerical vectors
3. **Similarity Search** - FAISS indexing for fast retrieval
4. **RAG (Retrieval Augmented Generation)** - Combining retrieval + generation
5. **User Interface** - Gradio for rapid UI development
6. **Information Retrieval** - How search engines work internally

---

## 📂 Project Files

| File | Purpose |
|------|---------|
| `chatbot.py` | Main web-based chatbot |
| `chatbot_cli.py` | Command-line version |
| `test_setup.py` | Verify setup |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `the_nestle_hr_policy_pdf_2012.pdf` | Source document |

---

## 🔧 Troubleshooting

### "Module not found" error
```bash
pip install --upgrade -r requirements.txt
```

### "PDF not found" error
- Make sure `the_nestle_hr_policy_pdf_2012.pdf` is in the same folder as the Python files
- Check the current directory matches the project directory

### Slow on first run
- Normal! First run creates embeddings for all document chunks
- Takes 1-2 minutes depending on your CPU
- Subsequent runs are instant (index is cached in memory)

### Port 7860 already in use
- Change `server_port` in `chatbot.py` to a different port (e.g., 7861)

---

## 📝 Example Questions to Ask

Try these to test the chatbot:

1. "What are the leave policies?"
2. "What is the code of conduct?"
3. "What are employee benefits?"
4. "How do I file a grievance?"
5. "What are working hours?"
6. "What is the attendance policy?"
7. "What is the disciplinary policy?"

---

## ✅ Submission Checklist

- [ ] All files imported successfully (`test_setup.py` passes)
- [ ] PDF is in the project folder
- [ ] Can start chatbot via web or CLI
- [ ] Chatbot responds to questions
- [ ] Context from PDF is displayed
- [ ] Confidence scores are shown

---

## 🚀 Next Steps (Optional)

To enhance your chatbot:

1. **Add Error Handling** - Handle edge cases
2. **Improve Prompts** - Generate better answers
3. **Add Filtering** - Filter irrelevant results
4. **Caching** - Speed up repeated queries
5. **Analytics** - Track what users ask
6. **Multiple PDFs** - Support more documents

---

**Good luck! 🎉**

For questions, check the README.md file.
