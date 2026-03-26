import os
from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# Simulated Model: Focuses on linguistic patterns and anomalies
FAKE_NEWS_INDICATORS = [
    "shocking", "unbelievable", "secret revealed", "miracle cure", 
    "conspiracy", "did not want you to know", "click here now"
]

def preprocess_text(text):
    """Data Preprocessing Layer: Cleans and normalizes input."""
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

def analyze_news(content):
    """Decision Layer: Classifies news based on patterns."""
    processed = preprocess_text(content)
    words = processed.split()
    
    # Calculate score based on suspicious linguistic patterns
    suspicious_count = sum(1 for indicator in FAKE_NEWS_INDICATORS if indicator in processed)
    
    # Calculate a dynamic confidence score for the UI
    confidence = 92  # Default
    if suspicious_count > 0:
        confidence = min(98, 85 + (suspicious_count * 3))
    
    # Simple threshold logic for demonstration
    if suspicious_count >= 2 or len(words) < 5:
        return "Fake", "Potential misinformation detected due to linguistic anomalies.", confidence
    else:
        return "Authentic", "No immediate suspicious patterns found in the text.", confidence

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Invalid JSON"}), 400
            
        news_content = data.get('content', '')
        
        if not news_content or len(news_content.strip()) == 0:
            return jsonify({"error": "No content provided"}), 400
        
        status, reason, confidence = analyze_news(news_content)
        return jsonify({
            "status": status, 
            "details": reason,
            "confidence": f"{confidence}%"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# MODIFIED SECTION FOR DEPLOYMENT
if __name__ == '__main__':
    # Render provides the port via an environment variable
    port = int(os.environ.get("PORT", 5000))
    # '0.0.0.0' tells Flask to listen on all available network interfaces
    app.run(host='0.0.0.0', port=port)
