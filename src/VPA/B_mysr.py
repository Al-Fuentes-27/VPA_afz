'''
# Get rid of ALSA lib error messages in Linux
# Only for Linux this code part
import platform

if platform.system() == "Linux":
    from ctypes import CFUNCTYPE, c_char_p, c_int, cdll
 
    # Define error handler
    error_handler = CFUNCTYPE\
    (None, c_char_p, c_int, c_char_p, c_int, c_char_p)
    # Don't do anything if there is an error message
    def py_error_handler(filename, line, function, err, fmt):
        pass
    # Pass to C
    c_error_handler = error_handler(py_error_handler)
    asound = cdll.LoadLibrary('libasound.so')
    asound.snd_lib_error_set_handler(c_error_handler)
'''

# Now define the voice_to_text() function for all platforms
'''For all platforms'''
import speech_recognition as sr
#import torch
#import os


"""HP Computer, Aldo"""
"""
# Global thread configuration (before calling recognize_whisper)
torch.set_num_threads(8)  # Limit to 4 threads for your 4-core CPU
os.environ["OMP_NUM_THREADS"] = "8"  # For parallel operations
os.environ["MKL_NUM_THREADS"] = "8"  # For mathematical operations
"""



speech = sr.Recognizer()


def voice_to_text():
    voiceInput = "" 
    with sr.Microphone() as source:
        speech.adjust_for_ambient_noise(source)
        try:
            audio = speech.listen(source, timeout = 4)

            '''With internet'''
            voiceInput = speech.recognize_google(audio)

            '''Without internet'''
            """
            voiceInput = speech.recognize_whisper(
                audio,
                #model="small.en",
                model="medium.en",
                language="English",
                verbose=True).lower()
            """
        except sr.UnknownValueError:
            pass
        except sr.RequestError:
            pass 
        except sr.WaitTimeoutError:
            pass
        
        return voiceInput



