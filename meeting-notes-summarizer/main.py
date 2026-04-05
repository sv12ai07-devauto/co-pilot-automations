import argparse
import os
import sys
import re
from pathlib import Path

def is_text_file(filename):
    supported = ['.txt', '.md', '.log', '.json']
    return Path(filename).suffix.lower() in supported

def collect_files(target_path):
    target = Path(target_path)
    if target.is_file():
        return [str(target)]
    if target.is_dir():
        return [str(f) for f in target.iterdir() if f.is_file() and is_text_file(f.name)]
    return []

def split_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [s.strip() for s in sentences if s.strip()]

def generate_summary(text):
    sentences = split_sentences(text)
    return ' '.join(sentences[:4])

def extract_action_items(text):
    lines = text.split('\n')
    patterns = [
        r'\b(action|todo|follow up|follow-up|next step|next steps)\b',
        r'\b(need to|needs to|will|should|must|assign|review|validate|investigate)\b'
    ]
    
    items = []
    for line in lines:
        line = line.strip()
        if line and any(re.search(p, line, re.I) for p in patterns):
            cleaned = re.sub(r'^[\-\*\d\.\)\s]+', '', line).strip()
            if cleaned:
                items.append(cleaned)
    return items

def build_result(source, text):
    return {
        'source': source,
        'summary': generate_summary(text),
        'actionItems': extract_action_items(text)
    }

def print_results(results):
    for result in results:
        print(f"Source: {result['source']}")
        print(f"Summary: {result['summary'] or 'No summary generated.'}")
        print("Action Items:")
        if result['actionItems']:
            for i, item in enumerate(result['actionItems'], 1):
                print(f"  {i}. {item}")
        else:
            print("  - None found")
        print("-" * 60)

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ['--input', '-i']:
        print("Usage: python main.py --input <file-or-directory>")
        sys.exit(1)
    
    target = sys.argv[2]
    files = collect_files(target)
    
    if not files:
        print(f"No supported files found in: {target}")
        sys.exit(1)
    
    results = []
    for file in files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        results.append(build_result(file, content))
    
    print_results(results)

if __name__ == "__main__":
    main()