# plainwords

A local writing review tool for checking whether English text is likely to be difficult to scan. It reports readability estimates and points to long sentences and words without rewriting the author's work.

![Workflow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![MIT](https://img.shields.io/badge/License-MIT-green) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-brightgreen)

## Features
- Calculates Flesch Reading Ease and Flesch–Kincaid grade estimates.
- Reports sentence and word counts plus average sentence length.
- Lists unusually long words and long sentences.
- Works with plain text files or standard input.

## Requirements
Python 3.10 or newer. No third-party packages are required.

## Run
```bash
python3 main.py sample.txt --json
cat draft.txt | python3 main.py
```

The scores are rough English-language estimates. They do not measure writing quality, factual accuracy or suitability for a particular audience.

## Tests
```bash
python3 -m unittest discover -v
```

## Layout
```text
main.py
tests/test_main.py
assets/flow.svg
.github/workflows/test.yml
```

## Contributing
Include a short before/after example in bug reports. Run the tests before opening a pull request.

## License
MIT. See [LICENSE](LICENSE).
