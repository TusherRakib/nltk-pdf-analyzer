from flask import Flask, render_template, request, jsonify
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist
from pypdf import PdfReader
import time # Added for simulation

app = Flask(__name__)

nltk.download('punkt')
nltk.download('stopwords')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload-page')
def upload_page():
    return render_template('upload.html')

@app.route('/process', methods=['POST'])
def process():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    # Simulate processing time so the loading spinner shows
    time.sleep(2) 
    
    file = request.files['file']
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    tokens = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))
    words = [w for w in tokens if w.isalnum() and w not in stop_words]
    
    fdist = FreqDist(words)
    common = fdist.most_common(10)

    # Terminal Output
    print(f"\n--- Analysis for {file.filename} ---")
    for word, count in common:
        print(f"{word}: {count}")

    return jsonify({"results": common, "filename": file.filename})

if __name__ == '__main__':
    app.run(debug=True)