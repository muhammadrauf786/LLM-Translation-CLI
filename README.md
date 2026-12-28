# LLM Translation CLI: Markdown and JSON Translation, Honest Limits

A small Python sketch: take one Markdown, JSON or text file, split prose on blank lines, send each paragraph or JSON string value to a hosted language model with format-preservation instructions, run the calls concurrently, and write a new file beside the original. Read the limits before trusting it with real documentation. As committed, it does not start.

Write-up with honest limits: https://muhammadrauf.com/llm-translation-cli-markdown-json-formatting/

## Honest scope

- Does not start as committed, verified: the translator module uses a typing name it never imports, so importing it raises a name error. The committed tests import only the parser and never catch this.
- Credit: JSON keys, numbers, booleans and null are never sent for translation, verified. Style is a validated choice, temperature is low, missing file and missing key stop honestly, empty strings are not billed.
- JSON meaning is unguarded: URL, path and identifier string values are sent like prose, verified. Placeholders are never mentioned in the prompt and never checked in the reply. Duplicate strings are billed per occurrence, no cache.
- Markdown protection is a prompt sentence, not a mechanism. A fenced code block with a blank line splits into two chunks, verified. Front matter, tables, HTML, image paths and anchors rely on model obedience with no validation. Fenced replies are accepted verbatim, verified.
- Chunk stripping edits the document: indentation lost, blank lines collapse, trailing newline lost, Windows line endings never split, verified.
- Concurrency is unbounded: forty strings produced forty simultaneous calls, verified. No semaphore, timeout, retry, cost estimate or progress. A 150,000-character paragraph went out as one call, verified. Empty replies erase segments, verified.
- Failure is quiet in the artifact: provider failure and empty content return the original text unmarked, verified, then the run celebrates. No failure count, nonzero exit, retry list or resume.
- Target language is free text in the system prompt and the output filename, verified. Spaces land in filenames, path separators walk the output path. Output overwrites silently, including the input if pointed there.
- Any unknown extension is plain text, including environment and configuration files, verified with a stubbed client. No allowlist, size cap or upload warning. Translation is an upload to a third-party model.
- No streaming and no batch folder mode, despite the plan. One file per run.
- README and licence were empty. Licence is now MIT, holder Muhammad Rauf.

## Installation

```bash
git clone https://github.com/muhammadrauf786/LLM-Translation-CLI.git
cd LLM-Translation-CLI
pip install -r requirements.txt
python -m src.translator README.md --lang Spanish --style technical
```

Fix the missing typing import first, or the module will not load. Test on invented files only. File contents are uploaded to the model provider.

## Testing

Checked 28 December 2026. All four Python files compile. Importing the translator with external libraries stubbed fails on the missing typing import, verified. Behaviour was exercised on a temporary copy with only that import repaired and a stubbed model client: parser identity, code fence splitting, Windows line endings, JSON handling, duplicate billing, unbounded concurrency, failure fallbacks, fenced and empty replies, language prompt and filename handling, huge paragraphs and the text fallback for unknown extensions. Existing test suite not run, pytest and the model and environment libraries are not installed, and the committed tests import only the parser. No live translation call, no real document touched.

## Build order

1. Fix the import, smoke-test the command, write setup and upload warnings.
2. Mask code, front matter, link destinations, HTML and placeholders mechanically, restore and verify counts.
3. Classify JSON strings, protect URLs, paths, identifiers, enums and placeholders, verify survival.
4. Bound concurrency, timeout, retry, cost estimate, dry run, progress.
5. Sentence-aware splitting with token budget, finish-reason and empty-reply checks.
6. Visible failure reporting, nonzero exit, retry list, resume without rebilling.
7. Validate language, sanitise output naming, refuse input overwrite.
8. Allowlist file types, refuse secrets and configuration, show the upload before calling.
9. Translation cache and glossary for consistency and cost.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
