<!-- Replace this with your project logo -->
<p align="center">
  <img src="./assets/logo.png" alt="Project Logo" width="150"/>
</p>

<h1 align="center">🧩 Crossword Generator</h1>

<p align="center">
  A Constraint Satisfaction Problem (CSP) based crossword puzzle generator with a simple Streamlit dashboard.
</p>

---
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Pillow-Image%20Processing-4B8BBE?style=for-the-badge" alt="Pillow"/>
  <img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="MIT License"/>
</p>

## 📖 About

This project generates a crossword puzzle by solving it as a **Constraint Satisfaction Problem (CSP)**. Given a grid structure and a list of words, it:

1. Enforces **node consistency** (removes words that don't match a slot's length).
2. Enforces **arc consistency** using the **AC-3** algorithm (removes words that can't be made consistent with overlapping neighbors).
3. Solves the puzzle using **backtracking search**, ordering variables by the **Minimum Remaining Values (MRV)** and **Degree** heuristics, and ordering domain values by the **Least Constraining Value** heuristic.
4. Renders the solved puzzle as text and as a PNG image.

A **Streamlit dashboard** (`app.py`) is included so you can upload your own structure/words files and generate a crossword directly from your browser, without touching the command line.

---

## 🖼️ Screenshots

<!--
Add screenshots of the dashboard UI here. Example:

![Dashboard Home](assets/screenshots/dashboard-home.png)
![Generated Crossword](assets/screenshots/generated-crossword.png)
-->
<p align="center">
  <img src="assets/data.png" alt="data" width="800"/>
  <br/>
  <img src="assets/solv.png" alt="solve" width="800"/>
</p>


## 📁 Project Structure

```
├── app.py               # Streamlit dashboard 
├── assets
├── crossword.py          # Core classes: Variable and Crossword (grid & word domain setup)
├── generate.py           # CrosswordCreator: CSP solving logic (AC-3, backtracking, image export)
├── data/                 # Sample/uploaded structure and word list .txt files
├── requirements.txt      # Python dependencies
└── README.md
```

### Key files

| File | Description |
|---|---|
| `crossword.py` | Defines the `Variable` class (a word slot: position, direction, length) and the `Crossword` class (parses the structure/words files and computes overlaps between variables). |
| `generate.py` | Defines `CrosswordCreator`, which solves the CSP (node consistency → AC-3 → backtracking search) and can print or save the result as an image. Also runnable directly via the CLI. |
| `app.py` | Streamlit web dashboard: lets you upload a structure `.txt` file and a words `.txt` file, then generates and displays the crossword in the browser. |
| `data/` | Where you can keep sample structure and word list files to test with. |

---

## ⚙️ Requirements

- Python 3.9+
- Dependencies listed in `requirements.txt` (Streamlit, Pillow)

---

## 🚀 Installation

1. **Clone or download the project**

   ```bash
   git clone https://github.com/seko369/crossword.git
   cd crossword
   ```

2. **Create and activate a virtual environment** (the project uses `ai_env` as the folder name)

   ```bash
   python -m venv ai_env

   # On macOS/Linux
   source ai_env/bin/activate

   # On Windows
   ai_env\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

### Option 1 — Run the Streamlit Dashboard (recommended)

```bash
streamlit run app.py
```

This opens a local web page where you can:

1. Upload a **structure file** (`.txt`) describing the grid layout.
2. Upload a **words file** (`.txt`) containing the list of candidate words.
3. Click **Generate Crossword**.
4. View the result as a text grid and as an image, and download the image.

### Option 2 — Run from the Command Line

```bash
python generate.py structure.txt words.txt [output.png]
```

- `structure.txt` — the grid structure file
- `words.txt` — the word list file
- `output.png` — *(optional)* path to save the generated crossword as an image

If a solution exists, it will be printed to the terminal (and saved as an image if `output.png` is provided). If not, `No solution.` is printed.

---

## 📄 File Format Reference

**Structure file** — each line represents one row of the grid. Use `_` for a fillable cell and any other character (e.g. a space) for a blocked cell:

```
_____
_XXX_
_____
```

**Words file** — one candidate word per line:

```
PYTHON
JAVA
CODE
```

---

## 📌 Notes

- The `ai_env/` folder is a local virtual environment and should generally be excluded from version control (add it to `.gitignore`).
- Larger word lists and more complex grid structures increase solving time due to the size of the search space.

---


## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](./LICENSE) file for details.

## 👨‍💻 Author & Contact

Developed by **Danial Ebrahimi**

Email : **danialebi1384@gmail.com**

[![GitHub](https://img.shields.io/badge/GitHub-seko369-181717?style=for-the-badge&logo=github)](https://github.com/seko369)
