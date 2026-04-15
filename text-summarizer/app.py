from flask import Flask, render_template, request, jsonify
from summarizer import TextSummarizer
import time

app = Flask(__name__)

# Initialize the summarizer
# We initialize it here so it's ready when the app starts
print("🤖 Initializing AI Text Summarizer for Web...")
summarizer = TextSummarizer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    try:
        start_time = time.time()
        summary = summarizer.summarize(text)
        end_time = time.time()
        
        return jsonify({
            'summary': summary,
            'time_taken': f"{end_time - start_time:.2f}",
            'original_length': len(text.split()),
            'summary_length': len(summary.split())
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
