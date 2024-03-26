from langchain_community.llms.ollama import *
llm = Ollama(model='llama2')
q1 = "Answer the question using the context below.\n\nContext: Ice cream is a cold dessert typically made with egg yolks, milk, vanilla extract and cream. It needs to be heated, stirred, then cooled and churned. It may be difficult for a beginner but making ice cream is always worth it due to its cool refreshing flavor! \n\n Question: What tools could be used to make ice cream easier to make.\n\nAnswer:"
q2 = "Respond to the input of two numbers with ([sum of the numbers], [product of the numbers])\n\nInput: 5 6\n\nResponse:"
q3 = "You will be given the distance and bearing of an enemy to dodge, you will respond with any number of the allowed instructions. Use the instructions to avoid the enemy and go towards the right. Under no circumstances will you respond with anything else.\n\n(Example Response: \"LJ\")\n\n\nDistance: 1 tile\nBearing: 090\nAllowed instructions:\n- \"L\", move left\n- \"R\" move right\n- \"J\" to jump\nResponse:"

print(llm.invoke(q1))
print(llm.invoke(q2))
print(llm.invoke(q3))