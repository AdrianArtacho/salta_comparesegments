import easygui
import pandas as pd
# import os
from pathlib import Path
import faulthandler
import matplotlib.pyplot as pyplot
import time

faulthandler.enable()

Browsing = True
Count_Total_Rows = False
Plot_Frames = True
Plot_Seconds = False
framerate = 33 # default

# Dialog to choose cutsf.csv
if Browsing:
    import gui_cuts
    path_cutsf = gui_cuts.main('')
    if path_cutsf == None:
        path_cutsf = True
        #default value if the dialog is closed prematurely
else:
    path_cutsf = '/Users/artacho/Documents/pythonsandbox/SALTA/comparesegments/input/Damiansolo_piped_trs/cutsf.csv'
print("Cutsf file chosen:", path_cutsf)

df1 = pd.read_csv(path_cutsf)
# print(df1)

if Browsing:
    path_cutsb = easygui.fileopenbox()
else:
    path_cutsb = '/Users/artacho/Documents/pythonsandbox/SALTA/comparesegments/input/Damiansolo_piped_trs/cutsb.csv'
print("Cutsb file chosen:", path_cutsb)

df2 = pd.read_csv(path_cutsb)
# print(df2)


## COMBINING LISTS
columns1 = df1.columns
list1 = columns1.to_list()

columns2 = df2.columns
list2 = columns2.to_list()

list_combined = list1 + list2

## CAST VALUES AS INTEGERS
list_integers = [eval(i) for i in list_combined]

## SORT VALUES
list_integers.sort()
# print(type(list_integers))
print("List sorted:", list_integers)

## FINISH lIST WITH LAST FRAME
if Count_Total_Rows:
    ## First, we need to figure out how many rows were in the original file
    import gui_lastframe
    frame_last = gui_lastframe.main('')
    if frame_last == None:
        frame_last = True
        #default value if the dialog is closed prematurely
    print("Total number of frames in the original file is", frame_last, type(framerate))
else:
    frame_last = 4580
    # frame_last = 8300  # last frame in the series. E.g. 8240
    print("Asuming that the total number of frames is", frame_last)
frame_last = int(frame_last)
# list_frames = list_integers
list_integers.append(frame_last)

## CREATE plot lists (frames)
if Plot_Frames:
    frame_value = 1 # default absolute value. Default is |1| 
    frame_count = 0 # starting frame
    frames = []     # empty frames list
    values = []     # empty values list
    value_count = 0 # where to start counting the values in the list_integer...

    while (frame_count < frame_last):
        frames.append(frame_count)
        if frame_count < list_integers[value_count]:
            values.append(frame_value)
        else:
            frame_value = frame_value * -1
            values.append(frame_value)
            value_count = value_count + 1
        frame_count = frame_count + 1

    import gui_framerate
    framerate = gui_framerate.main(frame_last)
    if framerate == None:
        framerate = True
        #default value if the dialog is closed prematurely
    print("framerate is", framerate, type(framerate))
    framerate_rounded = int(round(framerate, 0))

    pyplot.plot(frames, values)
    
    list_integers = list_integers[ : -1]    # remove last value
    # print("list length is", len(list_integers))
    annot_height = 1.0
    delta_height = annot_height*2/len(list_integers)
    # print(delta_height)
    for i in list_integers:
        annot_value = i/framerate_rounded
        annot_rounded = round(annot_value, 0)
        # seconds = 52910
        annot_string = time.strftime("%M:%S", time.gmtime(annot_rounded))
        pyplot.annotate(str(annot_string), xy = (i-50,annot_height ))
        annot_height = annot_height-delta_height

    pyplot.axis([0, frame_last, -1.1, 1.1])
    string_ylabel = 'Value range between '+str(frame_value)+' and '+str(frame_value*(-1))
    pyplot.ylabel(string_ylabel)
    string_xlabel = 'frames'
    pyplot.xlabel(string_xlabel)
    pyplot.title('Cuts', fontdict=None, loc='center', pad=None)
    pyplot.yticks([])
    # pyplot.show()
    print("path_cutsb",path_cutsb)
    # head, tail = os.path.split(path_cutsb)
    # print("tail",tail)
    stem_name = Path(path_cutsb).stem
    print(stem_name)
    pyplot.savefig('output/'+stem_name+'_segments.png')
else:
    print("(Not printing frame plot)")


## PLOTS BASED ON SECONDS
if Plot_Seconds:
    # Convert list_integers to list_secs
    import gui_framerate
    framerate = gui_framerate.main(frame_last)
    if framerate == None:
        framerate = True
        #default value if the dialog is closed prematurely
    print("framerate is", framerate, type(framerate))
    framerate_rounded = round(framerate, 0)

    list_seconds = []
    for i in list_integers:
        list_seconds.append(round(i/framerate_rounded,2))
    print(list_seconds)

    ## CREATE plot lists (seconds)
    secs_value = 1 # default absolute value. Default is |1| 
    secs_count = 0 # starting frame
    secs = []     # empty frames list
    values = []     # empty values list
    value_count = 0 # where to start counting the values in the list_integer...

    while (secs_count < secs_last):
        secs.append(secs_count)
        if secs_count < list_integers[value_count]:
            values.append(secs_value)
        else:
            secs_value = secs_value * -1
            values.append(secs_value)
            value_count = value_count + 1
        secs_count = secs_count + 1

    pyplot.plot(secs, values)
    pyplot.axis([0, frame_last, -1.1, 1.1])
    string_ylabel = 'Value range between '+str(secs_value)+' and '+str(secs_value*(-1))
    pyplot.ylabel(string_ylabel)
    string_xlabel = 'seconds'
    pyplot.xlabel(string_xlabel)
    pyplot.title('Cuts (seconds)', fontdict=None, loc='center', pad=None)
    pyplot.yticks([])
    pyplot.show()
    # pyplot.savefig('output/foo.png')
else:
    print("(not showing secs plot)")