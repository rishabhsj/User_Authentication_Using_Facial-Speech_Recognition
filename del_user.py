import pickle
import wave
import cgi
import os
import cv2
import pyaudio
import pyttsx3
import glob
import time
from scipy.io.wavfile import read
from IPython.display import Audio, display, clear_output
from main_functions import *
from tkinter import *
from tkinter import simpledialog, messagebox

friend = pyttsx3.init()
friend.setProperty('rate', 160)

def del_user():
    root = Tk()
    root.withdraw()

    print("***********************************************\nWelcome to User Authentication \n ")
    print("User Deleting Process\n")
    friend.say(" Initiating User Deleting Process")
    friend.runAndWait()

    # Voice Authentication
    FORMAT = pyaudio.paInt16
    CHANNELS = 2
    RATE = 44100
    CHUNK = 1024
    RECORD_SECONDS = 3
    FILENAME = "./test.wav"

    audio = pyaudio.PyAudio()

    # start Recording
    stream = audio.open(format=FORMAT, channels=CHANNELS,
                        rate=RATE, input=True,
                        frames_per_buffer=CHUNK)

    time.sleep(1.0)
    friend.say(" Please provide the voice input of the user to be deleted")
    friend.runAndWait(), messagebox.showinfo(title="Deleting User", message="Please provide the voice input of the user to be deleted")
    print("Please provide voice input of the user to be deleted")
    time.sleep(2)
    friend.say(" Recording Now ")
    friend.runAndWait()
    print("Recording Now....")
    frames = []

    for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)
    print("Finished Recording")
    friend.say(" Finished recording Thankyou!! ")
    friend.runAndWait()
    print("Thankyou!")

    # stop Recording
    stream.stop_stream()
    stream.close()
    audio.terminate()

    # saving wav file
    waveFile = wave.open(FILENAME, 'wb')
    waveFile.setnchannels(CHANNELS)
    waveFile.setsampwidth(audio.get_sample_size(FORMAT))
    waveFile.setframerate(RATE)
    waveFile.writeframes(b''.join(frames))
    waveFile.close()

    modelpath = "./gmm_models/"

    gmm_files = [os.path.join(modelpath, fname) for fname in
                 os.listdir(modelpath) if fname.endswith('.gmm')]

    models = [pickle.load(open(fname, 'rb')) for fname in gmm_files]

    speakers = [fname.split("/")[-1].split(".gmm")[0] for fname
                in gmm_files]

    if len(models) == 0:
        print("No Users found with matching voice!!")
        friend.say(" No user found with matching voice ")
        friend.runAndWait(), messagebox.showerror(title="Deleting User", message="No user found with matching voice")
        return

    # read test file
    sr, audio = read(FILENAME)

    # extract mfcc features
    vector = extract_features(audio, sr)
    log_likelihood = np.zeros(len(models))

    # checking with each model one by one
    for i in range(len(models)):
        gmm = models[i]
        scores = np.array(gmm.score(vector))
        log_likelihood[i] = scores.sum()

    pred = np.argmax(log_likelihood)
    identity = speakers[pred]

    # if voice not recognized than terminate the process
    if identity == 'unknown':
        print("User's voice Not Recognized! Please Try Again...")
        friend.say("User's voice not recognized, please try again ")
        friend.runAndWait(), messagebox.showwarning(title="Deleting User", message="User's voice not recognized, please try again")
        return

    # print("Voice match found", identity)   if you want to display user's name
    # friend.say(" Voice matched found, recognized " + identity)     if you want to say user's name
    print("Voice match found")
    friend.say(" Voice matched found, recognized ")
    friend.runAndWait()

    friend.say("Please Enter the user name to be deleted ")
    friend.runAndWait()

    name = simpledialog.askstring("Deleting User", "Please Enter user name to be deleted")
    #name = input("Please Enter the user name to be deleted: ")
    with open("./face_database/embeddings.pickle", "rb") as database:
        db = pickle.load(database)

    user = db.pop(name, None)

    if name == identity:
        if user is not None:
            print('User ' + name + ' deleted successfully')
            friend.say('User ' + name + ' deleted successfully')
            friend.runAndWait(), messagebox.showinfo(title="Deleting User", message='User ' + name + ' deleted successfully')

            # save the database
            with open('face_database/embeddings.pickle', 'wb') as database:
                pickle.dump(db, database, protocol=pickle.HIGHEST_PROTOCOL)

            [os.remove(path) for path in glob.glob('./voice_database/' + name + '/*')]
            os.removedirs('./voice_database/' + name)
            os.remove('./gmm_models/' + name + '.gmm')

        else:
            print('No such user !!')
            friend.say('No such user found')
            friend.runAndWait(), messagebox.showerror(title="Deleting User", message="No such user !!")
    else:
        print("User name and voice did not match, user can't be deleted")
        friend.say('User name and voice did not match, user can not be deleted')
        friend.runAndWait(), messagebox.showwarning(title="Deleting User", message="User name and voice did not match, user can't be deleted")

if __name__ == '__main__':
    del_user()