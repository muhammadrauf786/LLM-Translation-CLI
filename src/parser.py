"""
Day 021 - LLM Translation CLI
src/parser.py

Handles parsing and text structure preservation for JSON, Markdown, and TXT.
"""

import json
from pathlib import Path
from typing import Dict, Any, List

def parse_json_values(data: Any) -> Any:
    """Recursively processes JSON to isolate values for translation, keeping keys intact."""
    if isinstance(data, dict):
        return {k: parse_json_values(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [parse_json_values(item) for item in data]
    elif isinstance(data, str):
        # Return a placeholder or the string itself for translation mapping
        return data
    else:
        return data

def chunk_markdown(content: str) -> List[str]:
    """Splits markdown on double newlines to ensure sentence integrity."""
    return [p.strip() for p in content.split("\n\n") if p.strip()]
