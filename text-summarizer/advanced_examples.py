"""
===============================================
Advanced Examples - AI Text Summarizer
This file shows advanced use cases and techniques
===============================================
"""

import torch
from transformers import BartForConditionalGeneration, BartTokenizer
from config import MODEL_NAME, USE_GPU


class AdvancedTextSummarizer:
    """
    Advanced summarizer with multiple features
    """
    
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() and USE_GPU else "cpu"
        self.tokenizer = BartTokenizer.from_pretrained(MODEL_NAME)
        self.model = BartForConditionalGeneration.from_pretrained(MODEL_NAME).to(self.device)
        self.model.eval()
    
    def summarize_with_ratio(self, text, ratio=0.3):
        """
        Summarize text to a specific compression ratio
        
        Args:
            text: Input text
            ratio: Compression ratio (0.3 = 30% of original)
        """
        num_words = len(text.split())
        target_length = max(50, int(num_words * ratio))
        
        inputs = self.tokenizer(text, max_length=1024, truncation=True, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            summary_ids = self.model.generate(
                inputs["input_ids"],
                max_length=target_length,
                min_length=max(25, target_length - 10),
                num_beams=4,
                early_stopping=True
            )
        
        summary = self.tokenizer.batch_decode(summary_ids, skip_special_tokens=True)[0]
        return summary
    
    def summarize_bullet_points(self, text, num_points=5):
        """
        Generate bullet point summary
        """
        # Split text into sentences
        sentences = text.replace(".", ".\n").split("\n")
        sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
        
        # Get summary first
        inputs = self.tokenizer(text, max_length=1024, truncation=True, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            summary_ids = self.model.generate(
                inputs["input_ids"],
                max_length=200,
                min_length=50,
                num_beams=4,
                early_stopping=True
            )
        
        summary = self.tokenizer.batch_decode(summary_ids, skip_special_tokens=True)[0]
        
        # Convert to bullet points
        summary_sentences = summary.replace(".", ".\n").split("\n")
        summary_sentences = [s.strip() for s in summary_sentences if s.strip()]
        
        bullet_points = "\n".join([f"• {s}" for s in summary_sentences[:num_points]])
        return bullet_points
    
    def summarize_with_keywords(self, text):
        """
        Generate summary with extracted keywords
        """
        # Simple keyword extraction (top nouns)
        from collections import Counter
        
        words = text.lower().split()
        # Filter short words
        keywords = [w for w in words if len(w) > 5][:10]
        
        inputs = self.tokenizer(text, max_length=1024, truncation=True, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            summary_ids = self.model.generate(
                inputs["input_ids"],
                max_length=150,
                min_length=50,
                num_beams=4,
                early_stopping=True
            )
        
        summary = self.tokenizer.batch_decode(summary_ids, skip_special_tokens=True)[0]
        
        return {
            "summary": summary,
            "keywords": keywords[:5]
        }
    
    def batch_summarize(self, texts):
        """
        Summarize multiple texts at once
        """
        results = []
        for i, text in enumerate(texts):
            print(f"Processing text {i+1}/{len(texts)}...")
            
            inputs = self.tokenizer(text, max_length=1024, truncation=True, return_tensors="pt").to(self.device)
            
            with torch.no_grad():
                summary_ids = self.model.generate(
                    inputs["input_ids"],
                    max_length=150,
                    min_length=50,
                    num_beams=4,
                    early_stopping=True
                )
            
            summary = self.tokenizer.batch_decode(summary_ids, skip_special_tokens=True)[0]
            results.append(summary)
        
        return results


def demo_advanced_features():
    """
    Demonstrate advanced features
    """
    
    print("\n" + "="*60)
    print("🚀 ADVANCED TEXT SUMMARIZER EXAMPLES")
    print("="*60 + "\n")
    
    # Initialize
    summarizer = AdvancedTextSummarizer()
    
    # Sample text
    text = """
    Climate change represents one of the most pressing challenges facing humanity. 
    Rising global temperatures are causing unprecedented changes to Earth's climate system. 
    The burning of fossil fuels releases carbon dioxide into the atmosphere, trapping heat and warming the planet. 
    Scientists estimate that global temperatures have risen approximately 1.1 degrees Celsius since pre-industrial times. 
    The consequences of climate change are far-reaching and devastating. 
    We see rising sea levels threatening coastal communities, more frequent and severe weather events like hurricanes and droughts, 
    and disruptions to ecosystems and agriculture. 
    Many species are facing extinction due to habitat loss and changing climate conditions. 
    The economic costs of climate change are staggering, with billions spent on disaster recovery and adaptation measures. 
    However, there is hope. Transitioning to renewable energy sources like solar and wind power can significantly reduce emissions. 
    Reforestation efforts can help absorb carbon from the atmosphere. 
    International cooperation through agreements like the Paris Climate Accord shows commitment to addressing this global crisis. 
    Individual actions also matter - reducing energy consumption, supporting sustainable practices, and making eco-friendly choices. 
    The time to act is now. Future generations depend on the decisions we make today to protect our planet.
    """
    
    print("📄 ORIGINAL TEXT:")
    print("-" * 60)
    print(text.strip()[:300] + "...")
    print(f"Total length: {len(text.split())} words\n")
    
    # Example 1: Standard summarization
    print("\n" + "="*60)
    print("✨ EXAMPLE 1: Standard Summary")
    print("="*60)
    summary = summarizer.summarize_with_ratio(text, ratio=0.3)
    print(summary)
    print(f"Length: {len(summary.split())} words")
    
    # Example 2: Compression ratio
    print("\n" + "="*60)
    print("✨ EXAMPLE 2: 20% Compression Ratio (Shorter Summary)")
    print("="*60)
    summary_short = summarizer.summarize_with_ratio(text, ratio=0.2)
    print(summary_short)
    print(f"Length: {len(summary_short.split())} words")
    
    # Example 3: Bullet points
    print("\n" + "="*60)
    print("✨ EXAMPLE 3: Bullet Point Summary")
    print("="*60)
    bullet_summary = summarizer.summarize_bullet_points(text, num_points=3)
    print(bullet_summary)
    
    # Example 4: Summary with keywords
    print("\n" + "="*60)
    print("✨ EXAMPLE 4: Summary with Keywords")
    print("="*60)
    result = summarizer.summarize_with_keywords(text)
    print(f"Summary:\n{result['summary']}")
    print(f"\nKey terms: {', '.join(result['keywords'][:5])}")
    
    # Example 5: Batch processing
    print("\n" + "="*60)
    print("✨ EXAMPLE 5: Batch Processing Multiple Texts")
    print("="*60)
    
    texts = [
        "Technology is rapidly changing. AI and machine learning are transforming industries. Automation is increasing productivity.",
        "Sports bring people together. Football is the most popular sport worldwide. It promotes teamwork and health.",
        "Food is essential for life. Nutrition affects our health. Balanced diet is important for well-being."
    ]
    
    batch_results = summarizer.batch_summarize(texts)
    
    for i, summary in enumerate(batch_results, 1):
        print(f"\nText {i} Summary:")
        print(f"  {summary}")
    
    print("\n" + "="*60)
    print("✅ All examples completed!")
    print("="*60)


def demo_use_cases():
    """
    Show real-world use cases
    """
    
    print("\n" + "="*60)
    print("💼 REAL-WORLD USE CASES")
    print("="*60 + "\n")
    
    summarizer = AdvancedTextSummarizer()
    
    # Use Case 1: News Article Summary
    news_article = """
    Major tech company announces new AI chipset that's 50% faster than competitors. 
    The innovation comes from years of research and development. The new chip will power the next generation of data centers. 
    Industry experts expect this to revolutionize cloud computing capabilities. Several companies have already signed partnerships 
    to implement this technology in their infrastructure. The announcement sent tech stocks surging in today's trading session.
    """
    
    print("📰 USE CASE 1: News Article")
    print("-" * 60)
    print(f"Original: {news_article}")
    summary = summarizer.summarize_with_ratio(news_article, ratio=0.3)
    print(f"\nSummary: {summary}")
    
    # Use Case 2: Research Paper Abstract
    research_abstract = """
    In this paper, we present a novel approach to optimization in deep neural networks. 
    Traditional gradient descent methods often get stuck in local minima. Our proposed algorithm uses 
    adaptive learning rates combined with momentum techniques to accelerate convergence. 
    We tested our approach on various benchmark datasets and achieved 15% faster convergence than existing methods. 
    The results demonstrate significant improvements in training efficiency for large-scale models.
    """
    
    print("\n\n📚 USE CASE 2: Research Paper")
    print("-" * 60)
    print(f"Original: {research_abstract}")
    summary = summarizer.summarize_with_ratio(research_abstract, ratio=0.4)
    print(f"\nSummary: {summary}")
    
    # Use Case 3: Email Summarization
    email = """
    Hi team, I wanted to update everyone on the project status. 
    We've completed 60% of the tasks on schedule. However, we've encountered some technical challenges with the database integration. 
    We're working with the infrastructure team to resolve this by end of week. 
    Marketing needs the final product specifications by Monday to start promotional activities. 
    Please ensure all your components are ready for final testing by then. 
    Great work everyone, we're almost there!
    """
    
    print("\n\n✉️  USE CASE 3: Email")
    print("-" * 60)
    print(f"Original: {email}")
    summary = summarizer.summarize_with_ratio(email, ratio=0.5)
    print(f"\nSummary: {summary}")


if __name__ == "__main__":
    # Run demos
    print("\n🌟 Advanced Text Summarizer Demo 🌟\n")
    
    demo_advanced_features()
    demo_use_cases()
    
    print("\n✨ Demo completed! Try these techniques with your own text. ✨\n")
