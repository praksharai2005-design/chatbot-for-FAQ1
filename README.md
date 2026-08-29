# Northstar FAQ Chatbot

A small Flask FAQ assistant that preprocesses questions, builds a TF-IDF index, and returns the closest answer using cosine similarity.

## Run locally

1. Install Python 3.10+.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies and start the app:

   ```powershell
   pip install -r requirements.txt
   python app.py
   ```

4. Open `http://127.0.0.1:5000`.

Run tests with `pytest`.

## Customize FAQs

Edit the `FAQS` list in `faq_data.py`. The matcher rebuilds its TF-IDF vectors when the app starts, so no additional indexing step is required.
