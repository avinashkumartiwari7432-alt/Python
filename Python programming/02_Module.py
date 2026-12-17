import pyttsx3

# Initialize the TTS engine
engine = pyttsx3.init()

# Text to be spoken
engine.say("i am learning python.")

# Process and output the speech
engine.runAndWait()