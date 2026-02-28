from chatterbot import ChatBot

bot = ChatBot("MathBot", read_only=True, logic_adapters=["chatterbot.logic.MathematicalEvaluation"])

print("Hello! I am MathBot. I can help you with math questions. Ask me anything!")

while True:
    User_Input = input("Ask me a math question: ")
    print("MathBot: " + str(bot.get_response(User_Input)))
