from easygui import *

browse_warning = True

import gui_cuts
path_cutsf = gui_cuts.main(browse_warning)
if path_cutsf == None:
    path_cutsf = True   #default value if the dialog is closed prematurely


# path_cutsf = 'input/exp5_crop-L_S16_ts_cutsf.csv'
print("path_cutsf (arg1):", path_cutsf)


# highest_frame = 4068
dialog = msgbox("Choose the original .csv file to extract highest frame", "Highest frame", "(spacebar)")
import gui_abstractions.gui_lastframe as gui_lastframe
highest_frame = gui_lastframe.main('whatever')  # E.g. 4068
print("highest_frame (arg2):", highest_frame)


import gui_abstractions.gui_framerate as gui_framerate
(length_seconds, source_framerate, framerate_rounded) = gui_framerate.main(highest_frame)

# length_seconds = 136.0 
print("length_seconds (arg3):", length_seconds)


# exit()
# source_framerate = 29.91176470588235 
print("source_framerate (arg4):", source_framerate)

# framerate_rounded = 30
print("framerate_rounded (arg5):", framerate_rounded)
# exit()

print("CMD:")
print("python", 
      "comparesegments_cmd.py", 
      path_cutsf,
      highest_frame,
      length_seconds,
      source_framerate,
      framerate_rounded)

# exit()

import comparesegments_cmd
process_return = comparesegments_cmd.main([path_cutsf, 
                                          highest_frame, 
                                          length_seconds, 
                                          source_framerate, 
                                          framerate_rounded])

# python comparesegments_cmd.py input/exp5_crop-L_S16_ts_cutsf.csv 4068 136.0 29.91176470588235 30 

print(process_return)
