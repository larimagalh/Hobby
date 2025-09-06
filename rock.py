import sys
from rich import print
from time import sleep
import time

def printlyrics():
    
    lines = [
        ("I wanna da-", 0.9), #1
        ("I wanna dance in the lights", 2.7),#2
        ("I wanna ro-", 1.0),#3
        ("I wanna rock your body", 2.7),#4
        ("I wanna go", 0.9),#5
        ("I wanna go for a ride", 2.9),#6
        ("Hop in the music and", 2.0),#7
        ("Rock your body", 1.9),#8
        ("Rock that body", 1.0),#9
        ("come on, come on", 0.9),#10
        ("Rock that body", 1.0),#11
        ("(Rock your body)", 0.9),#12
        ("Rock that body", 1.0),#13
        ("come on, come on", 0.9),#14
        ("Rock that body", 2.0),#15
    ]

    for line, delay in lines:
        print(f"[bold cyan]{line}[/bold cyan]")  
        sleep(delay)


printlyrics()

    
