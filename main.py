from prompts.questions import questions
from models.project import Project
from generators.generators import ReadmeGenerator
from InquirerPy import prompt
from rich.console import Console
console = Console()

console.print("[bold purple]README Generator[/bold purple]")

answers = prompt(questions)
project = Project(answers)     
generator = ReadmeGenerator(project)  

generator.generate()

console.print("[bold purple]Generation Complete[/bold purple]")