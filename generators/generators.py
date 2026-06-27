class ReadmeGenerator:
    def __init__(self, project):
        self.project = project

    def generate(self):
        content = f"""# {self.project.title}

## Description
{self.project.description}

## Installation
{self.project.installation}

## Usage
{self.project.usage}

## License
{self.project.license}

## Author
{self.project.author}

## Contact
{self.project.contact}
"""
        with open("output/README.md", "w") as f:
            f.write(content)