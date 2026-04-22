#going nowhere fast
#proof of quicksort and its varients 
# Simple varient of quicksort: how would you sort a large list of repeated numbers?
# If I give you a list of 1000 1's  and 1000 2's, how would you sort it?
# If I have list that has its elements with +n to -n of its sorted position, how would you sort it? (in the most efficient way possible)
#eg: 1,0,4,2,7,3,5,6 ==> Sliding window technque
# Insertion Sort
# Should be able to prove why your answer works and why it is the most efficient way to do it.
#echo = 0.1 or 0.2 good for vocals, 0.5 good for drums,0.8 good for percusions, 1.0 good for guitar, 2.0 good for piano

#=========================================
#Code 1: Echo effect on a song
#==========================================
"""import soundfile as sf
import librosa
import numpy as np
import random

sample_rate= 44100
blah, sr = librosa.load("Panjab.mp3", sr=sample_rate)
outsong =np.empty(int((blah.size)))
echo = 0.2 #in Seconds
echo_length = int(echo*sample_rate)
print(echo_length)
outsong[:echo_length] = blah[:echo_length] # copy the first ecolength time peroid of song
outsong[echo_length:] = blah[echo_length:] # copy the rest of the song to the output song

#for i in range(echo_length, blah.size):
    #outsong[i] = blah[i] + blah[i-echo_length]

sf.write("Panjab.wav", outsong, sr, subtype="PCM_16")"""

#===========================================
#Drawing a bar graph using turtle
#===========================================
import turtle
import random
import time
debayan = turtle.Turtle()
debayan.hideturtle()
turtle.tracer(0,0)



def drawBarGraph(L, T, x_space, y_space,x_bar):
    x_shift = n*x_space//2
    y_shift = max(L)*y_space//2
    for i in range(len(L)):
        T.penup()
        T.setpos((i * x_space) - x_shift, 0 - y_shift)
        T.pendown()
        T.setpos((i * x_space) - x_shift, L[i]*y_space - y_shift)
        T.setpos((i * x_space) - x_shift + x_bar, L[i]*y_space - y_shift)
        T.setpos((i * x_space) - x_shift + x_bar, 0 - y_shift)
        T.penup()
    turtle.update()

def swapbars(L, T, x_space, y_space, x_bar, i, j):
    # swap the bars at index i and j in the list L and also swap the bars in the turtle graph
    L[i], L[j] = L[j], L[i]
    T.clear()
    drawBarGraph(L, T, x_space, y_space,x_bar)
    
n = 30
L = [i for i in range(n)]
random.shuffle(L)

x_space = 18
x_bar = 10
y_space = 10

drawBarGraph(L, debayan, x_space, y_space,x_bar)
time.sleep(20)
swapbars(L, debayan, x_space, y_space,x_bar, 0, 1)
turtle.update()
turtle.done() # window doesn't disappear