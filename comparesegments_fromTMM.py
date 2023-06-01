""" comparesegments_fromTMM.py
"""

# import easygui
import pandas as pd
# import os
from pathlib import Path
import faulthandler
import matplotlib.pyplot as pyplot
import time
import math
import sys

def main(*args):
    """ It combines forward and backward cuts,
        and generates a graph.
    """
    faulthandler.enable()

    ##--------- options
    browse_warning = True
    Browsing = True
    Count_Total_Rows = False
    Plot_Frames = True
    # Plot_Seconds = False
    # framerate = 33 # default
    custom_framerate = True # DEFAULT True
    length_in_seconds = 208 # Depending on the PIECE!!!
    ##-----------

    if len(args) == 0:  # Meaning, it was run from the terminal
        print("run from terminal!")
    else:
        print("called from another script!")
        Browsing = False
        custom_framerate = False
        length_in_seconds = float(args[1])

    # Dialog to choose cutsf.csv
    if Browsing:
        import gui_cuts
        path_cutsf = gui_cuts.main(browse_warning)
        if path_cutsf == None:
            path_cutsf = True
            #default value if the dialog is closed prematurely
    else:
        path_cutsf = args[0]
    print("Cutsf file chosen:", path_cutsf)

    # quit()
    df1 = pd.read_csv(path_cutsf)
    # print(df1)

    splitting_cutsf = Path(path_cutsf)
    # splitting_name = splitting_cutsf.name
    # print("splitting_name", splitting_name)
    splitting_stem = splitting_cutsf.stem
    # print("splitting_stem", splitting_stem)

    new_stem_b = splitting_stem[:-1] + 'b.csv'
    # print("new_stem_b", new_stem_b)

    splitting_parts = list(splitting_cutsf.parts)
    # print("splitting_parts", splitting_parts)
    splitting_length = len(splitting_parts)-1
    # print("splitting_length", splitting_length)
    # print("splitting_parts11", splitting_parts[splitting_length])

    # Substitute the last part of the path
    splitting_parts[splitting_length] = new_stem_b
    path_cutsb = Path(*splitting_parts)



    # if Browsing:
    #     path_cutsb = easygui.fileopenbox()
    # else:
    #     path_cutsb = '/Users/artacho/Documents/pythonsandbox/SALTA/comparesegments/input/Damiansolo_piped_trs/cutsb.csv'
    print("Cutsb file chosen:", path_cutsb)

    # quit()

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
    segments_up = len(list_integers)/2
    print("segments_up",segments_up)
    segments_estimate = math.ceil(segments_up)
    # print(math.ceil(4.2))
    print("number of segments:", segments_estimate)

    ## FINISH lIST WITH LAST FRAME
    if Count_Total_Rows:
        ## First, we need to figure out how many rows were in the original file
        import gui_lastframe
        frame_last = gui_lastframe.main('')
        if frame_last == None:
            frame_last = True
            #default value if the dialog is closed prematurely
        print("Total number of frames in the original file is", frame_last, type(frame_last))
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

        if custom_framerate:
            import gui_framerate
            framerate = gui_framerate.main(frame_last)
            if framerate == None:
                framerate = True
                #default value if the dialog is closed prematurely
            # print("framerate is", framerate, type(framerate))
            # framerate_rounded = int(round(framerate, 0))
        else:
            framerate = frame_last / length_in_seconds    
            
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
        pyplot.title('Estimated segments: '+str(segments_estimate), fontdict=None, loc='center', pad=None)
        pyplot.yticks([])
        #adding text inside the plot
        # pyplot.text(0, 0, 'Parabola $Y = x^2$', fontsize = 22)
        # pyplot.show()
        print("path_cutsb",path_cutsb)
        # head, tail = os.path.split(path_cutsb)
        # print("tail",tail)
        stem_name = Path(path_cutsb).stem
        print(stem_name)
        pyplot.savefig('output/'+stem_name+'_segments.png')
    else:
        print("(Not printing frame plot)")

if __name__ == '__main__':
    main(sys.argv)