import nltk
import speech_recognition as sr
from nltk.chat.util import Chat, reflections
import pyttsx3

# Define responses for the chatbot
pairs = [
    ['Hello', ['Hello! How can I assist you today?']],
    ['Hi there', ['Hi there! How can I help?']],
    ['I need help', ['Sure, how can I assist you?']],
    ['I have a problem', ['I\'m sorry to hear that. Please tell me more about the issue.']],
    ['I\'m having trouble with...', ['I understand. Please provide more details about the issue you\'re facing with...']],
    ['My order is not delivered yet', ['I apologize for the delay. Could you please provide your order number?']],
    ['I received a damaged product', ['I\'m very sorry to hear that. Please provide your order number and a description of the damage.']],
    ['I want to cancel my order', ['Certainly. Please provide your order number and the reason for cancellation.']],
    ['How do I return a product?', ['You can find our return policy on our website. You can also contact our customer support team for assistance.']],
    ['What are your return policies?', ['You can find our return policy on our website. You can also contact our customer support team for assistance.']],
    ['What are your shipping charges?', ['Shipping charges vary depending on the destination and the weight of the package. You can find the estimated shipping cost during the checkout process.']],
    ['How can I track my order?', ['You can track your order using the tracking number provided in your order confirmation email.']],
    ['I forgot my password', ['No problem. You can reset your password by clicking on the "Forgot Password" link on the login page.']],
    ['Thank you', ['You\'re welcome! Have a great day.']],
    ['Goodbye', ['Goodbye! Have a nice day.']],
    ['I have a question', ['Please feel free to ask. I\'ll do my best to answer it.']],
    ['Can you help me with...', ['Certainly, let\'s see if I can assist you with...']],
    ['I need assistance with...', ['I\'m here to help! Please tell me more about the issue you\'re facing.']],
    ['I have a complaint', ['I\'m sorry to hear that. Please tell me more about your complaint.']]
]
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio)
            print("You:", text)
            return text.lower()
        except sr.UnknownValueError:
            speak("Sorry, I couldn't understand that.")
            return ""
        except sr.RequestError:
            speak("Sorry, I'm having trouble processing your request.")
            return ""

# Create a chatbot using the defined pairs
chatbot = Chat(pairs, reflections)
def chat():
    speak("Hello! Welcome to Customer Service Bot.  Please ask me your queries. I'll help you")
    while True:
        user_input = get_audio()
        if user_input.lower() == 'quit':
            speak("Goodbye! Have a nice day")
            break
        else:
            response = chatbot.respond(user_input)
            speak(response)
            print(response)

# Start the chat loop
if __name__ == "__main__":
    chat()
