# Math Prompt Builder

Generate structured learning prompts from PDFs using selectable subject templates. The CLI works for mathematics, computer science and additional custom templates.

## Current capabilities

- Bundled **mathematics** and **computer-science** prompts (available after installation).
- Additional .md/.txt templates, including an existing local templates/prompt.md.
- Interactive template selection or explicit --template for scripts.
- Interactive PDF selection, direct PDF paths and optional page ranges.
- Prompt-size-aware text splitting, including long paragraphs.
- Separate output filenames for each PDF and template.
- Two terminal command names: math-prompt-builder and gyliber-prompt-builder.

## Install once (Ubuntu)

Python **3.10+** is supported. Install from a local checkout using pipx to expose commands in future terminals:

~~~bash
sudo apt install pipx
pipx ensurepath
git clone https://github.com/GyLiber/math-prompt-builder.git
cd math-prompt-builder
pipx install .
~~~

Open a new terminal if `pipx ensurepath` modified your PATH. Confirm:

~~~bash
math-prompt-builder --list-templates
~~~

You may use `gyliber-prompt-builder` as an equivalent command.

For a developer checkout using a virtual environment:

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
source .venv/bin/activate
python -m pytest -q
math-prompt-builder --help
~~~

If using pipx, reinstall from the updated repository checkout after pulling changes with `pipx install --force .`.

## Everyday usage

~~~bash
math-prompt-builder ~/input-math-prompt-builder/
~~~

Choose a template from the numbered menu (or press q to cancel). The existing terminal PDF browser then selects a file in the directory.

Non-interactive and explicit use:

~~~bash
math-prompt-builder --list-templates
math-prompt-builder ~/input-math-prompt-builder/ --template computer-science
math-prompt-builder ~/input-math-prompt-builder/ --template mathematics
math-prompt-builder ~/input-math-prompt-builder/exam.pdf --pages 5-12 --template computer-science
~~~

Page ranges support `5`, `5-12`, `5,8,11`, and `5-8,12,20-25`. Without `--pages`, the entire PDF is used.

By default, `output/` and `logs/` are created in the **current working directory**, not within the installed package. Set `--output PATH` if needed.

## Add a custom template

Create a directory named `templates/` in the **working directory** and add a UTF-8 file, such as `templates/architecture.md`:

~~~text
Use evidence-driven architecture reasoning to analyze the material below:

{TEXT}
~~~

The literal `{TEXT}` marker must appear **exactly once**. The source PDF text replaces it during generation.

Select this template by running:

~~~bash
math-prompt-builder exam.pdf --template architecture
~~~

To use templates stored elsewhere:

~~~bash
math-prompt-builder exam.pdf --template architecture --template-dir ~/study-templates
~~~

Precedence for equal template names: `--template-dir` > `./templates/` > bundled templates. Custom files are never overwritten during installation. If your original mathematics prompt lives at `templates/prompt.md`, select it using `--template prompt`. To replace the bundled mathematics template, create `templates/mathematics.md`.

When there are multiple templates but no interactive terminal, you must supply `--template NAME`.

## Generated files

Example outputs:

~~~text
output/exam_mathematics_prompt_001.txt
output/exam_computer-science_prompt_001.txt
~~~

Each generated file is limited to 30,000 characters of template plus inserted text. Running the same PDF and template again **replaces matching output files** but does not delete older extra chunks. Use `--output` with a fresh directory to retain a complete prior run.

## Limitations

- PDFs without embedded text require OCR elsewhere.
- Extraction can distort mathematical notation, code formatting and tabular layouts. Check the generated prompt against its source.
- The tool produces prompt files but does not call an LLM.
- Tests include template selection, output isolation, size splitting and the PDF browser.

## License

MIT License.
