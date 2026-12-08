
import argparse
import json
import urllib.parse
from datetime import date
from pathlib import Path

import pandas as pd
import requests
from acl_anthology import Anthology


SEARCH_MODES = ["author-based", "keyword-based"]
OUTPUT_FORMATS = ["csv", "json", "bibtex"]

# Load the ACL Anthology repository
anthology = Anthology.from_repo()


def paper_to_dict(unique_ids: set, paper_object) -> tuple | None:
    """
    Extract relevant metadata from a Paper object.

    Avoid processing papers that have already been collected.
    """

    full_id = str(paper_object.full_id) if paper_object.full_id else ""

    if full_id and full_id in unique_ids:
        return None

    if full_id:
        unique_ids.add(full_id)

    authors = [
        f"{author.name.first} {author.name.last}"
        for author in paper_object.authors
        if getattr(author, "name", None)
    ]

    doi = str(paper_object.doi) if paper_object.doi else ""

    urls = []

    if paper_object.urls:
        for url_tuple in paper_object.urls:
            url_reference = url_tuple[1]
            url = getattr(url_reference, "name", None)

            if url:
                urls.append(url)

    metadata = {
        "title": str(paper_object.title) if paper_object.title else "",
        "authors": ", ".join(authors),
        "year": str(paper_object.year) if paper_object.year else "",
        "DOI": doi,
        "urls": ", ".join(urls),
        "abstract": str(paper_object.abstract) if paper_object.abstract else "",
    }

    return doi, metadata


def search_by_author(author_names: list[str]) -> tuple[list[str], list[dict]]:
    """
    Search for papers associated with one or more authors.
    """

    metadata_file = []
    dois = []
    unique_ids = set()

    for name in author_names:
        people = anthology.find_people(name)

        if not people:
            print(f"No author found for search term: {name}")
            continue

        for person in people:
            for paper in person.papers():

                result = paper_to_dict(unique_ids, paper)

                if result is None:
                    continue

                doi, metadata = result

                metadata_file.append(metadata)

                if doi and doi not in dois:
                    dois.append(doi)

    return dois, metadata_file


def search_by_keyword(keywords: list[str]) -> tuple[list[str], list[dict]]:
    """
    Search for papers whose titles contain one or more keywords.
    """

    metadata_file = []
    dois = []
    unique_ids = set()

    for paper in anthology.papers():

        title = str(paper.title).casefold()

        if any(keyword.casefold() in title for keyword in keywords):

            result = paper_to_dict(unique_ids, paper)

            if result is None:
                continue

            doi, metadata = result

            metadata_file.append(metadata)

            if doi and doi not in dois:
                dois.append(doi)

    return dois, metadata_file


def retrieve_bibtex(doi: str) -> str | None:
    """
    Retrieve a BibTeX entry using DOI content negotiation.
    """

    url = "https://doi.org/" + urllib.parse.quote(str(doi), safe="/")

    headers = {
        "Accept": "application/x-bibtex",
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        return response.text

    except requests.RequestException as error:
        print(f"Could not retrieve BibTeX for DOI {doi}: {error}")
        return None


def write_json(metadata: list[dict], output_file: Path) -> None:
    """Write metadata to a JSON file."""

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=4)

    print(f"JSON saved to: {output_file}")


def write_csv(metadata: list[dict], output_file: Path) -> None:
    """Write metadata to a CSV file."""

    dataframe = pd.DataFrame(metadata)

    dataframe.to_csv(
        output_file,
        sep="\t",
        index=False,
        encoding="utf-8"
    )

    print(f"CSV saved to: {output_file}")


def write_bibtex(dois: list[str], output_file: Path) -> None:
    """Retrieve and write BibTeX entries for a list of DOIs."""

    bibtex_entries = []

    for doi in dois:
        entry = retrieve_bibtex(doi)

        if entry and entry not in bibtex_entries:
            bibtex_entries.append(entry)

    with output_file.open("w", encoding="utf-8") as file:
        file.write("\n\n".join(bibtex_entries))

    print(f"Retrieved {len(bibtex_entries)} BibTeX entries.")
    print(f"BibTeX saved to: {output_file}")


def parse_args():
    """Configure command-line arguments."""

    parser = argparse.ArgumentParser(
        description="Extract bibliography information from ACL Anthology."
    )

    parser.add_argument(
        "-m", "--mode",
        choices=SEARCH_MODES,
        default="author-based",
        help="Select author-based or keyword-based search."
    )

    parser.add_argument(
        "-a", "--authors",
        nargs="+",
        help="One or more author names."
    )

    parser.add_argument(
        "-k", "--keywords",
        nargs="+",
        help="One or more keywords."
    )

    parser.add_argument(
        "-o", "--output",
        nargs="+",
        choices=OUTPUT_FORMATS,
        default=["csv", "json", "bibtex"],
        help="One or more output formats."
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("."),
        help="Directory for generated files."
    )

    return parser.parse_args()


def main() -> int:
    """Run the CLI application."""

    args = parse_args()

    # Validate search input
    if args.mode == "author-based":
        if not args.authors:
            print("Error: Please provide at least one author using -a.")
            return 1

        search_terms = [
            name.strip()
            for name in args.authors
            if name.strip()
        ]

        if not search_terms:
            print("Error: No valid author names provided.")
            return 1

        dois, metadata = search_by_author(search_terms)
        filename_base = search_terms[0].replace(" ", "_")

    else:
        if not args.keywords:
            print("Error: Please provide at least one keyword using -k.")
            return 1

        search_terms = [
            term.strip()
            for term in args.keywords
            if term.strip()
        ]

        if not search_terms:
            print("Error: No valid keywords provided.")
            return 1

        dois, metadata = search_by_keyword(search_terms)
        filename_base = search_terms[0].replace(" ", "_")

    # Add current date to filenames
    filename_base = f"{filename_base}_{date.today()}"

    # Create output directory if necessary
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # Export metadata
    if "csv" in args.output:
        write_csv(
            metadata,
            args.output_dir / f"{filename_base}.csv"
        )

    if "json" in args.output:
        write_json(
            metadata,
            args.output_dir / f"{filename_base}.json"
        )

    if "bibtex" in args.output:
        write_bibtex(
            dois,
            args.output_dir / f"{filename_base}.bib"
        )

    print(f"\nSearch completed. Found {len(metadata)} papers.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())