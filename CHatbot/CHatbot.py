from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer


bot = ChatBot("DearBot", read_only=False, database_uri='sqlite:///DearBot.db',
              logic_adapters=[
                  {
                      "import_path":"chatterbot.logic.BestMatch",
                      "default_response":"Sorry, I don't understand that. Can you please rephrase?",
                      "maximum_similarity_threshold":0.90
                  }
                  ])

list_to_train = [
                "Hi",
                "Hi there",
                "waht's your name",
                "I am a DearBot",
                "How are you",
                "I am doing good",
                "That's good to hear",
                "Thank you",
                "You're welcome",
                "What can you do",
                "I can chat with you and answer your questions",
                "What is your favorite color",
                "I don't have a favorite color, but I like all colors",
                "What is your favorite food",
                "I don't eat food, but I like to learn about different cuisines",
                "What is your favorite movie",
                "I don't watch movies, but personally Mai hu na is my favorite movie"

    
]

##train our chat bot with some data

List_trainer = ListTrainer(bot)

List_trainer.train(list_to_train)

while True:
    user_response = input("User: ")
    print("Dearbot: " + str(bot.get_response(user_response)))

# how we can ask the user to ask some thing

