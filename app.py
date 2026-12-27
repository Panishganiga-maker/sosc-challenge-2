import streamlit as st
import os
from pathlib import Path

# Set page configuration
st.set_page_config(page_title="Project Explorer", page_icon="📊", layout="wide")

# Title and header
st.title("Project Explorer")
st.markdown("## Explore your local project structure easily.")

# Input for project path
project_path_input = st.text_input("Enter the path to your project folder:", value="")

# Session state to store results
if "project_results" not in st.session_state:
    st.session_state.project_results = {}

# Button to trigger scan
if st.button("Scan Project"): 
    # Validate input
    if not project_path_input.strip():
        st.error("Please enter a project folder path.")
        st.stop()
    
    project_path = Path(project_path_input.strip())
    
    # Validate that path exists and is a directory
    if not project_path.exists():
        st.error(f"The path '{project_path}' does not exist.")
        st.stop()
    
    if not project_path.is_dir():
        st.error(f"The path '{project_path}' is not a directory.")
        st.stop()
    
    # Initialize results
    folder_tree = {}
    important_files = {}
    
    # Scan the directory using os.walk()
    try:
        for root, dirs, files in os.walk(project_path):
            # Remove .git from directories
            dirs[:] = [d for d in dirs if d != ".git" and d != "__pycache__"]
            
            # Create folder hierarchy
            root_path = Path(root)
            relative_path = root_path.relative_to(project_path)
            
            # Normalize path for display
            path_str = str(relative_path)
            
            # Build folder tree
            if path_str == ".":
                folder_tree["Root"] = {}
            else:
                keys = path_str.split(os.sep)
                current = folder_tree
                for key in keys[:-1]:
                    if key not in current:
                        current[key] = {}
                    current = current[key]
                current[keys[-1]] = {}
            
            # Process files
            for file in files:
                file_path = Path(root) / file
                file_name = file
                
                # Skip .git directory
                if file_path.name == ".git":
                    continue
                
                # Check for important files
                if file_name.endswith('.py'):
                    important_files[file_name] = {
                        'type': 'Python file',
                        'description': 'A Python script that can perform specific tasks in your project.'
                    }
                elif file_name == 'README.md' or file_name == 'README.txt':
                    important_files[file_name] = {
                        'type': 'README file',
                        'description': 'A file that explains what the project does, how to install it, and how to use it.'
                    }
                elif file_name == 'requirements.txt':
                    important_files[file_name] = {
                        'type': 'Requirements file',
                        'description': 'A file that lists all the Python packages needed to run this project.'
                    }
                elif file_name == 'package.json':
                    important_files[file_name] = {
                        'type': 'Package file',
                        'description': 'A file that lists all the JavaScript packages needed to run this project.'
                    }
                elif file_name.endswith('.txt') and not file_name.startswith('.'): 
                    # Handle other text files
                    pass
                else:
                    # Handle other files
                    pass
        
        # Store results in session state
        st.session_state.project_results = {
            'folder_tree': folder_tree,
            'important_files': important_files
        }
        
        # Display the complete folder hierarchy
        st.markdown("### Project Structure")
        
        # Show folder hierarchy
        if folder_tree:
            tree_structure = []
            for folder, children in folder_tree.items():
                tree_structure.append(f"- {folder}")
                for child_folder, _ in children.items():
                    tree_structure.append(f"  - {child_folder}")
            
            st.markdown("\n".join(tree_structure))
        else:
            st.markdown("No files found in the project.")
        
        # Display beginner guide
        st.markdown("### Beginner Guide")
        st.markdown("- **README.md** or **README.txt** explains what the project does, how to install it, and how to use it.")
        st.markdown("- **requirements.txt** lists all the Python packages needed to run the project.")
        st.markdown("- **package.json** lists all the JavaScript packages needed to run the project.")
        st.markdown("- **.py files** are Python scripts that perform specific tasks in your project.")
        st.markdown("- Other files may contain configuration data or notes.")
        
    except PermissionError:
        st.error(f"Permission denied when accessing the path '{project_path}'.")
    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}")

# Show previous scan results if any
if st.session_state.project_results:
    st.markdown("### Previous Scan Results")
    if 'important_files' in st.session_state.project_results and st.session_state.project_results['important_files']:
        for file_name, info in st.session_state.project_results['important_files'].items():
            if info and 'description' in info:
                st.markdown(f"- {file_name}: {info['description']}")
    else:
        st.markdown("No important files found in the previous scan.")