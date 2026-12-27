# RepoCompass

RepoCompass is a beginner-friendly tool that helps people understand unfamiliar project and open-source repository structures.

## Problem
Beginners often struggle to understand which files and folders are important when exploring an unfamiliar project.

## Solution
RepoCompass scans a selected local project folder, displays its structure, and explains important files in simple language.

## Features
- Enter a local project folder path.
- View the folder structure.
- Exclude .git and __pycache__ directories.
- Detect Python files, README files, requirements.txt and package.json.
- Display beginner-friendly explanations.
- View previous scan results.

## Technologies Used
- Python
- Streamlit
- Python standard libraries: os and pathlib

## Installation

1. Install Python.
2. Clone the repository:

   git clone https://github.com/Panishganiga-maker/sosc-challenge-2.git

3. Enter the project folder:

   cd sosc-challenge-2

4. Install dependencies:

   python -m pip install -r requirements.txt

## Run the Application

python -m streamlit run app.py

Open http://localhost:8501 in your browser.

## How to Use
1. Start the application.
2. Enter the full path of the project you want to explore.
3. Click Scan Project.
4. View the folder structure and file explanations.

## Documentation
See docs/beginner_guide.md for the beginner guide.

## License
MIT
