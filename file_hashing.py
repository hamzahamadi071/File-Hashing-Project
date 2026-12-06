
import hashlib
import argparse
import json
from pathlib import Path


def calculate_hash(file_path, algorithm):
    """Calculate the hash value of a file."""

    hash_object = hashlib.new(algorithm)

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            hash_object.update(chunk)

    return hash_object.hexdigest()



def save_hash(file_path, algorithm, hash_value, hashes_file):
    """Save a hash record to the hashes file."""

    records = []

    if hashes_file.exists() and hashes_file.stat().st_size > 0:
        try:
            with open(hashes_file, "r") as file:
                records = json.load(file)

            if not isinstance(records, list):
                raise ValueError("Invalid hashes file format.")

        except json.JSONDecodeError:
            raise ValueError("The hashes file contains invalid JSON.")

    record = {
        "file": str(file_path.resolve()),
        "algorithm": algorithm,
        "hash": hash_value
    }

    records = [
        item for item in records
        if not (
            item["file"] == record["file"]
            and item["algorithm"] == algorithm
        )
    ]

    records.append(record)

    with open(hashes_file, "w") as file:
        json.dump(records, file, indent=4)



def compare_hash(file_path, algorithm, hashes_file):
    """Compare a file hash with a previously saved hash."""

    if not hashes_file.exists():
        raise FileNotFoundError("Hashes file does not exist.")

    with open(hashes_file, "r") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("Invalid hashes file format.")

    matching_record = next(
        (
            item for item in records
            if item["file"] == str(file_path.resolve())
            and item["algorithm"] == algorithm
        ),
        None
    )

    if matching_record is None:
        print("No saved hash found for this file and algorithm.")
        return

    current_hash = calculate_hash(file_path, algorithm)
    saved_hash = matching_record["hash"]

    if current_hash == saved_hash:
        print("SUCCESS: The file has not changed.")
    else:
        print("WARNING: The file has been modified!")


def main():
    parser = argparse.ArgumentParser(
        description="File Hashing Tool - Generate and compare file hashes."
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    algorithms = sorted(hashlib.algorithms_available)

    # Generate command
    generate_parser = subparsers.add_parser(
        "generate",
        help="Generate a hash for a file."
    )

    generate_parser.add_argument(
        "--file",
        required=True,
        help="Path to the file."
    )

    generate_parser.add_argument(
        "--algorithm",
        choices=algorithms,
        default="sha256",
        help="Hashing algorithm (default: sha256)."
    )

    generate_parser.add_argument(
        "--save",
        action="store_true",
        help="Save the hash to the hashes file."
    )

    generate_parser.add_argument(
        "--print",
        action="store_true",
        dest="print_hash",
        help="Print the hash to the terminal."
    )

    generate_parser.add_argument(
        "--output",
        default="hashes.txt",
        help="Hashes file path (default: hashes.txt)."
    )

    # Compare command
    compare_parser = subparsers.add_parser(
        "compare",
        help="Compare a file against a saved hash."
    )

    compare_parser.add_argument(
        "--file",
        required=True,
        help="Path to the file."
    )

    compare_parser.add_argument(
        "--algorithm",
        choices=algorithms,
        default="sha256",
        help="Hashing algorithm (default: sha256)."
    )

    compare_parser.add_argument(
        "--output",
        default="hashes.txt",
        help="Hashes file path (default: hashes.txt)."
    )

    # List algorithms command
    subparsers.add_parser(
        "list-algorithms",
        help="Display available hashing algorithms."
    )

    args = parser.parse_args()

    try:
        if args.command == "generate":

            file_path = Path(args.file)
            hashes_file = Path(args.output)

            if not file_path.is_file():
                raise FileNotFoundError(
                    f"File not found: {file_path}"
                )

            if not args.save and not args.print_hash:
                parser.error(
                    "Use --save, --print, or both."
                )

            hash_value = calculate_hash(
                file_path,
                args.algorithm
            )

            if args.print_hash:
                print(f"File: {file_path}")
                print(f"Algorithm: {args.algorithm}")
                print(f"Hash: {hash_value}")

            if args.save:
                save_hash(
                    file_path,
                    args.algorithm,
                    hash_value,
                    hashes_file
                )
                print(f"Hash saved to: {hashes_file}")

        elif args.command == "compare":

            file_path = Path(args.file)
            hashes_file = Path(args.output)

            if not file_path.is_file():
                raise FileNotFoundError(
                    f"File not found: {file_path}"
                )

            compare_hash(
                file_path,
                args.algorithm,
                hashes_file
            )

        elif args.command == "list-algorithms":

            print("Available hashing algorithms:")
            for algorithm in algorithms:
                print(f"- {algorithm}")

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
