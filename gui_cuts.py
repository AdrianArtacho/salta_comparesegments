#!/usr/bin/env python
# import easygui
from easygui import *
# import sys
import gui_abstractions.gui_choosefile as gui_choosefile
import gui_abstractions.gui_menu as gui_menu

def main(browse_warning=False):
    if browse_warning:
        # Messagebox
        message = "Select the .CSV file (..._cutsf.csv) to import."
        title = "Choose CUTSF.CSV file"
        ok_btn_txt = "Ok"
        output = msgbox(message, title, ok_btn_txt)
        # printing the output
        # print("User pressed  : " + output)
    else:
       print("Select the .CSV file (...cutsf.csv) to import...") 

    # exit()
    # Select input path
    input_path_options = ['input', '../tmm2python/TMMMatlabCode/MotionSegmentation/OUTPUT']
    input_path = gui_menu.main(input_path_options, 
                               "Select where to look for input files", 
                               "Input Path", 
                               default_option=0, 
                               font=('Arial Bold', 14))


    # Value = easygui.fileopenbox()
    Value = gui_choosefile.main(["Cutsf/b folder", input_path, "f.csv"])
    print("Value returned:", Value)
    # quit()
    # print(Value)
    return Value


if __name__ == '__main__':
    # browse_warning = False
    main(browse_warning=False)