from langchain_community.llms.ollama import *
llm = Ollama(model='llama2')
q1 = "Answer the question using the context below.\n\nContext: Ice cream is a cold dessert typically made with egg yolks, milk, vanilla extract and cream. It needs to be heated, stirred, then cooled and churned. It may be difficult for a beginner but making ice cream is always worth it due to its cool refreshing flavor! \n\n Question: What tools could be used to make ice cream easier to make.\n\nAnswer:"
q2 = "Respond to the input of two numbers with ([sum of the numbers], [product of the numbers])\n\nInput: 5 6\n\nResponse:"


print(llm.invoke(q1))
print(llm.invoke(q2))
