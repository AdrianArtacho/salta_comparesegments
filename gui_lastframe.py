#!/usr/bin/env python
import easygui
from easygui import *
import sys
import pandas as pd

def main(args):
    # Boolean
    # buttons = ["Transpose dataframe", "Do NOT transpose"]
    # Value = boolbox("Would you like to transpose ROWS x COLS?", "Transpose", buttons)
    # print(Value)
    
    # Messagebox
    # message = "Select the original .CSV file (e,g, Benet.csv) to find out the total number of frames."
    # # title of the window
    # title = "Total number of frames"
    # # text of the Ok button
    # ok_btn_txt = "Ok"
    # # creating a message box
    # output = msgbox(message, title, ok_btn_txt)
    # printing the output
    # print("User pressed  : " + output)

    Original_file_path = easygui.fileopenbox()
    print(Original_file_path)


    # read CSV file
    frames = pd.read_csv(Original_file_path)

    # count no. of lines
    total_frames = len(frames)
    print("Number of lines present:", total_frames)


    return total_frames


if __name__ == '__main__':
    main(sys.argv)