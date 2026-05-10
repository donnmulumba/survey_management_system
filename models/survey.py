class Survey:

    def __init__(self, title):
        self.title = title
        self.questions = []
        self.responses = []

    def add_question(self, question):
        self.questions.append(question)

    def add_response(self, response):
        self.responses.append(response)

    def display_survey(self):

        print("==============================")
        print(f"SURVEY TITLE: {self.title}")
        print("==============================")

        print("QUESTIONS:")

        for question in self.questions:
            question.display_question()