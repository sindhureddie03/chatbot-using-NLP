import nltk
import random
import string
from nltk.stem import WordNetLemmatizer

# Initialize Lemmatizer
lemmer = WordNetLemmatizer()

# Sample chatbot knowledge base
knowledge_base = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
    "how_are_you": ["how are you", "how are you doing"],
    "name": ["what is your name", "who are you"],
    "bye": ["bye", "goodbye", "see you"],
    "thanks": ["thanks", "thank you"]
}

responses = {
    "greeting": ["Hello!", "Hi there!", "Hey!"],
    "how_are_you": ["I'm doing great!", "All good!", "I am fine."],
    "name": ["I am an NLP chatbot.", "You can call me ChatBot."],
    "bye": ["Goodbye!", "See you later!", "Bye!"],
    "thanks": ["You're welcome!", "No problem!", "Anytime!"]
}

def preprocess(sentence):
    sentence = sentence.lower()
    tokens = nltk.word_tokenize(sentence)
    tokens = [lemmer.lemmatize(word) for word in tokens]
    return tokens

def get_response(user_input):
    tokens = preprocess(user_input)

    for intent in knowledge_base:
        for pattern in knowledge_base[intent]:
            pattern_tokens = preprocess(pattern)

            if set(pattern_tokens).issubset(set(tokens)):
                return random.choice(responses[intent])

    return "Sorry, I don't understand. Can you rephrase?"

def chatbot():
    print("AI Chatbot: Hello! Type 'quit' to exit.")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            print("AI Chatbot: Goodbye!")
            break

        response = get_response(user_input)
        print("AI Chatbot:", response)

if __name__ == "__main__":
    chatbot()