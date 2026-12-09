from utils import clean_text

sample = "  Hello, Python!  Data-Cleaning  "
print("Original:", repr(sample))
print("Cleaned :", clean_text(sample))