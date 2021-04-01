# Product Requirements Document (PRD)

**Project Title:** Day 021 - LLM Translation CLI
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Translators, Localization Engineers, Developers.

## 1. Executive Summary & Objective
The "LLM Translation CLI" leverages the natural language processing capabilities of an LLM to translate files (Markdown, JSON, raw text) accurately while preserving technical formatting. Unlike standard translation APIs (Google Translate) which often break markdown links or JSON structures, this tool uses specific prompts to ensure the syntax remains fully intact while only the semantic content is translated.

## 2. Core Features & Capabilities
- **Format Preservation:** Detects the file type. If JSON, it only translates the *values* and leaves the *keys* intact. If Markdown, it skips code blocks and URLs.
- **Tone & Style:** Allows passing a `--style` flag (e.g., `formal`, `casual`, `technical`) to guide the LLM's translation approach.
- **Streaming Output:** Because large files take time, the CLI streams the translated chunks directly to the terminal for immediate feedback.
- **Batch Processing:** Can translate an entire directory of `.md` files (e.g., a documentation folder) into a target language folder.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Asynchronous processing (`asyncio`) to handle multiple API calls for large documents concurrently.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `aiohttp`.

### 3.1 Required Directory Structure
```text
Day_021_LLM_Translation_CLI/
├── Day_021_LLM_Translation_CLI_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── parser.py
│   └── translator.py
└── tests/
    ├── __init__.py
    └── test_format_preservation.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Localization Tool" style. Emphasizes the difference between standard MT (Machine Translation) and LLM context.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial commit for LLM Translator`.
  - **Commit 2:** Message: `Add async API calls for faster batch translation`.
  - **Commit 3:** Message: `Fix issue where markdown links were being translated`.

## 5. Security & Edge Cases
- **Token Limits:** Large documents must be chunked carefully. A naive split might split a sentence in half, leading to poor translation. The script must split on double newlines (`\n\n`) or paragraph boundaries.
