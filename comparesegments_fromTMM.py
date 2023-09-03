""" comparesegments_fromTMM.py
"""

from easygui import *
import pandas as pd
# import os
from pathlib import Path
import faulthandler
import matplotlib.pyplot as pyplot
import time
import math
import sys
import horizontal

def sorted_gaps(list):
    """ This function takes the sorted list of values,
        of arbitrary length, and returns a list with the gaps between the values.
    """
    list.sort()
    list_max = max(list)
    print("max:", list_max)
    list_min = 0    # I am asuming this

    gap_list = []
    previous_value = 0  # to start with
    # accum_percents = 0
    for n in list:
        gap = n - previous_value
        
        
        # gap_percent = (gap * 100)/list_max
        # percent_rounded = round(gap_percent)
        # print("n:", n, "gap:", gap, "gap_percent:", gap_percent, "rounded:", percent_rounded)
        gap_list.append(gap)
        
        # accum_percents = accum_percents + gap_percent

        previous_value = n
        # new_n = n * 100 / list_max
        # ioi = new_n - previous_value
        # previous_value = ioi        # for the next loop cycle
        # ioi_rounded = round(ioi)
        # print("n:", n, "new_n:", new_n, "ioi:", ioi, "rounded:", ioi_rounded)
        # percentages_list.append(ioi_rounded)
    return gap_list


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
    horizontal_warning = True
    Plot_horizontal = True
    return_gaps = False
    # Plot_Seconds = False
    # framerate = 33 # default
    custom_framerate = True # DEFAULT True
    length_in_seconds = 208 # Depending on the PIECE!!!
    ##-----------


    print("args:", args)
    if len(args) <= 1:  # Meaning, it was run from the terminal
        print("run from terminal!")
    else:
        print("called from another script!")
        Browsing = False
        custom_framerate = False
        length_in_seconds = float(args[1])
        Plot_horizontal = True     # will be plotted in the end
        return_gaps = False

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

    df1 = pd.read_csv(path_cutsf)

    # Extracting source_name from path stem
    splitting_cutsf = Path(path_cutsf)
    splitting_stem = splitting_cutsf.stem
    source_name = splitting_stem[:-1]

    # Finding the name for the cutsb file
    new_stem_b = splitting_stem[:-1] + 'b.csv'
    splitting_parts = list(splitting_cutsf.parts)
    splitting_length = len(splitting_parts)-1

    # Substitute the last part of the path
    splitting_parts[splitting_length] = new_stem_b
    path_cutsb = Path(*splitting_parts)

    print("Cutsb file chosen:", path_cutsb)

    # Read 'cutsb' onto a dataframe
    df2 = pd.read_csv(path_cutsb)
    
    ## Figure out how many frames were in the original file
    # import gui_lastframe
    # frame_last = gui_lastframe.main('')
    # if frame_last == None:
    #     frame_last = True
    #     #default value if the dialog is closed prematurely
    # print("Total number of frames in the original file is", frame_last, type(frame_last))

    # list_frames = list_integers
    # list_integers.append(frame_last)

    import gui_abstractions.gui_lastframe as gui_lastframe
    highest_frame = gui_lastframe.main('whatever')  # E.g. 8247
    
    import gui_abstractions.gui_framerate as gui_framerate
    (length_seconds, source_framerate, framerate_rounded) = gui_framerate.main(highest_frame)
    print("source_framerate", source_framerate)
    print("length_seconds", length_seconds)
    print("framerate_rounded", framerate_rounded)   # E.g. 30 (Mediapipe)

    ##---- Export values as DICT
    import json_cuts
    json_cuts.main(df1, df2, source_name, highest_frame, framerate_rounded, length_seconds)
    exit()

    ## TODO: This part was ill-conceived from the beginning. 
    ## The new (tuples) approach should yield better results, 
    ## and besides, now offers JSON file that can be exchanged 
    ## accross the SALTA environment.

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
    print("List sorted:", list_integers)
    segments_up = len(list_integers)/2
    print("segments_up",segments_up)
    segments_estimate = math.ceil(segments_up)###
    print("number of segments:", segments_estimate)

    ## FINISH lIST WITH LAST FRAME
    if Count_Total_Rows:
        ## First, we need to figure out how many rows were in the original file
        import gui_abstractions.gui_lastframe as gui_lastframe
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
            import gui_abstractions.gui_framerate as gui_framerate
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

        # print("frames:", frames)
        # print("values:", values)
        import intermediate
        intermediate.main(frames, values, splitting_stem)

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
        pyplot.title('Estimated segments: '+str(segments_estimate), 
                     fontdict=None, loc='center', pad=None)
        pyplot.yticks([])
        #adding text inside the plot
        # pyplot.text(0, 0, 'Parabola $Y = x^2$', fontsize = 22)
        # pyplot.show()
        print("path_cutsb",path_cutsb)
        # head, tail = os.path.split(path_cutsb)
        # print("tail",tail)
        stem_name = Path(path_cutsb).stem
        frame_plot_filename = 'output/'+stem_name+'_segments.png'
        print('creating frame plot at:') 
        print(frame_plot_filename)
        pyplot.savefig(frame_plot_filename)
    else:
        print("(Not printing frame plot)")

    gaplist = sorted_gaps(list_integers)
    # print("percentages:", gaplist)

    if horizontal_warning:
        user_confirmation = ynbox("Do you wish to generate a horizontal plot?", # message
                                "Horizontal plot (Y/N)")      # title

    if user_confirmation:
        # print("user confirms")
        Plot_horizontal = True
    else:
        print("Cancelling the generation of horizontal plot.")
        Plot_horizontal =  False

    if Plot_horizontal == True:
        print("generating horizontal plot:", "output/"+stem_name+"_horizontal.png")      
        horizontal.main('list',     # list / dictionary
                        gaplist,    # list with the gap values
                        False,      # show horizontal plot
                        True,       # save horizontal plot as .png 
                        stem_name)  # for the plot .png file

    if return_gaps == True:
        print("returning gaps!")
        return gaplist

if __name__ == '__main__':
    main(sys.argv)