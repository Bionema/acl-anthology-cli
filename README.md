# ACL Anthology CLI

A command-line tool to search the [ACL Anthology](https://aclanthology.org/) and extract bibliographic metadata from scientific publications.

The tool supports author-based and keyword-based searches and exports the results in CSV, JSON, and BibTeX formats.

## Features

- **Author-based search:** Find publications associated with one or more authors.
- **Keyword-based search:** Search for keywords in publication titles.
- **Metadata extraction:** Retrieve publication titles, authors, publication years, DOIs, URLs, and abstracts.
- **Duplicate detection:** Avoid duplicate publications using their unique ACL Anthology IDs.
- **Multiple export formats:** Export results as CSV, JSON, and BibTeX.
- **Custom output directory:** Choose where generated files are saved.
- **Multiple search terms:** Search for several authors or keywords in one command.

## Requirements

- Python 3.10 or newer
- Git, if required by the repository-loading mechanism used by `acl-anthology`
- The Python dependencies listed in `pyproject.toml`

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/acl-anthology-cli.git
cd acl-anthology-cli
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install the project

```bash
python -m pip install -e .
```

After installation, the command `acl-search` should be available in the activated virtual environment.

## Usage

The general command syntax is:

```bash
acl-search [OPTIONS]
```

### Command-line arguments

| Argument | Description | Default |
|---|---|---|
| `-m`, `--mode` | Search mode: `author-based` or `keyword-based` | `author-based` |
| `-a`, `--authors` | One or more author names | None |
| `-k`, `--keywords` | One or more search keywords | None |
| `-o`, `--output` | One or more output formats: `csv`, `json`, `bibtex` | All formats |
| `--output-dir` | Directory for generated files | Current directory |
| `-h`, `--help` | Display help information | — |

## Examples

### Author-based search

Search for publications by one author:

```bash
acl-search -a "Sara Papi"
```

Search for publications by multiple authors:

```bash
acl-search -a "Sara Papi" "Marco Gaido"
```

### Keyword-based search

Search for publications whose