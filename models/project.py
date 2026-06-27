class Project:
    def __init__(self, answers):
        self.title = answers["title"]
        self.description = answers["description"]
        self.installation = answers["installation"]
        self.usage = answers["usage"]
        self.license = answers["license"]
        self.author =  answers["author"]
        self.contact = answers["contact"]
    