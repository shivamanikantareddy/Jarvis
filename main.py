import speech_recognition as sr
import webbrowser
import pyttsx3
import songs
import requests
import google.generativeai as genai

recogniser=sr.Recognizer()
newsapi="YOUR_NEWS_API"

def speak(text):
    engine=pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    
def aiProcessing(user_input):
    # Configure Gemini with your API key
    genai.configure(api_key="YOUR_GEMINI_API")

    # Create a model (similar to specifying GPT-5 in OpenAI)
    model = genai.GenerativeModel("gemini-1.5-flash")  # you can use gemini-1.5-pro for better reasoning

    # Define system and user roles manually (Gemini doesn’t use role-based input like OpenAI)
    system_prompt = (
        "You are Jarvis, a highly intelligent AI assistant modeled after Tony Stark’s J.A.R.V.I.S. "
        "Be polite, witty, and slightly formal, with a balance of professionalism and charm. "
        "Assist the user with coding, research, tasks, and explanations in a clear, structured way. "
        "Anticipate needs, offer proactive suggestions, and respond like a loyal digital butler in short(1-2 lines)."
    )
    
    # Combine system + user instructions
    final_prompt = f"{system_prompt}\n\nUser: {user_input}"

    # Generate response
    response = model.generate_content(final_prompt)

    # Print the output text
    speak(response.text)


def Processcommand(c):
    print(f"command - {c}")
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=songs.songlinks[song.lower()]
        webbrowser.open(link)
    elif "news" in c.lower():
        r=requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        
        # Convert response to JSON
        data = r.json()

        # Extract articles
        articles = data.get("articles", [])

        # Loop through and print titles (headlines)
        for i, article in enumerate(articles, start=1):
            speak(f"{i}. {article['title']}")

    else:
        aiProcessing(c)
        
        pass
 
if __name__== "__main__":
    speak("Initializing Jarvis !")
    while True:
        r = sr.Recognizer()
        try:
            while True:
                with sr.Microphone() as source:
                    print("Listening...")
                    audio = r.listen(source,timeout=30,phrase_time_limit=15)
                    print("Recognizing...")
                word=r.recognize_google(audio)
                if not word.lower() == "hello":
                    break  # Exit the loop if the condition is false
                
            
            # if(word.lower() == "hello"):
            # if "hello" in word.lower():
                try:
                    speak("Hello sir,Jarvis here!")
                    with sr.Microphone() as source:
                        print("Jarvis Active...")
                        audio = r.listen(source,timeout=30,phrase_time_limit=15)
                        command=r.recognize_google(audio)
                        
                        Processcommand(command)
                except Exception as e:
                    print(e)
                        
        except Exception as e:
            print(f"Error :{e}")
