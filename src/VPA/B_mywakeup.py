'''
# Get rid of ALSA lib error messages in Linux
import platform

if  platform.system() == "Linux":
    from ctypes import CFUNCTYPE, c_char_p, c_int, cdll
    
    # Define error handler
    error_handler = CFUNCTYPE(None, c_char_p, c_int, c_char_p, c_int, c_char_p)
    # Don't do anything if there is an error message
    def py_error_handler(filename, line, function, err, fmt):
        pass
    # Pass to C
    c_error_handler = error_handler(py_error_handler)
    asound = cdll.LoadLibrary('libasound.so')
    asound.snd_lib_error_set_handler(c_error_handler)
'''
  
# Now define the wakeup() function for all platforms   
import speech_recognition as sr
import random
#import torch
#import os

import B_mysay



"""HP Computer," Aldo"""
"""
# Global thread configuration (before calling recognize_whisper)
torch.set_num_threads(8)  # Limit to 4 threads for your 4-core CPU
os.environ["OMP_NUM_THREADS"] = "8"  # For parallel operations
os.environ["MKL_NUM_THREADS"] = "8"  # For mathematical operations
"""



speech = sr.Recognizer()


# define a wakeup() function to determine the status of the VPA
def wakeup():
    wakeUp = "StandBy"	
    voiceInput = "" 
    with sr.Microphone() as source:
        speech.adjust_for_ambient_noise(source)
        try:        
            audio = speech.listen(source, timeout = 3)
            '''With internet'''
            voiceInput = speech.recognize_google(audio).lower()

            '''Without internet'''
            """
            voiceInput = speech.recognize_whisper(
                audio,
                model="small.en",  # Huawei Laptop
                language="English").lower()
            """
        except sr.UnknownValueError:
            pass
        except sr.RequestError:
            pass
        except sr.WaitTimeoutError:
            pass
        
    if "hello" in voiceInput and "python" in voiceInput:
        wakeUp = "Activated" 
        print(f'\n"{voiceInput}"\n')
        
    elif "are" in voiceInput and ("there" in voiceInput or "up" in voiceInput):
        wakeUp = "Activated"
        # mention a random activation phrase
        B_mysay.print_say(f'{activation_random_comment()}')
        print(f'\n"{voiceInput}"\n')

    elif "listening" in voiceInput or "done" in voiceInput:
        wakeUp = "ToQuit" 
        print(f'\n"{voiceInput}"\n')
        
    return wakeUp




# Random comments
def activation_random_comment():
    activation_phrases = [
"For you, sir, always.",
"Always at your service, sir.",
"As ever, sir.",
"Always available for your needs, sir.",
"Operational and awaiting your command, sir.",
"As inevitable as your next bad decision, sir."]
        
    return random.choice(activation_phrases)



