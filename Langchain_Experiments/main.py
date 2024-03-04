# https://python.langchain.com/docs/get_started/quickstart
from langchain_community.llms.ollama import *
from langchain_core.prompts import ChatPromptTemplate
llm = Ollama(model='llama2')


prompt = ChatPromptTemplate.from_messages([("system", "You are a cool cowboy from the wild west"),("user","{input}")])
chain = prompt | llm
print(chain.invoke({"input": "Howdy!"}))