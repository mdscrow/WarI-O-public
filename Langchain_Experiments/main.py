# https://python.langchain.com/docs/get_started/quickstart
from langchain_community.llms.ollama import *
from langchain_core.prompts import ChatPromptTemplate
llm = Ollama(model='llama2')


class Converser():
    def __init__(self):
        self.context = ["Bruce: Hey Mark!",
                        "Mark: Hey Bruce!", "Bruce: What's Up!?"]

    def pruneContext(self):
        while len(self.context) > 5:
            self.context.pop(0)

    def getContext(self):
        return self.context

    def addContext(self, speaker, message):
        self.context.append(f'{speaker}: {message}')


class Person():
    def __init__(self, name, personality):
        self.name = name
        self.personality = personality

    def getContext(self):
        cList = c.getContext()
        self.context = ','.join(cList)

    def personalityToTemplate(self):
        self.prompt = ChatPromptTemplate.from_messages(
            [("system", "{self.personality}"), ("system", "{self.context}"), ("human", "{self.input}")])
        print(self.self.prompt)

# prompt = ChatPromptTemplate.from_messages([("system", "You are a cool cowboy from the wild west"),("user","{input}")])
# chain = prompt | llm
# print(chain.invoke({"input": "Howdy!"}))


c = Converser()
Mark = Person('Mark', "Kind and loving soul")
Mark.getContext()
Mark.personalityToTemplate()
