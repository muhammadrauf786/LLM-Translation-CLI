"""
Day 021 - LLM Translation CLI
src/translator.py

Core translation engine using AsyncOpenAI to handle requests concurrently.
Also includes the main CLI entry point.
"""

import os
import sys
import json
import asyncio
import argparse
from pathlib import Path
from openai import AsyncOpenAI
from dotenv import load_dotenv

from .parser import parse_json_values, chunk_markdown

load_dotenv()

async def translate_text(text: str, target_lang: str, style: str, client: AsyncOpenAI) -> str:
    """Translates a single string using GPT-4o-mini with async streaming/calls."""
    if not text.strip():
        return text
        
    system_prompt = (
        f"You are a professional translator. Translate the text into {target_lang}.\n"
        f"Style/Tone: {style}\n"
        "Rules:\n"
        "1. Preserve all markdown link syntax [text](url) and do NOT translate the URL. Only translate the text.\n"
        "2. Do not translate code blocks (e.g. text enclosed in backticks `).\n"
        "3. Output ONLY the raw translated text."
    )
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            temperature=0.3
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"⚠️ Error during translation of '{text[:30]}...': {e}")
        return text

async def translate_json_recursive(data: Any, target_lang: str, style: str, client: AsyncOpenAI) -> Any:
    """Translates dictionary/list values asynchronously while preserving structure."""
    if isinstance(data, dict):
        keys = list(data.keys())
        tasks = [translate_json_recursive(data[k], target_lang, style, client) for k in keys]
        results = await asyncio.gather(*tasks)
        return dict(zip(keys, results))
    elif isinstance(data, list):
        tasks = [translate_json_recursive(item, target_lang, style, client) for item in data]
        return await asyncio.gather(*tasks)
    elif isinstance(data, str):
        return await translate_text(data, target_lang, style, client)
    else:
        return data

async def translate_file(file_path: Path, target_lang: str, style: str, client: AsyncOpenAI) -> str:
    """Reads a file, chunk/translates, and returns translated file contents."""
    ext = file_path.suffix.lower()
    
    if ext == ".json":
        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
            translated_data = await translate_json_recursive(data, target_lang, style, client)
            return json.dumps(translated_data, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Failed to parse JSON {file_path.name}: {e}")
            sys.exit(1)
            
    elif ext == ".md":
        content = file_path.read_text(encoding="utf-8")
        chunks = chunk_markdown(content)
        tasks = [translate_text(c, target_lang, style, client) for c in chunks]
        results = await asyncio.gather(*tasks)
        return "\n\n".join(results)
        
    else: # Fallback to txt
        content = file_path.read_text(encoding="utf-8")
        paragraphs = [p for p in content.split("\n\n") if p.strip()]
        tasks = [translate_text(p, target_lang, style, client) for p in paragraphs]
        results = await asyncio.gather(*tasks)
        return "\n\n".join(results)

async def async_main():
    parser = argparse.ArgumentParser(description="LLM Translation CLI")
    parser.add_argument("file", type=Path, help="File to translate.")
    parser.add_argument("--lang", "-l", required=True, help="Target language (e.g. Spanish, German).")
    parser.add_argument("--style", "-s", default="technical", choices=["formal", "casual", "technical"], help="Style/tone.")
    parser.add_argument("--output", "-o", type=Path, help="Output file path.")
    
    args = parser.parse_args()
    
    if not args.file.exists():
        print(f"❌ File not found: {args.file}")
        sys.exit(1)
        
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = AsyncOpenAI(api_key=key)
    
    print(f"🌐 Translating {args.file.name} to {args.lang} using {args.style} style...")
    translated_content = await translate_file(args.file, args.lang, args.style, client)
    
    out_path = args.output if args.output else args.file.parent / f"{args.file.stem}_{args.lang.lower()}{args.file.suffix}"
    out_path.write_text(translated_content, encoding="utf-8")
    
    print(f"🎉 Translation complete! Saved to {out_path}")

def main():
    asyncio.run(async_main())

if __name__ == "__main__":
    main()
