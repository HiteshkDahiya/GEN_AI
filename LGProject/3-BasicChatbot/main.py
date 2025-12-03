from graph import my_chatbot

from langchain_core.messages import HumanMessage

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot: Bye 👋")
        break

    result = my_chatbot.invoke({
        "messages": [HumanMessage(content=user_input)]
    })

    # The last message in the list will be the AI's reply
    ai_msg = result["messages"][-1]
    print("Bot:", ai_msg.content)
