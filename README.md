# Math Prompt Builder

A Python application that extracts selected mathematical text from PDF documents and generates structured prompts for use with ChatGPT.

The purpose of this tool is to reduce repetitive preparation work when studying mathematics by automating the extraction, formatting, and preparation of learning prompts.

## Current Status

Version: 0.1.0

This project is currently under active development.

The current version provides:

- PDF text extraction.
- Selection of specific PDF pages.
- Text normalization.
- Prompt template integration.
- Prompt-size-aware text chunking.
- Generation of ChatGPT-ready prompt files.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd math-prompt-builder
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run from the project root:

```bash
PYTHONPATH=src python -m math_prompt_builder.main input/example.pdf
```

Select specific pages:

```bash
PYTHONPATH=src python -m math_prompt_builder.main \
input/example.pdf \
--pages 10-25
```

Generated prompts are written to:

```
output/
```

## Project Structure

```
math-prompt-builder/

├── input/
├── output/
├── logs/
├── templates/
├── src/
│   └── math_prompt_builder/
├── docs/
└── README.md
```

## AI Collaboration Acknowledgement

This repository was developed through iterative collaboration between the repository owner and ChatGPT.

ChatGPT assisted with:

- Architecture design.
- Implementation planning.
- Code generation.
- Documentation structure.
- Software engineering decisions.

The repository owner directed the project goals, reviewed proposed changes, tested implementations, and made final decisions regarding acceptance of changes.

## Limitations

Current limitations include:

- No direct ChatGPT API integration.
- No OCR support for scanned PDFs.
- Page selection is manually provided by the user.
- Mathematical formula extraction quality depends on the PDF source.
- Automated testing is still being expanded.

## Future Development

Possible future improvements:

- Automated testing expansion.
- Direct ChatGPT API integration.
- Improved mathematical PDF handling.
- Better document navigation support.

## License

MIT License.
