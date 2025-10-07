# NLP_Project

![PyPI version](https://img.shields.io/pypi/v/python-boilerplate.svg)
[![Documentation Status](https://readthedocs.org/projects/python-boilerplate/badge/?version=latest)](https://python-boilerplate.readthedocs.io/en/latest/?version=latest)

Python Boilerplate contains all the boilerplate you need to create a Python package.

* PyPI package: https://pypi.org/project/python-boilerplate/
* Free software: MIT License
* Documentation: https://python-boilerplate.readthedocs.io.

## Overview
This project is a Natural Language Processing (NLP) toolkit that provides functionalities for text tokenization, stopword filtering, and stemming. It includes a modularized codebase, a Command Line Interface (CLI), and a Jupyter notebook for experimentation.

## Features
- **Tokenization**: Split text into individual words or sentences.
- **Stopword Filtering**: Remove common stopwords from text.
- **Stemming**: Reduce words to their root forms.
- **CLI**: Process text directly from the command line.
- **Jupyter Notebook**: Experiment with NLP tasks interactively.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/athulsivan/NLP_Project.git
   cd NLP_Project
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Interface (CLI)
Run the CLI to process text:
- Tokenize text:
  ```bash
  python src/cli.py "Your text here" --tokenize
  ```
- Filter stopwords:
  ```bash
  python src/cli.py "Your text here" --filter
  ```
- Stem words:
  ```bash
  python src/cli.py "Your text here" --stem
  ```

### Jupyter Notebook
1. Open the notebook:
   ```bash
   jupyter notebook notebooks/nlp_start.ipynb
   ```
2. Follow the cells to experiment with tokenization, stopword filtering, and stemming.

## Project Structure
```
NLP_Project/
├── src/
│   ├── data_processing.py  # Core NLP functions
│   ├── main.py             # Main script for text processing
│   └── cli.py              # Command Line Interface
├── notebooks/
│   └── nlp_start.ipynb     # Jupyter notebook for experimentation
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── tests/                  # Unit tests
```

## Contributing
Contributions are welcome! Please see the `CONTRIBUTING.md` file for guidelines.

## License
This project is licensed under the MIT License. See the `LICENSE` file for details.
