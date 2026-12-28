**1. Project Idea**

* As i am studying in my 2nd year AIML engineering, whenever the topic comes about GitHub and accessing repositories and understanding that files, i usually face difficulties, so i got an idea of something which helps me to understand these things , so i tried to build a platform called RepoCompass.
* RepoCompass is a beginner-friendly tool that helps people understand unfamiliar project and open-source repository structures.
* Beginners often struggle to understand which files and folders are important when exploring an unfamiliar project.



**2. AI Tools Use**

To build this platform according to SOSC challenge i used 3 AI tools:

* OpenCode :used OpenCode as an AI coding assistant to help me create the RepoCompass application and write Python code.
* Qwen3:I used the Qwen3 4B Instruct 2507 open-source AI model through Ollama. It helped OpenCode understand my instructions and generate code for the project.

Hugging Face Model Link: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

* OpenRouter:I used OpenRouter to add the AI explanation feature, by generating one API key which i connected. It helps RepoCompass generate simple explanations of project files and folders for beginners.



**3. Most Helpful Prompt and Why**

PROMPT:

We are building a Python project called RepoCompass.

Problem: Beginners who want to contribute to open-source projects struggle to understand unfamiliar GitHub repositories and identify which files to explore first.

Goal: Build a simple beginner-friendly tool that scans a local project folder and explains its structure.

Requirements:

Use Python and Streamlit.

Allow users to select or enter a local project folder path.

Scan folders and files.

Display the project folder structure.

Identify important files such as README.md, requirements.txt, package.json, and main Python files.

Explain the purpose of detected important files in simple English.

Provide a beginner guide showing which files to explore first.

Keep the interface simple and beginner-friendly.

Do not add unnecessary features.

Include error handling for invalid folder paths.

Before coding: Explain the planned files and project structure. Wait for my approval before creating files.

Why it helped: Since I personally faced difficulties while understanding GitHub repositories and their files, I wanted to build something that could help beginners like me. This prompt helped OpenCode understand my idea and create RepoCompass using Python and Streamlit. It also helped me turn my idea into a working application with the features I wanted.



**4. When was AI wrong?**

**While developing RepoCompass, the AI initially included unwanted folders such as .git and \_\_pycache\_\_ in the project structure. I noticed this mistake when I tested the application and checked the displayed folder structure. These folders were not useful for beginners, so I asked the AI to modify the code to skip them during folder scanning. After making this change, the application displayed a cleaner and more useful project structure.**



**5. Important decisions I made Myself**

**The most important decision I made myself was selecting the problem for RepoCompass. As an AIML engineering student, I personally faced difficulties while exploring GitHub repositories and understanding the purpose of different files and folders. So, instead of choosing a random problem, I decided to build a beginner-friendly tool that could help students like me understand unfamiliar projects easily. I chose this idea because it solves a real problem that I had experienced myself.**







