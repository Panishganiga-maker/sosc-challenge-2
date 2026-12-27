# Beginner's Guide to RepoCompass

## 1. What is RepoCompass?

RepoCompass is a simple tool that helps beginners understand the structure of unfamiliar project folders and open-source repositories.

It scans a project folder and identifies important files and directories.

## 2. Installation

1. Install Python on your computer.
2. Clone the repository:

   git clone https://github.com/Panishganiga-maker/sosc-challenge-2.git

3. Open the project folder:

   cd sosc-challenge-2

4. Install the required packages:

   python -m pip install -r requirements.txt

## 3. Running the Application

Run this command:

   python -m streamlit run app.py

Open your browser and visit:

http://localhost:8501

## 4. How to Use RepoCompass

1. Enter the full path of the project folder you want to explore.
2. Click the Scan Project button.
3. Wait for the scan to finish.
4. Explore the displayed folder structure.
5. Read the Beginner Guide and Previous Scan Results.

## 5. Understanding the Results

- .py files: Python programs containing instructions.
- README.md: Explains the project and how to use it.
- requirements.txt: Lists Python packages needed by the project.
- package.json: Lists JavaScript project dependencies.
- Folders: Organize project files.
- .git and __pycache__: Excluded from the displayed project structure.

## 6. Troubleshooting

- If the application does not start, check whether Python is installed.
- If Streamlit is missing, run python -m pip install -r requirements.txt.
- If the browser does not open automatically, visit http://localhost:8501.
- Make sure the folder path you enter exists and is accessible.

## 7. Conclusion

RepoCompass makes exploring unfamiliar project structures easier for beginners by identifying important files and explaining their purpose.
