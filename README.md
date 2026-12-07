# wikiS Requirements

Python must be installed and added to PATH.

Install Python:
https://www.python.org/downloads/

During installation, make sure "Add Python to PATH" is checked.

Check if Python is installed (in your terminal):

python --version

or

py --version

Installation

Find where your wikiS folder is located and copy the folder path.

In your terminal run:

cd "your wikiS folder location"

Install wikiS:

py -m pip install -e .

Run a search:

wikiS "example search"

Example:

wikiS "history of computers"

wikiS is a wiki search engine that runs directly in your terminal and allows you to search Wikipedia articles without opening a web browser.

If the command is not recognized, make sure you ran:

py -m pip install -e .

from inside the wikiS folder.
