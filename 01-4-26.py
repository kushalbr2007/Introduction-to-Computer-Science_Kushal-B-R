import soundfile as sf
import librosa
import numpy as np
import random


"""def func(x):
    a = x + 1
    return a*a*a

n = 10
A = [i*11 for i in range(n)]
print(A)
B = A[::2]
C = A[1::2]
print(f"B: {B} \nC: {C}")
#print(A[::1])"""

sample_rate= 22050
blah, sr = librosa.load("blah.mp3", sr=sample_rate)
outsong =np.empty(int((blah.size)))
echo = 1.6 #in Seconds
echo_length = int(echo*sample_rate)
print(echo_length)
outsong[:echo_length] = blah[:echo_length] # copy the first ecolength time peroid of song
outsong[echo_length:] = blah[echo_length:] # copy the rest of the song to the output song
"""for i in range(blah.size - 1, echo_length - 1, -1):
    outsong[i] = blah[i] + blah[i-echo_length]"""
for i in range(echo_length, blah.size):
    outsong[i] = blah[i] + blah[i-echo_length]

#outsong[:blah.size] = blah[:blah.size-echolength]]



"""outsong[::1] =(blah[::2]+blah[1::2])/2
print(outsong.size)
print(blah.size)"""

sf.write("blah.wav", outsong, sr, subtype="PCM_16")