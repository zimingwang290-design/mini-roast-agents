"""
This program writes the contest entry text to the output file.
"""

import os

ENTRY_TEXT = 'Nothing says "autonomous future" quite like watching five specialized agents hold a three-minute Slack debate before failing to parse a CSV.'

def validate_entry(text: str) -> None:
    assert text.strip(), "Entry text must not be blank"
    assert 1 <= len(text) <= 160, "Entry text length must be between 1 and 160 inclusive"

def main():
    validate_entry(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    
    content_bytes = ENTRY_TEXT.encode("utf-8")
    with open(entry_path, "wb") as f:
        f.write(content_bytes)
        
    os.chmod(entry_path, 0o644)
    
    char_count = len(ENTRY_TEXT)
    print(f"Wrote {char_count} characters to {entry_path}")

if __name__ == "__main__":
    main()
