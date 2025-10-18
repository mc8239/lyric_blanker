# Lyrics Blanker

A small CLI tool and Streamlit web app to blank out random words from a text, useful for creating language-learning worksheets.

## Features
-   Blank a percentage of words in the input text.
-   Exclude specific words from being blanked.
-   Preserve line breaks and punctuation.
-   Use it as a command-line tool or a web app.

## Setup in VS Code

1.  **Clone the repository and open in VS Code.**

2.  **Create a Python virtual environment.** Open the Command Palette (`Cmd+Shift+P` on macOS) and run `Python: Create Environment`. Select `Venv`. This will create a `.venv` folder in your project.

3.  **Install dependencies.** Open a new terminal in VS Code (`Terminal > New Terminal`). The virtual environment should be automatically activated. Then run:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Command-Line Interface

You can run the script from the command line to process a text file.

**Basic usage:**
```bash
python lyrics_blanker.py --input-file song.txt --percent 20
```

**Exclude words:**

Create a file (e.g., `exclude.txt`) with one word per line. These words will not be blanked.
```bash
python lyrics_blanker.py --input-file song.txt --percent 20 --exclude-file exclude.txt
```

**Pipe input:**
```bash
cat song.txt | python lyrics_blanker.py -p 15
```

### Web App (Streamlit)

This project includes a web-based UI using Streamlit.

**To run the web app:**

Make sure you have completed the setup steps. Then, in the VS Code terminal, run:
```bash
streamlit run app.py
```
This will open the app in your web browser.

## Running Tests

To run the unit tests, execute the following command in your terminal:
```bash
python -m unittest
```

## License

MIT
