import speech_recognition as sr
from pyexpat.errors import messages


def listen_user():
    r = sr.Recognizer()
    with sr.Microphone() as mic:
        print("Synvorn listening...")

        r.pause_threshold = 1
        audio = r.listen(mic)

        try:

            print("Understanding...")
            message  = r.recognize_google(audio,language="en-US")
            if "close the program" in message:
                return False
            else:
                return message
        except:
            print("Unable to detect...")
            return ""


def write_file(text):
    if text =="":
        return

    with open("content.txt", "a") as file:
        file.write(text + "\n")

    return

if __name__ == "__main__":

    while (True):
        message = listen_user()
        if message == False:
            break
        print(message)
        write_file(message)