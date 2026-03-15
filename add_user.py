import cgi
import pyaudio
import wave
import cv2
import os
import pickle
import time
import pyttsx3
from pygments.formatters import img
from scipy.io.wavfile import read
from IPython.display import Audio, display, clear_output
from sklearn.svm.libsvm import predict

from main_functions import *
from tkinter import *
from tkinter import simpledialog, messagebox


def adding_user():

    friend = pyttsx3.init()
    friend.setProperty('rate', 160)

    print("***********************************************\nWelcome to User Authentication \n ")
    print("User Registration Process\n")
    friend.say(" Initiating User Registration Process")
    time.sleep(1)
    friend.say("Please Enter your name ")
    friend.runAndWait()

    root = Tk()
    root.withdraw()
    name = simpledialog.askstring("Adding User", "Please Enter your name")
    #name = input("Please Enter You Name: ")


    # check for existing database
    if os.path.exists('./face_database/embeddings.pickle'):
        with open('./face_database/embeddings.pickle', 'rb') as database:
            db = pickle.load(database)

            if name in db or name == 'unknown':
                print("User Already Exists! Please Try Another Name...")
                friend.say("User Already Exists! Please Try Another Name..")
                #showinfo, showwarning, showerror, askquestion, askokcancel, askyesno
                friend.runAndWait(), messagebox.showerror(title="Adding User", message="User Already Exists")
                return
    else:
        # if database not exists than creating new database
        db = {}
        friend.say(" Thank you  " + name + " name registered")
        friend.runAndWait()

    friend.say(" Loading Face Detection method Please wait " )
    friend.runAndWait()

    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)

    # detecting only frontal face using haarcascade
    face_cascade = cv2.CascadeClassifier('./haarcascades/haarcascade_frontalface_default.xml')
    # detection of eye using haarcascade
    eye_cascade = cv2.CascadeClassifier('./haarcascades/haarcascade_eye.xml')

    i = 3
    face_found = False
    friend.say(name + " Keep your face infront of the camera")
    friend.runAndWait(), messagebox.showinfo(title="Adding User", message=name + " Keep your face infront of the camera")
    while True:
        _, frame = cap.read()
        frame = cv2.flip(frame, 1, 0)

        time.sleep(1.0)

        cv2.putText(frame, 'Keep Your Face infront of Camera', (100, 200), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (255, 255, 255), 2)

        cv2.putText(frame, 'Starting', (260, 270), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (255, 255, 255), 2)

        cv2.putText(frame, str(i), (290, 330), cv2.FONT_HERSHEY_SIMPLEX,
                    1.3, (255, 255, 255), 3)

        i -= 1


        cv2.imshow('frame', frame)
        cv2.waitKey(1000)

        if i < 0:
            break

    start_time = time.time()
    img_path = './saved_image/1.jpg'

    ## Face recognition 
    while True:
        curr_time = time.time()

        _, frame = cap.read()
        frame = cv2.flip(frame, 1, 0)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face = face_cascade.detectMultiScale(gray, 1.3, 5)   # Function that detects multiscale from cascade and returns the locations of all the faces in terms of position

        if len(face) == 1:
            for (x, y, w, h) in face:
                roi = frame[y - 10:y + h + 10, x - 10:x + w + 10]

                fh, fw = roi.shape[:2]

                # make sure the face roi is of required height and width
                if fh < 20 and fw < 20:
                    continue

                face_found = True

                cv2.rectangle(frame, (x - 10, y - 10), (x + w + 10, y + h + 10), (255, 200, 200), 5)
                roi_gray = gray[y:y+w, x:x+w]
                roi_color = frame[y:y+h, x:x+w]

                eyes = eye_cascade.detectMultiScale(roi_gray, 1.3, 3)

                for (ex, ey, ew, eh) in eyes:
                    cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 4)

        #  color_crop = cv2.flip(color_crop,1)
        # return color_crop

        if curr_time - start_time >= 3:
            break

        cv2.imshow('frame', frame)
        cv2.waitKey(1)

    cap.release()
    cv2.destroyAllWindows()

    if face_found:
        img = cv2.resize(roi, (96, 96))

        db[name] = img_to_encoding(img)

        with open('./face_database/embeddings.pickle', "wb") as database:
            pickle.dump(db, database, protocol=pickle.HIGHEST_PROTOCOL)

    elif len(face) > 1:
        print("More than one face found. Try registering again")
        friend.say("More than one face found. Try registering again ")
        friend.runAndWait(), messagebox.showwarning(title="Adding User", message="More than one face found. Try again...")
        return

    else:
        print("There was no face found in the frame. Try Again ..")
        friend.say("There was no face found in the frame. Try Again ..")
        friend.runAndWait(), messagebox.showwarning(title="Adding User", message="There was no face found in the frame. Try again...")
        return

    os.system('cls' if os.name == 'nt' else 'clear')

    # Voice authentication
    FORMAT = pyaudio.paInt16
    CHANNELS = 2
    RATE = 44100
    CHUNK = 1024
    RECORD_SECONDS = 3

    source = "./voice_database/" + name

    os.mkdir(source)

    for i in range(3):
        audio = pyaudio.PyAudio()

        if i == 0:
            j = 3
            friend.say(" Speak your name or word three times ")
            friend.runAndWait(), messagebox.showinfo(title="Adding User", message="Speak your name or word three times")
            while j >= 0:
                time.sleep(1)
                os.system('cls' if os.name == 'nt' else 'clear')
                print("Speak your name/word in {} seconds".format(j))
                j -= 1

        elif i == 1:
            time.sleep(1)
            friend.say(" Speak your name or word again ")
            friend.runAndWait()
            print("Speak your name one more time")
            time.sleep(0.8)

        else:
            time.sleep(1)
            friend.say(" Speak your name or word last time")
            friend.runAndWait()
            print("Speak your name one last time")
            time.sleep(0.8)

        # start Recording
        stream = audio.open(format=FORMAT, channels=CHANNELS,
                            rate=RATE, input=True,
                            frames_per_buffer=CHUNK)

        friend.say(" Recording now ")
        friend.runAndWait()
        print("recording...")
        frames = []

        for _ in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
            data = stream.read(CHUNK)
            frames.append(data)

        # stop Recording
        stream.stop_stream()
        stream.close()
        audio.terminate()

        # saving wav file of speaker
        waveFile = wave.open(source + '/' + str((i + 1)) + '.wav', 'wb')
        waveFile.setnchannels(CHANNELS)
        waveFile.setsampwidth(audio.get_sample_size(FORMAT))
        waveFile.setframerate(RATE)
        waveFile.writeframes(b''.join(frames))
        waveFile.close()
        print("Thank you, recording completed")
        friend.say("Thank you, recording completed  ")
        friend.runAndWait()

    messagebox.showinfo(title="Adding User", message="Thank you, recording completed")
    dest = "./gmm_models/"
    count = 1

    for path in os.listdir(source):
        path = os.path.join(source, path)

        features = np.array([])

        # reading audio files of speaker
        (sr, audio) = read(path)

        # extract 40 dimensional MFCC & delta MFCC features
        vector = extract_features(audio, sr)

        if features.size == 0:
            features = vector
        else:
            features = np.vstack((features, vector))

        # when features of 3 files of speaker are concatenated, then do model training
        if count == 3:
            gmm = GMM(n_components=16, n_iter=200, covariance_type='diag', n_init=3)
            gmm.fit(features)

            # saving the trained gaussian model
            pickle.dump(gmm, open(dest + name + '.gmm', 'wb'))
            print(name + ' added successfully')
            friend.say("New user" + name + "Added Sucessfully")
            friend.runAndWait(),  messagebox.showinfo(title="Adding User", message="New user " + name + " Added Sucessfully")

            features = np.asarray(())
            count = 0
        count = count + 1

if __name__ == '__main__':
    adding_user()
