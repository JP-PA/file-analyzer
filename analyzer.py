import os
import time
from collections import Counter

def analyze_file(filepath):
    start_time = time.time()

    if not os.path.exists(filepath):
        raise FileNotFoundError("File not found")

    with open(filepath, "r", encoding="utf-8", errors="ignore") as file:
        lines = file.readlines()

    words = []
    for line in lines:
        words.extend(line.lower().split())

    analysis_time = round(time.time() - start_time, 4)

    return {
        "file_name": os.path.basename(filepath),
        "size_kb": round(os.path.getsize(filepath) / 1024, 2),
        "total_lines": len(lines),
        "total_words": len(words),
        "most_common_words": Counter(words).most_common(5),
        "analysis_time_seconds": analysis_time
    }
