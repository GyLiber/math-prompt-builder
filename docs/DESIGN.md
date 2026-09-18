# Math Prompt Builder
## Software Design Document

**Project:** Math Prompt Builder

**Version:** 1.0.0

**Status:** Draft

**Author:** Gyile

---

# 1. Purpose

Math Prompt Builder is a command-line application that automates the repetitive process of extracting mathematical text from PDF documents and preparing prompt-ready files for use with ChatGPT.

The objective is to reduce manual effort while producing consistent, reusable prompts for mathematical study.

---

# 2. Problem Statement

Preparing mathematical material for ChatGPT currently requires repeatedly performing the following manual tasks:

1. Open a PDF.
2. Locate suitable mathematical text.
3. Copy an appropriate amount of text.
4. Paste the text into a prompt template.
5. Save or submit the completed prompt.

These repetitive actions consume time and reduce study efficiency.

---

# 3. Proposed Solution

Develop a command-line application that:

1. Reads a PDF document.
2. Extracts mathematical text.
3. Splits the extracted text into prompt-sized chunks.
4. Inserts each chunk into a predefined prompt template.
5. Writes completed prompts to output files.

The generated files are immediately ready for copy-and-paste into ChatGPT.

---

# 4. Project Objectives

## Primary Objective

Produce a simple, reliable, and professionally documented command-line application that automates the creation of ChatGPT-ready prompts from mathematical PDF documents.

## Secondary Objectives

- Minimize repetitive manual work.
- Produce consistent prompt formatting.
- Keep Version 1.0.0 simple and maintainable.
- Establish a solid foundation for future versions.
- Demonstrate professional software engineering practices.

---

# 5. Version 1.0.0 Scope

## Included

- Read a single PDF document.
- Extract text from the PDF.
- Split extracted text into prompt-sized chunks.
- Load a prompt template from a file.
- Insert each text chunk into the template.
- Write one output file per generated prompt.
- Create output directories when required.
- Report execution status through the command line.
- Record execution details using logging.

## Excluded

The following are intentionally excluded from Version 1.0.0:

- ChatGPT API integration.
- OCR for scanned PDFs.
- Graphical User Interface (GUI).
- Processing multiple PDFs in one execution.
- Mathematical content analysis.
- Automatic prompt optimization.
- Cloud storage integration.
- Database support.
- Parallel processing.
- Web application support.

---

# 6. Functional Requirements

## FR-01 — Input PDF

The application shall accept the path to a single PDF document supplied by the user through the command line.

---

## FR-02 — PDF Validation

The application shall verify that the supplied PDF exists and is readable before processing begins.

---

## FR-03 — Text Extraction

The application shall extract all textual content from the PDF in page order.

---

## FR-04 — Text Normalization

The application shall normalize the extracted text by removing unnecessary whitespace while preserving paragraph separation.

---

## FR-05 — Prompt Chunk Generation

The application shall divide the normalized text into chunks that do not exceed the configured maximum chunk size.

---

## FR-06 — Prompt Template Loading

The application shall load a prompt template from a template file.

---

## FR-07 — Prompt Construction

The application shall replace the template placeholder with one extracted text chunk to produce a complete prompt.

---

## FR-08 — Output Generation

The application shall generate one output file for each completed prompt.

---

## FR-09 — Output Directory

The application shall automatically create the output directory if it does not already exist.

---

## FR-10 — Logging

The application shall record significant execution events in a log file.

---

## FR-11 — Error Reporting

The application shall display clear error messages whenever processing cannot continue.

---

## FR-12 — Successful Completion

The application shall notify the user when prompt generation has completed successfully.

---

# 7. Non-Functional Requirements

## NFR-01 — Simplicity

The application shall prioritize simplicity over feature completeness.

---

## NFR-02 — Maintainability

The source code shall be organized into small, well-defined modules, each with a single responsibility.

---

## NFR-03 — Readability

The source code shall follow consistent naming conventions, formatting, and documentation practices.

---

## NFR-04 — Reliability

The application shall fail gracefully and provide informative error messages when execution cannot continue.

---

## NFR-05 — Portability

The application shall execute on Linux systems supporting Python 3.12 or later.

---

## NFR-06 — Performance

The application shall process typical mathematics lecture notes and textbook chapters without unnecessary delays.

---

## NFR-07 — Configurability

Frequently changed values shall be configurable without requiring modifications to the application source code.

---

## NFR-08 — Testability

Core application components shall be independently testable.

---

## NFR-09 — Reproducibility

Given identical inputs and configuration, the application shall produce identical outputs.

---

## NFR-10 — Documentation

The project shall include sufficient documentation to allow another developer to understand, build, execute, and maintain the software.

---

# 8. Assumptions and Constraints

## Assumptions

- The input PDF contains selectable text.
- The supplied PDF is written primarily in English.
- The user has permission to read the PDF.
- Python 3.12 or later is installed.
- Required project dependencies are installed.
- The prompt template file exists before execution.

---

## Constraints

- Version 1.0.0 processes one PDF per execution.
- No OCR support is provided.
- No internet connection is required.
- No ChatGPT API integration is included.
- The application is command-line only.
- The application stores no persistent data other than generated output and log files.

---
# 9. Acceptance Criteria

Version 1.0.0 shall be considered complete when all of the following conditions are satisfied:

- The application accepts a PDF file path from the command line.
- The application validates the supplied PDF before processing.
- The application extracts text from the PDF.
- The application normalizes the extracted text.
- The application divides the text into prompt-sized chunks.
- The application loads the prompt template from a file.
- The application generates one completed prompt for each text chunk.
- The application writes all generated prompts to the output directory.
- The application creates the output directory automatically when required.
- The application records execution events in a log file.
- The application reports clear error messages for recoverable failures.
- The application exits successfully after prompt generation completes.
- The project builds and executes following the documented installation steps.
- The repository contains complete documentation for installation, usage, and development.

---

# 10. System Architecture

## Overview

Version 1.0.0 follows a modular architecture in which each module is responsible for one well-defined task.

```
            User
              │
              ▼
     Command Line Interface
              │
              ▼
       PDF Text Extractor
              │
              ▼
      Text Normalizer
              │
              ▼
       Prompt Chunker
              │
              ▼
      Template Processor
              │
              ▼
       Output Generator
              │
              ▼
        Generated Prompts
```

## Components

### Command Line Interface

- Receives user input.
- Validates command-line arguments.
- Starts application execution.

### PDF Text Extractor

- Opens the PDF.
- Extracts text in page order.
- Returns extracted text.

### Text Normalizer

- Cleans extracted text.
- Removes unnecessary whitespace.
- Preserves logical paragraph boundaries.

### Prompt Chunker

- Divides text into configurable prompt-sized chunks.
- Preserves chunk ordering.

### Template Processor

- Loads the prompt template.
- Replaces the template placeholder with one text chunk.

### Output Generator

- Creates the output directory.
- Writes one prompt file per generated chunk.

### Logger

- Records application execution events.
- Records warnings and errors.

---
# 11. Data Flow

The application processes data through a linear pipeline.

```
Input PDF
    │
    ▼
Validate PDF
    │
    ▼
Extract Text
    │
    ▼
Normalize Text
    │
    ▼
Split Into Chunks
    │
    ▼
Load Prompt Template
    │
    ▼
Generate Prompt
    │
    ▼
Write Output File
    │
    ▼
Repeat Until Complete
    │
    ▼
Display Success Message
```

## Processing Sequence

1. Receive the PDF path from the command line.
2. Verify that the PDF exists and is readable.
3. Extract text from the PDF.
4. Normalize the extracted text.
5. Divide the text into prompt-sized chunks.
6. Load the prompt template.
7. Generate one completed prompt for each chunk.
8. Write each prompt to an output file.
9. Record execution details in the log file.
10. Report successful completion to the user.

---

# 12. Module Responsibilities

The application is divided into small, single-purpose modules. Each module is responsible for one area of the system.

---

## main.py

**Responsibility**

Application entry point.

**Responsibilities**

- Start application execution.
- Coordinate the overall workflow.
- Return an appropriate exit status.

---

## cli.py

**Responsibility**

Command-line interface.

**Responsibilities**

- Parse command-line arguments.
- Validate user input.
- Pass validated values to the application.

---

## extractor.py

**Responsibility**

PDF text extraction.

**Responsibilities**

- Open the PDF.
- Extract text from every page.
- Return extracted text.

---

## normalizer.py

**Responsibility**

Text normalization.

**Responsibilities**

- Remove unnecessary whitespace.
- Preserve logical paragraph structure.
- Return normalized text.

---

## chunker.py

**Responsibility**

Prompt chunk generation.

**Responsibilities**

- Divide normalized text into prompt-sized chunks.
- Preserve ordering.
- Return the generated chunks.

---

## templater.py

**Responsibility**

Prompt generation.

**Responsibilities**

- Load the prompt template.
- Replace the template placeholder.
- Return completed prompts.

---

## writer.py

**Responsibility**

Output generation.

**Responsibilities**

- Create output directories.
- Write generated prompt files.
- Report write failures.

---

## logger.py

**Responsibility**

Application logging.

**Responsibilities**

- Configure logging.
- Record execution events.
- Record warnings and errors.

---

## config.py

**Responsibility**

Application configuration.

**Responsibilities**

- Store application constants.
- Store configurable settings.
- Provide configuration values to other modules.

---


>[!caution] **Using GPT-mini below**

# 13. Directory Structure

The Version 1.0.0 repository shall follow the structure below.

```
math-prompt-builder/

├── README.md
├── LICENSE
├── CHANGELOG.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
│
├── docs/
│   └── DESIGN.md
│
├── templates/
│   └── prompt.md
│
├── src/
│   └── math_prompt_builder/
│       ├── __init__.py
│       ├── main.py
│       ├── cli.py
│       ├── config.py
│       ├── extractor.py
│       ├── normalizer.py
│       ├── chunker.py
│       ├── templater.py
│       ├── writer.py
│       └── logger.py
│
├── tests/
│   ├── test_extractor.py
│   ├── test_normalizer.py
│   ├── test_chunker.py
│   └── test_templater.py
│
├── input/
│
├── output/
│
└── logs/
```

---

# Directory Purpose

## docs/

Contains project documentation and design decisions.

---

## templates/

Contains user-editable prompt templates.

---

## src/

Contains all application source code.

---

## tests/

Contains automated tests.

---

## input/

Default location for PDF files supplied for processing.

---

## output/

Default location for generated prompt files.

---

## logs/

Stores application execution logs.

---

# 14. Technology Stack

## Programming Language

**Python 3.12+**

Reason:

- Strong support for text processing.
- Mature PDF processing libraries.
- Suitable for command-line applications.
- Large ecosystem and maintainability.

---

## PDF Processing

**PyMuPDF**

Purpose:

- Extract text from PDF documents.
- Access PDF pages programmatically.

---

## Testing Framework

**pytest**

Purpose:

- Create automated tests.
- Verify module behavior.

---

## Code Formatting

**black**

Purpose:

- Maintain consistent source formatting.

---

## Code Quality

**ruff**

Purpose:

- Detect common programming errors.
- Maintain code quality standards.

---

## Version Control

**Git**

Purpose:

- Track development history.
- Manage project versions.

---

## Repository Hosting

**GitHub**

Purpose:

- Store source code.
- Demonstrate software engineering capability.
- Provide project documentation.

---

## Development Environment

Primary environment:

```
Operating System:
Ubuntu Linux

Editor:
Vim or VS Code

Shell:
Bash

Python Environment:
venv
```

---

## Dependencies

Version 1.0.0 shall minimize external dependencies.

Required runtime dependency:

```
PyMuPDF
```

Development dependencies:

```
pytest
black
ruff
```

---

# 15. Configuration Design

## Purpose

Configuration allows commonly changed application values to be modified without changing source code.

---

# Configuration Values

The following values shall be configurable:

## Maximum Chunk Size

Defines the maximum size of extracted text included in one generated prompt.

Example:

```
MAX_CHUNK_SIZE = 7000
```

---

## Template Location

Defines the location of the prompt template file.

Example:

```
templates/prompt.md
```

---

## Output Directory

Defines where generated prompt files are stored.

Example:

```
output/
```

---

## Log Directory

Defines where execution logs are stored.

Example:

```
logs/
```

---

## Configuration Approach

Version 1.0.0 shall use a Python configuration module.

Location:

```
src/math_prompt_builder/config.py
```

The configuration file shall contain constants only.

Example:

```python
MAX_CHUNK_SIZE = 7000

TEMPLATE_PATH = "templates/prompt.md"

OUTPUT_DIRECTORY = "output"

LOG_DIRECTORY = "logs"
```

---

# Design Decision

A separate configuration file is preferred over hard-coded values because:

- Users can adjust behavior easily.
- Future versions can migrate to external configuration files.
- Source code remains focused on application logic.

---

# 16. Error Handling Strategy

## Purpose

The application shall handle failures predictably and provide useful information to the user.

---

# Error Categories

## Input Errors

Examples:

- PDF file does not exist.
- PDF file cannot be opened.
- Invalid command-line arguments.

Response:

- Display a clear error message.
- Stop execution safely.

---

## Processing Errors

Examples:

- PDF text extraction failure.
- Template loading failure.
- Invalid generated output.

Response:

- Record the error in the log.
- Display an explanation to the user.
- Exit with a failure status.

---

## Output Errors

Examples:

- Cannot create output directory.
- Cannot write generated files.
- Insufficient permissions.

Response:

- Record the failure.
- Notify the user.
- Stop execution safely.

---

# Error Handling Principles

The application shall:

- Never silently ignore failures.
- Provide human-readable messages.
- Log technical details for debugging.
- Avoid exposing unnecessary internal details to normal users.

---

# Exit Status

The application shall use standard exit codes:

```
0
```

Successful execution.

```
1
```

Execution failure.

---

# 17. Logging Design

## Purpose

Logging provides a record of application execution for debugging, verification, and maintenance.

---

# Log Location

Logs shall be stored in:

```
logs/
```

Example:

```
logs/application.log
```

---

# Logging Levels

The application shall use the following logging levels:

## INFO

Normal application events.

Examples:

- Application started.
- PDF loaded.
- Text extraction completed.
- Prompt generation completed.

---

## WARNING

Unexpected but recoverable situations.

Examples:

- Empty PDF page encountered.
- Output directory already exists.

---

## ERROR

Execution failures.

Examples:

- Unable to read PDF.
- Unable to write output file.

---

# Logged Information

Each log entry shall include:

- Timestamp.
- Logging level.
- Event description.

Example:

```
2026-08-05 10:00:00 INFO PDF extraction completed
```

---

# Design Decision

Logging shall use Python's built-in `logging` module.

Reason:

- No additional dependency required.
- Standard Python practice.
- Suitable for command-line applications.

---


# 18. Testing Strategy

## Purpose

Testing ensures that individual components behave correctly and that future changes do not introduce unexpected failures.

---

# Testing Framework

The project shall use:

```
pytest
```

---

# Unit Testing Scope

The following modules shall contain automated tests:

## extractor.py

Tests:

- PDF text extraction succeeds.
- Invalid PDF handling.

---

## normalizer.py

Tests:

- Excess whitespace removal.
- Preservation of readable text structure.

---

## chunker.py

Tests:

- Text is divided correctly.
- Chunk size limits are respected.
- Chunk ordering is preserved.

---

## templater.py

Tests:

- Template loading succeeds.
- Placeholder replacement works correctly.

---

## writer.py

Tests:

- Output files are created.
- Output directory creation works correctly.

---

# Testing Principles

The project shall:

- Test core logic independently.
- Avoid relying only on manual testing.
- Maintain simple reproducible tests.
- Run tests before release.

---

# Version 1.0.0 Test Requirement

Version 1.0.0 is complete only when:

```
pytest
```

executes successfully with all tests passing.

---

# 19. Future Development Roadmap

Future versions may extend the functionality of Math Prompt Builder.

These features are intentionally excluded from Version 1.0.0 to maintain simplicity and reliability.

---

# Version 1.1.0 — Multi-PDF Support

Planned features:

- Process multiple PDF documents.
- Process entire directories.
- Maintain document metadata.

---

# Version 1.2.0 — Improved Output Management

Planned features:

- Custom output naming.
- Prompt numbering.
- Better file organization.

---

# Version 1.3.0 — Mathematical Metadata

Planned features:

- Record source document information.
- Store page references.
- Add topic labels.

---

# Version 2.0.0 — ChatGPT API Integration

Planned features:

- Direct API communication.
- Automatic response retrieval.
- Save generated explanations.

---

# Version 3.0.0 — Knowledge Search

Planned features:

- Search across mathematical documents.
- Find related concepts.
- Create study collections.

---

# Version 4.0.0 — Intelligent Study Assistant

Possible features:

- Semantic document search.
- Retrieval-Augmented Generation (RAG).
- Mathematical learning workflows.

---

# Roadmap Principle

Future development shall preserve the original objective:

> Reduce repetitive study workflow actions while maintaining control, transparency, and reliability.

---

# 20. Design Decisions

This section records important technical decisions made during development.

---

## Decision 1 — Command-Line Application

Decision:

Version 1.0.0 will be implemented as a command-line application.

Reason:

- Faster development.
- Easier testing.
- Suitable for technical workflows.
- Avoids unnecessary interface complexity.

---

## Decision 2 — Local Processing

Decision:

PDF processing will occur locally.

Reason:

- Protects user documents.
- Removes dependency on external services.
- Improves reliability.

---

## Decision 3 — No AI Integration in Version 1.0.0

Decision:

The application will generate prompts but will not communicate with ChatGPT directly.

Reason:

- Keeps the core tool simple.
- Avoids API dependency.
- Separates document preparation from AI interaction.

---

## Decision 4 — Modular Architecture

Decision:

The application will be divided into independent modules.

Reason:

- Improves maintainability.
- Allows isolated testing.
- Supports future expansion.

---

## Decision 5 — Minimal Dependencies

Decision:

Only essential external libraries will be used.

Reason:

- Reduces installation problems.
- Improves portability.
- Keeps the project understandable.

---

## Decision 6 — Configuration Over Hard-Coding

Decision:

Adjustable values will be stored in configuration.

Reason:

- Allows customization.
- Reduces future code changes.
- Improves maintainability.

---

## Decision 7 — Documentation Before Implementation

Decision:

The design document is created before source code.

Reason:

- Clarifies requirements.
- Prevents uncontrolled feature growth.
- Creates a development reference.

---

# 21. Version 1.0.0 Completion Checklist

The following checklist defines the minimum requirements for the first release.

---

## Documentation

- [ ] Design document completed.
- [ ] README completed.
- [ ] Installation instructions documented.
- [ ] Usage examples documented.
- [ ] Development instructions documented.

---

## Project Setup

- [ ] Repository initialized.
- [ ] Python virtual environment configured.
- [ ] Dependencies documented.
- [ ] Project structure created.

---

## Core Functionality

- [ ] PDF input supported.
- [ ] PDF validation implemented.
- [ ] Text extraction implemented.
- [ ] Text normalization implemented.
- [ ] Text chunking implemented.
- [ ] Prompt template processing implemented.
- [ ] Output generation implemented.
- [ ] Logging implemented.
- [ ] Error handling implemented.

---

## Quality Assurance

- [ ] Automated tests created.
- [ ] All tests pass.
- [ ] Code formatted.
- [ ] Code quality checks pass.

---

## Release Preparation

- [ ] Version number updated to 1.0.0.
- [ ] Changelog updated.
- [ ] Git history is clean.
- [ ] Repository contains complete documentation.
- [ ] First release tagged.

---



# 22. Version 0.2.0 Functional Additions

Version 0.2.0 extends Version 0.1.0 with the following user workflow improvements.

## PDF Directory Browser

The application shall accept a directory containing PDF files and display those files through a terminal user interface.

The user shall be able to select a PDF from the displayed list.

## Page Selection

The application shall allow the user to specify which PDF pages are processed.

Supported specifications include:

- Single pages.
- Inclusive page ranges.
- Comma-separated pages.
- Mixed page and range specifications.

## Output File Identification

Generated prompt filenames shall contain the source PDF filename.

Example:

```text
analysis_textbook_prompt_001.txt
```

The prompt template itself shall remain unchanged by the application.

# End of Design Document

```
Math Prompt Builder
Version 1.0.0
```

---
