# wikiS

A wiki search engine that runs directly in your terminal and allows you to search Wikipedia articles without opening a web browser.

## Requirements

Before installing wikiS, make sure Python is installed.

Download Python:
https://www.python.org/downloads/

IMPORTANT:
During installation, check the box that says:

✓ Add Python to PATH

You can verify Python is installed by running:

python --version

or

py --version

## Installation

1. Find where your wikiS folder is located.

2. Open Command Prompt or Terminal.

3. Navigate to the wikiS directory:

cd "your wikiS folder location"

4. Install wikiS:

py -m pip install -e .

## Running wikiS

Run a search with:

wikiS "example search"

Example:

wikiS "history of computers"

## Troubleshooting

### 'wikiS' is not recognized as an internal or external command

Make sure:

1. Python was installed with "Add Python to PATH" enabled.

2. You ran:

py -m pip install -e .

from inside the wikiS folder.

3. Your Python Scripts folder is in your PATH.

Common locations:

C:\Users\YOUR_USERNAME\AppData\Roaming\Python\PythonXXX\Scripts

or

C:\Users\YOUR_USERNAME\AppData\Local\Programs\Python\PythonXXX\Scripts

4. After updating PATH, restart your terminal.

### Python is not recognized

Python was either not installed or was not added to PATH during installation.

Reinstall Python and make sure:

✓ Add Python to PATH

is checked before installing.
