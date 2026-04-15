# Configuration file for Text Summarizer

# Model configuration
MODEL_NAME = "sshleifer/distilbart-cnn-6-6"  # Faster, smaller model
MAX_INPUT_LENGTH = 1024
MAX_SUMMARY_LENGTH = 150
MIN_SUMMARY_LENGTH = 50

# Device configuration (automatically uses GPU if available)
USE_GPU = False  # Disabled for faster initialization

# Force offline mode (text extraction only, no model download)
FORCE_OFFLINE = True
