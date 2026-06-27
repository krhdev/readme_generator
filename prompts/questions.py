# Get user input with Inquirer
questions = [
    {"type": "input", "name": "title", "message": "What is your title of your project?"},
    {"type": "input", "name": "description", "message": "Project Description?"},
    {"type": "input", "name": "installation", "message": "What are the installation instructions"},
      {"type": "input", "name": "usage", "message": "What is the purpose of this project?"},
    {"type": "list", "name": "license", "message": "Choose a license", "choices": ["Apache License 2.0", "BSD 3-Clause \"New\" or \"Revised\" license", "BSD 2-Clause \"Simplified\"", "FreeBSD", "GNU General Public License (GPL)", "GNU Library or \"Lesser\" General Public License (LGPL)", "MIT license", "Mozilla Public License 2.0", "Common Development and Distribution License", "Eclipse Public License"]},
    {"type": "input", "name": "author", "message": "Who is the author?"},
    {"type": "input", "name": "contact", "message": "Contact Details?"},
]

