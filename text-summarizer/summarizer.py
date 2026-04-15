"""
===============================================
Text Summarizer using Transformer Models
Using Facebook's BART model from HuggingFace
===============================================
"""

import torch
from transformers import BartForConditionalGeneration, BartTokenizer
from config import MODEL_NAME, MAX_INPUT_LENGTH, MAX_SUMMARY_LENGTH, MIN_SUMMARY_LENGTH, USE_GPU, FORCE_OFFLINE
import warnings
import os

# Disable symlink warnings
os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = '1'


class TextSummarizer:
    """
    A class to summarize text using pre-trained BART transformer model
    """
    
    def __init__(self):
        """
        Initialize the summarizer with pre-trained model and tokenizer
        """
        print("📥 Loading BART model and tokenizer...")
        
        # Determine device (GPU or CPU)
        self.device = "cuda" if torch.cuda.is_available() and USE_GPU else "cpu"
        print(f"🖥️  Using device: {self.device.upper()}")
        
        self.offline_mode = False
        if FORCE_OFFLINE:
            print("📴 Offline mode FORCED...")
            self.offline_mode = True
            self.tokenizer = None
            self.model = None
            print("✅ Offline extraction mode ready!\n")
        else:
            try:
                # Try to load pre-trained tokenizer and model
                print("🌐 Attempting online model download (5 second timeout)...")
                self.tokenizer = BartTokenizer.from_pretrained(MODEL_NAME, timeout=5)
                self.model = BartForConditionalGeneration.from_pretrained(MODEL_NAME, timeout=5).to(self.device)
                
                # Set model to evaluation mode
                self.model.eval()
                print("✅ Model loaded successfully!\n")
            except Exception as e:
                print(f"⚠️  Could not load online model: {str(e)[:100]}")
                print("📴 Falling back to offline extraction mode...")
                self.offline_mode = True
                self.tokenizer = None
                self.model = None
                print("✅ Offline mode initialized!\n")
    
    def summarize(self, text):
        """
        Summarize the input text
        
        Args:
            text (str): The input text to summarize
            
        Returns:
            str: The summarized text
        """
        # Validate input
        if not text or len(text.strip()) == 0:
            raise ValueError("⚠️  Input text cannot be empty!")
        
        print(f"📝 Input text length: {len(text.split())} words")
        
        if self.offline_mode:
            # Offline extraction mode - extract key sentences
            return self._extract_summary(text)
        else:
            # Online neural model mode
            return self._neural_summarize(text)
    
    def _extract_summary(self, text):
        """
        Extract summary using TF-IDF based sentence extraction (offline mode)
        """
        import re
        from collections import Counter
        
        print("🔄 Generating summary (extraction mode)...")
        
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if not sentences:
            return text[:MAX_SUMMARY_LENGTH]
        
        # Simple keyword extraction
        words = text.lower().split()
        word_freq = Counter(words)
        
        # Filter out common words
        common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'is', 'are', 'was', 'were', 'be', 'been', 'been', 'by', 'this', 'that', 'these', 'those'}
        scored_sentences = []
        
        for sentence in sentences:
            score = sum(word_freq.get(word.lower(), 0) for word in sentence.split() if word.lower() not in common_words)
            scored_sentences.append((score, sentence))
        
        # Get top sentences
        scored_sentences.sort(reverse=True)
        num_sentences = max(1, len(sentences) // 3)
        summary_sentences = sorted(scored_sentences[:num_sentences], key=lambda x: sentences.index(x[1]))
        
        summary = '. '.join([s[1] for s in summary_sentences])
        if not summary.endswith('.'):
            summary += '.'
        
        # Trim to max length
        if len(summary.split()) > MAX_SUMMARY_LENGTH:
            summary = ' '.join(summary.split()[:MAX_SUMMARY_LENGTH]) + '...'
        
        print(f"📤 Summary generated: {len(summary.split())} words")
        return summary
    
    def _neural_summarize(self, text):
        """
        Summarize using the neural BART model
        """
        # Tokenize the input text
        inputs = self.tokenizer(
            text,
            max_length=MAX_INPUT_LENGTH,
            truncation=True,
            return_tensors="pt"
        ).to(self.device)
        
        # Generate summary
        print("🔄 Generating summary...")
        with torch.no_grad():
            summary_ids = self.model.generate(
                inputs["input_ids"],
                max_length=MAX_SUMMARY_LENGTH,
                min_length=MIN_SUMMARY_LENGTH,
                num_beams=4,
                early_stopping=True,
                temperature=0.5
            )
        
        # Decode the summary
        summary = self.tokenizer.batch_decode(summary_ids, skip_special_tokens=True)[0]
        
        return summary


def main():
    """
    Main function to demonstrate text summarization
    """
    
    print("=" * 60)
    print("        🤖 AI Text Summarizer using Transformers 🤖")
    print("=" * 60)
    print()
    
    # Initialize summarizer
    summarizer = TextSummarizer()
    
    # Sample text to summarize
    sample_text = """
    Artificial Intelligence (AI) has revolutionized multiple industries, from healthcare to finance. 
    Machine learning, a subset of AI, enables computers to learn from data without being explicitly programmed. 
    Deep learning, powered by neural networks, has achieved remarkable results in image recognition, natural language processing, 
    and game playing. Transformer models, introduced by Vaswani et al. in 2017, have become the foundation for state-of-the-art 
    language understanding and generation tasks. These models use attention mechanisms to process sequences of data efficiently, 
    allowing them to capture long-range dependencies. BERT, GPT, and BART are popular transformer-based models that have pushed 
    the boundaries of what's possible in NLP. Transfer learning allows us to fine-tune these large pre-trained models on specific 
    tasks with limited data, making AI more accessible to researchers and practitioners. The future of AI lies in multimodal models 
    that can process images, text, and audio together, creating more intelligent systems.
    """
    
    print("📄 ORIGINAL TEXT:")
    print("-" * 60)
    print(sample_text.strip())
    print()
    print(f"Original length: {len(sample_text.split())} words")
    print()
    
    # Perform summarization
    summary = summarizer.summarize(sample_text)
    
    print("\n" + "=" * 60)
    print("✨ SUMMARIZED TEXT:")
    print("-" * 60)
    print(summary)
    print()
    print(f"Summary length: {len(summary.split())} words")
    print(f"Compression ratio: {len(sample_text.split()) / len(summary.split()):.2f}x")
    print("=" * 60)
    
    # Interactive mode
    print("\n")
    print("💬 INTERACTIVE MODE - Enter your own text")
    print("(Type 'quit' to exit)")
    print("-" * 60)
    
    while True:
        user_input = input("\n📝 Enter text to summarize (or 'quit' to exit):\n> ").strip()
        
        if user_input.lower() == 'quit':
            print("\n👋 Thank you for using AI Text Summarizer!")
            break
        
        if len(user_input) < 50:
            print("⚠️  Please enter longer text (at least 50 characters)")
            continue
        
        try:
            result = summarizer.summarize(user_input)
            print("\n" + "=" * 60)
            print("✨ Summary:")
            print(result)
            print("=" * 60)
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
