"""
Quick test script to verify the chatbot setup
Run this to check if all dependencies are installed correctly
"""

import sys
from pathlib import Path

def test_imports():
    """Test if all required packages can be imported."""
    print("🔍 Testing imports...\n")

    packages = {
        'gradio': '🎨 Gradio (Web UI)',
        'pypdf': '📄 PyPDF (PDF Processing)',
        'sentence_transformers': '🔤 Sentence Transformers (Embeddings)',
        'faiss': '🔍 FAISS (Vector Search)',
        'numpy': '🔢 NumPy (Numerical Computing)',
        'torch': '🔥 PyTorch (Deep Learning)',
    }

    all_ok = True
    for package, name in packages.items():
        try:
            __import__(package)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - NOT INSTALLED")
            all_ok = False

    return all_ok


def test_pdf_exists():
    """Test if the PDF file exists."""
    print("\n🔍 Checking PDF file...\n")

    pdf_path = Path("the_nestle_hr_policy_pdf_2012.pdf")

    if pdf_path.exists():
        size_mb = pdf_path.stat().st_size / (1024 * 1024)
        print(f"✓ PDF found: {pdf_path} ({size_mb:.1f} MB)")
        return True
    else:
        print(f"✗ PDF not found: {pdf_path}")
        print(f"  Current directory: {Path.cwd()}")
        return False


def test_pdf_readable():
    """Test if we can read the PDF."""
    print("\n🔍 Testing PDF readability...\n")

    try:
        from pypdf import PdfReader

        pdf_path = Path("the_nestle_hr_policy_pdf_2012.pdf")
        if not pdf_path.exists():
            print("✗ PDF file not found - skipping readability test")
            return False

        reader = PdfReader(pdf_path)
        num_pages = len(reader.pages)
        print(f"✓ PDF is readable: {num_pages} pages")

        # Try extracting text from first page
        first_page = reader.pages[0]
        text = first_page.extract_text()
        if text and len(text) > 50:
            print(f"✓ Text extraction works: {len(text)} characters from first page")
            return True
        else:
            print("⚠ Text extraction returned very little content")
            return False

    except Exception as e:
        print(f"✗ Error reading PDF: {str(e)}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("🧪 HR Chatbot Setup Verification")
    print("=" * 60)

    results = {
        'Imports': test_imports(),
        'PDF File': test_pdf_exists(),
        'PDF Readable': test_pdf_readable(),
    }

    print("\n" + "=" * 60)
    print("📊 Test Results")
    print("=" * 60)

    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name}: {status}")

    print("=" * 60)

    if all(results.values()):
        print("\n✅ All tests passed! You can now run:")
        print("\n   Option 1 (Web Interface):")
        print("   python chatbot.py")
        print("\n   Option 2 (CLI Interface):")
        print("   python chatbot_cli.py")
    else:
        print("\n❌ Some tests failed. Please:")
        print("   1. Run: pip install -r requirements.txt")
        print("   2. Check that the PDF file is in the current directory")
        print("   3. Run this test again")

        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
