# ACL Anthology CLI 📚

A Python command-line application to search the [ACL Anthology](https://aclanthology.org/) and extract bibliographic metadata from scientific publications in computational linguistics and natural language processing.

The application supports author-based and keyword-based searches and exports publication metadata into CSV, JSON, and BibTeX files.

## Features

- Search for publications by one or multiple authors.
- Search for publications using one or multiple keywords.
- Extract bibliographic metadata, including titles, authors, publication years, DOIs, URLs, and abstracts.
- Avoid duplicate publications when combining search results.
- Export results in CSV, JSON, and BibTeX formats.
- Select multiple output formats in a single command.
- Specify a custom output directory.
- Automatically generate filenames based on the search term and current date.
- Simple command-line interface (CLI).

## Requirements

- Python 3.10 or higher
- Internet connection (to retrieve publication metadata and BibTeX entries).
- Git, if required by the ACL Anthology repository-loading mechanism.

### Dependencies

- [acl-anthology](https://pypi.org/project/acl-anthology/) – Access to the ACL Anthology and its publication metadata.
- [requests](https://pypi.org/project/requests/) – HTTP requests to retrieve BibTeX entries through DOI content negotiation.
- [pandas](https://pypi.org/project/pandas/) – Handling and exporting bibliographic metadata to CSV.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/acl_anthology_cli.git
cd acl_anthology_cli
```

Create and activate a virtual environment:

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

Install the application:

```bash
python -m pip install -e .
```

## Usage

After installation, the application can be executed directly from the terminal using the `acl-search` command.

### Basic usage

Search for publications by an author (author-based search is the default mode):

```bash
acl-search -a "Sara Papi"
```

### Author-based search

Search for publications associated with one author:

```bash
acl-search -m author-based -a "Sara Papi"
```

Search for publications associated with multiple authors:

```bash
acl-search -m author-based -a "Sara Papi" "Marco Gaido"
```

### Keyword-based search

Search for publications whose titles contain a specific keyword:

```bash
acl-search -m keyword-based -k "machine translation"
```

Search using multiple keywords:

```bash
acl-search -m keyword-based -k "machine translation" "large language models"
```

Keyword searches are case-insensitive and currently examine publication titles only.

### Select output formats

By default, all three output formats (CSV, JSON, and BibTeX) are generated.

Generate only a CSV file:

```bash
acl-search -a "Sara Papi" -o csv
```

Generate CSV and JSON files:

```bash
acl-search -a "Sara Papi" -o csv json
```

Generate only a BibTeX file:

```bash
acl-search -a "Sara Papi" -o bibtex
```

### Specify an output directory

You can specify a custom directory for generated files:

```bash
acl-search -a "Sara Papi" --output-dir exports
```

The output directory is created automatically if it does not exist.

### Display help

```bash
acl-search --help
```

## Supported Search Modes

| Search Mode | Description |
|---|---|
| `author-based` | Search for publications associated with one or multiple authors. |
| `keyword-based` | Search for publications whose titles contain one or multiple keywords. |

## Supported Output Formats

| Format | Description |
|---|---|
| CSV | Export bibliographic metadata as a tab-separated file. |
| JSON | Export bibliographic metadata as a structured JSON file. |
| BibTeX | Retrieve and export BibTeX entries using publication DOIs. |

## Output

Generated filenames are based on the first author name or keyword and the current date.

For example, an author-based search for Sara Papi might generate:

```text
Sara_Papi_2026-12-08.csv
Sara_Papi_2026-12-08.json
Sara_Papi_2026-12-08.bib
```

The exported metadata includes:

| Field | Description |
|---|---|
| `title` | Publication title |
| `authors` | Publication authors |
| `year` | Publication year |
| `DOI` | Digital Object Identifier |
| `urls` | Available publication URLs |
| `abstract` | Publication abstract |

The CSV and JSON exports contain the extracted publication metadata.

BibTeX entries are retrieved separately through DOI content negotiation using the `https://doi.org/` service.

Publications without a DOI can still be included in the CSV and JSON exports but cannot be retrieved through the current DOI-based BibTeX workflow.

## API and Data Source

This project uses the [ACL Anthology](https://aclanthology.org/), an open digital archive of research papers in computational linguistics and natural language processing.

The application loads publication data from the official ACL Anthology repository using the `acl-anthology` Python package.

BibTeX entries are retrieved through DOI content negotiation using the `https://doi.org/` service.

## Project Structure

```text
acl_anthology_cli/
│
├── pyproject.toml
├── README.md
│
└── src/
    └── acl_anthology_cli/
        ├── __init__.py
        └── cli.py
```

## Limitations

- Keyword-based searches currently examine publication titles only, not abstracts or full texts.
- Author searches may return multiple matching people when names are ambiguous.
- BibTeX retrieval depends on the availability of a DOI and a compatible DOI response.
- Loading the ACL Anthology repository may require Git, depending on the repository-loading mechanism used by the installed `acl-anthology` package.

## License

This project is open source. Feel free to use, modify, and improve it.

A license file can be added to specify the exact terms of use.

---

**Developed with Python.**
