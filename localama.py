

from langchain_community.llms import Ollama
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

# Step 1: Load the model from Ollama
llm = Ollama(model="llama3")  # You can also use "mistral", "phi", etc.

# Step 2: Setup memory to keep conversation context
memory = ConversationBufferMemory()

# Step 3: Create a conversation chain
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True  # Shows the prompt structure
)

# Step 4: Chat loop
print("🤖 Chatbot is running! Type 'exit' to stop.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    response = conversation.predict(input=user_input)
    print("Bot:", response)





