#!/usr/bin/env python
import easygui
from easygui import *
import sys

def main(args):
    last_frame = args
    # print(last_frame)

    text = "The sequence has a total of "+str(last_frame)+" frames. Enter the length (in seconds) of the sequence:"
    title = "Calculate framerate"
    d_text = "273"
    output = enterbox(text, title, d_text)
    # print("type entered:", type(output))
    
    framerate = last_frame / int(output)
    # print(framerate)

    return framerate


if __name__ == '__main__':
    main(sys.argv)