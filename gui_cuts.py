#!/usr/bin/env python
import easygui
from easygui import *
import sys

def main(browse_warning):
    if browse_warning:
        # Messagebox
        message = "Select the .CSV files (forward, backward) to import..."
        title = "Choose CUT files"
        ok_btn_txt = "Ok"
        output = msgbox(message, title, ok_btn_txt)
        # printing the output
        # print("User pressed  : " + output)
    else:
       print("Select the .CSV files (forward, backward) to import...") 

    Value = easygui.fileopenbox()
    # print(Value)
    return Value


if __name__ == '__main__':
    main(sys.argv)