import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from parser import parse_json_values, chunk_markdown

def test_json_key_preservation():
    raw_json = {"title": "Hello World", "settings": {"enabled": True, "path": "/usr/bin"}}
    parsed = parse_json_values(raw_json)
    
    # Assert keys are identical and values are preserved/traverse properly
    assert "title" in parsed
    assert "settings" in parsed
    assert parsed["settings"]["enabled"] is True
    assert parsed["title"] == "Hello World"

def test_markdown_chunking():
    md = "# Title\n\nParagraph 1.\n\nParagraph 2."
    chunks = chunk_markdown(md)
    assert len(chunks) == 3
    assert chunks[0] == "# Title"
    assert chunks[1] == "Paragraph 1."
    assert chunks[2] == "Paragraph 2."
