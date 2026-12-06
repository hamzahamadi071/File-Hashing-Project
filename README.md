# File Hashing Project

## Project Description

The File Hashing Project is a Python command-line application that generates and compares file hash values.

The program uses Python's hashlib library to generate hashes using different algorithms, including SHA256, SHA512, and MD5.

Users can generate hashes, display them in the terminal, save them to a file, and compare files against previously saved hash values. This helps users verify whether a file has been modified.

## Features

- Generate hash values for files.
- Support multiple hashing algorithms.
- Save hash values in a JSON-formatted file.
- Display hash values in the terminal.
- Compare files against previously saved hashes.
- Detect file modifications.
- Display available hashing algorithms.
- Handle errors such as missing files and invalid hash files.
- Support command-line arguments.

## Requirements

- Python 3.10 or newer.
- No additional third-party packages are required.

## Imported Modules

The project uses the following Python modules:

| Module | Purpose |
|---|---|
| hashlib | Generates file hash values using different algorithms. |
| argparse | Handles command-line arguments and user options. |
| json | Stores and reads hash records in JSON format. |
| pathlib | Handles file paths and checks whether files exist. |

All imported modules are included with Python, so no additional installation is required.

## Installation

1. Download or clone the project from GitHub.
2. Open the project folder in Visual Studio Code.
3. Make sure Python is installed.
4. Open a terminal in the project directory.

## How to Use

### 1. Display Help

```bash
python file_hashing.py --help
```

### 2. Generate and Display a Hash

```bash
python file_hashing.py generate --file sample.txt --algorithm sha256 --print
```

### 3. Generate and Save a Hash

```bash
python file_hashing.py generate --file sample.txt --algorithm sha256 --save
```

### 4. Generate, Display, and Save a Hash

```bash
python file_hashing.py generate --file sample.txt --algorithm sha512 --print --save
```

### 5. Compare a File

```bash
python file_hashing.py compare --file sample.txt --algorithm sha256
```

The program will display whether the file has changed since its hash was saved.

### 6. Display Available Algorithms

```bash
python file_hashing.py list-algorithms
```

### 7. Choose a Different Hashes File

```bash
python file_hashing.py generate --file sample.txt --algorithm sha256 --save --output my_hashes.txt
```

## Project Files

- `file_hashing.py` – Main Python application.
- `hashes.txt` – Stores generated hash records.
- `sample.txt` – Sample file used for testing.
- `README.md` – Project documentation.
- `.gitignore` – Specifies files Git should ignore.

## Error Handling

The application checks for common errors, including:

- Files that do not exist.
- Invalid JSON formatting in the hashes file.
- Unsupported hashing algorithms.
- Missing saved hash records.
- Invalid file paths.

## Testing

The application was tested using SHA256 and SHA512 algorithms.

Testing included:
- Generating and displaying file hashes.
- Saving hashes to the hashes file.
- Comparing unchanged files.
- Modifying files and detecting changes.
- Testing missing file errors.

All these tests produced the expected results.

## Reflection

Completing this project helped me improve my Python programming skills and understand how file hashing works. One of the challenges I faced was handling file errors and making sure the program could save and read hash values correctly. I also learned how to use command-line arguments with argparse and how to work with different hashing algorithms using hashlib. Overall, this project helped me apply what I learned in class, especially file input/output, functions, imported modules, and error handling.
