#!/usr/bin/env python
import easygui
from easygui import *
import sys

def main(args):
    # Boolean
    # buttons = ["Transpose dataframe", "Do NOT transpose"]
    # Value = boolbox("Would you like to transpose ROWS x COLS?", "Transpose", buttons)
    # print(Value)
    
    # Messagebox
    message = "Select the .CSV files (forward, backward) to import"
    # title of the window
    title = "Choose CUT files"
    # text of the Ok button
    ok_btn_txt = "Ok"
    # creating a message box
    output = msgbox(message, title, ok_btn_txt)
    # printing the output
    # print("User pressed  : " + output)

    Value = easygui.fileopenbox()
    # print(Value)
    return Value


if __name__ == '__main__':
    main(sys.argv)