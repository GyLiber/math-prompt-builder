# Math Prompt Builder

A Python application that extracts selected mathematical text from PDF documents and generates structured prompts for use with ChatGPT.

The purpose of this tool is to reduce repetitive preparation work when studying mathematics by automating the extraction, formatting, and preparation of learning prompts.

## Current Status

Version: 0.2.0

This project is currently under active development.

The current version provides:

- PDF text extraction.
- Interactive PDF file selection from an input directory.
- Selection of specific PDF pages.
- Text normalization.
- Prompt template integration.
- Prompt-size-aware text chunking.
- Generation of ChatGPT-ready prompt files.
- PDF name included in generated output filenames.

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

## Usage

Run the application with an input directory:

```bash
PYTHONPATH=src python -m math_prompt_builder.main input/
```

The application displays the PDF files in the directory and allows the user to select one interactively.

To select specific pages from the selected PDF:

```bash
PYTHONPATH=src python -m math_prompt_builder.main input/ --pages 10-25
```

Page specifications may be:

```
5
5-12
5,8,11
5-8,12,20-25
```

A PDF file may also be supplied directly:

```bash
PYTHONPATH=src python -m math_prompt_builder.main input/example.pdf
```

Generated prompts are written to:

```
output/
```

Output filenames identify their source PDF:

```
example_prompt_001.txt
example_prompt_002.txt
```

## Project Structure

```
math-prompt-builder/

├── input/
├── output/
├── logs/
├── templates/
├── docs/
├── src/
│   └── math_prompt_builder/
│       ├── main.py
│       ├── cli.py
│       ├── paths.py
│       ├── config.py
│       ├── validator.py
│       ├── exceptions.py
│       ├── extractor.py
│       ├── pages.py
│       ├── chunker.py
│       ├── templater.py
│       ├── writer.py
│       ├── logger.py
│       └── tui/
│           └── pdf_browser.py
└── README.md
```

## AI Collaboration Acknowledgement

This repository's design, implementation, documentation, and development process were produced through iterative collaboration with ChatGPT, which acted as the lead developer throughout the project.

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
- The user must manually provide the PDF page range to process.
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
