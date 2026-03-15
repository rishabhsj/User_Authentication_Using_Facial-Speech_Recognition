import pickle
import time
import wave
import cgi
import cv2
import os
import pyaudio
import pyttsx3
import datetime
from scipy.io.wavfile import read
from IPython.display import Audio, display, clear_output
from sklearn.svm.libsvm import predict

from main_functions import *
from tkinter import *
from tkinter import simpledialog, messagebox


friend = pyttsx3.init()
friend.setProperty('rate', 160)

def recognize():
    while True:

        print("***********************************************\nWelcome to User Authentication \n ")
        print("User Recognition Process\n")
        friend.say("Initiating User Recognition Process")
        friend.runAndWait()

        root = Tk()
        root.withdraw()

        # Voice Authentication
        FORMAT = pyaudio.paInt16
        CHANNELS = 2
        RATE = 44100
        CHUNK = 1024
        RECORD_SECONDS = 4
        FILENAME = "./test.wav"

        audio = pyaudio.PyAudio()

        # start Recording
        stream = audio.open(format=FORMAT, channels=CHANNELS,
                            rate=RATE, input=True,
                            frames_per_buffer=CHUNK)

        time.sleep(1.0)
        print("Audio Recognition")
        # messagebox.showinfo(title="Recognize", message="Audio Recognition")
        friend.say(" Audio recognition ")
        friend.say(" Please provide the voice input")
        friend.runAndWait()
        print("Please provide voice input")
        time.sleep(1.0)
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
            print("No Users found with matching voice !!")
            friend.say(" No user found with matching voice ")
            friend.runAndWait(), messagebox.showerror(title="Recognize", message="No Users found with matching voice !!")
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
            print("User Not Recognized! Please Try Again...")
            friend.say("User not recognized, please try again ")
            friend.runAndWait(), messagebox.showwarning(title="Recognize", message="User Not Recognized! Please Try Again...")
            return

        # print("Voice match found", identity)   if you want to display user's name
        # friend.say(" Voice matched found, recognized " + identity)     if you want to say user's name
        print("Voice match found")
        friend.say(" Voice matched found, recognized ")
        friend.runAndWait(), messagebox.showinfo(title="Recognize", message="Voice match found")

        # face recognition
        print("Face & Eyes Recognition")
        # messagebox.showinfo(title="Recognize", message="Face & Eyes Recognition")
        friend.say(" Face and Eyes Recognizition ")
        time.sleep(1)
        friend.say(" Please align your face infront of the camera")
        friend.runAndWait()
        print("Please align your face infront of the camera")
        time.sleep(2.0)
        cap = cv2.VideoCapture(0)
        cap.set(3, 640)
        cap.set(4, 480)

        f_cascade = cv2.CascadeClassifier('./haarcascades/haarcascade_frontalface_default.xml')
        e_cascade = cv2.CascadeClassifier('./haarcascades/haarcascade_eye.xml')


        # loading the database
        database = pickle.load(open('face_database/embeddings.pickle', "rb"))

        time.sleep(1.0)

        start_time = time.time()

        while True:
            curr_time = time.time()

            _, frame = cap.read()
            frame = cv2.flip(frame, 1, 0)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            face = f_cascade.detectMultiScale(gray, 1.3, 5)

            name = 'unknown'

            if len(face) == 1:

                for (x, y, w, h) in face:
                    roi = frame[y - 10:y + h + 10, x - 10:x + w + 10]

                    fh, fw = roi.shape[:2]
                    min_dist = 100

                    # make sure the face is of required height and width
                    if fh < 20 and fh < 20:
                        continue

                    cv2.rectangle(frame, (x - 10, y - 10), (x + w + 10, y + h + 10), (255, 200, 200), 5)
                    # cv2.putText(frame, name, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (250,250,250), 1)   #display name on face frame
                    roi_gray = gray[y:y + w, x:x + w]
                    roi_color = frame[y:y + h, x:x + w]
                    eyes = e_cascade.detectMultiScale(roi_gray, 1.3, 3)


                    for (ex, ey, ew, eh) in eyes:
                        cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 4)

                    # resizing image as required by the model
                    img = cv2.resize(roi, (96, 96))

                    # 128 d encodings from pre-trained model
                    encoding = img_to_encoding(img)

                    # loop over all the recorded encodings in database
                    for knownName in database:
                        # find the similarity between the input encodings and recorded encodings in database using L2 norm
                        dist = np.linalg.norm(np.subtract(database[knownName], encoding))
                        # check if minimum distance or not
                        if dist < min_dist:
                            min_dist = dist
                            name = knownName

                # if min dist is less then threshold value and face and voice matched than unlock the door
                now = datetime.datetime.now()
                if min_dist <= 0.4 and name == identity:
                    print("User Recognized :) Welcome Back " + str(name))
                    cap.release()
                    cv2.destroyAllWindows()
                    friend.say(" User Recognized..... Welcome back " + name)
                    friend.runAndWait(), messagebox.showinfo(title="Recognize", message="User Recognized :) Welcome Back " + str(name))
                    print(now.strftime("Date:  %d - %m - %y  Time:  %H:%M:%S"))
                    friend.say(" The current date and time is :" + now.strftime("%d - %m - %y   and   %H:%M:%S"))
                    friend.runAndWait()
                    break



            # open the cam for 3 seconds
            if curr_time - start_time >= 3:
                break

            cv2.imshow('frame', frame)
            cv2.waitKey(1)
        cap.release()
        cv2.destroyAllWindows()

        if len(face) == 0:
            print('No face found in the frame. Try again...')
            friend.say(" No face found in the frame. Try again...")
            friend.runAndWait(), messagebox.showwarning(title="Recognize", message="No face found in the frame. Try again...")

        elif len(face) > 1:
            print("More than one face found. Try again...")
            friend.say(" More than one face found in the frame. Try again...")
            friend.runAndWait(), messagebox.showwarning(title="Recognize", message="More than one face found. Try again...")

        elif min_dist > 0.4 or name != identity:
            print("Opps..Not Recognized! Try again...")
            friend.say(" Oopss.. User not recognized ! Try again..")
            friend.runAndWait(), messagebox.showerror(title="Recognize", message="Opps..Not Recognized! Try again...")

        # Do you want to continue code
        if (len(face) == 0 or len(face) > 1 or min_dist > 0.4 or name != identity):
            friend.say("Do you want to try again? Yes or No")
            friend.runAndWait()
            yn = simpledialog.askstring("Yes / No", "Do you want to try again")
            if yn != 'y':  # if input("Do you want to try again? y/n: ") != 'y':
                break
            else:
                continue
        break

if __name__ == '__main__':
    recognize()
