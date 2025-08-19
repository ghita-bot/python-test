import time
from threading import Thread, Lock
import sys

Lock = Lock()

def animate_text(text, delay=0.1):
    with Lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(Lyric, delay, speed):
    time.sleep(delay)
    animate_text(Lyric, speed)

def sing_song():
    lyrics =[
        ("Do you think i have forgotten?" , 0.1),
        ("Do you think i have forgotten?" , 0.1),
        ("Do you think i have forgotten" , 0.1),
        ("About you?" , 0.2),
        ("There was something bout you that now i cant remember" , 0.08),
        ("Its the same damn thing that made my heart surrender" , 0.1),
        ("And i miss you on a train, I miss you in the morning" , 0.1),
        ("I never know what to thing about" , 0.1),
        ("I thing about youuuuuuuuuuuuuuu" , 0.1),
    ]
    delays = [0.3, 5.0, 10.0, 15.0, 20.3, 25.0, 27.0, 30.2, 33.3]

    Threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        Threads.append(t)
        t.start()

    for thread in Threads:
        Thread.join()

if __name__ == "__main__":
    sing_song()