""" comparesegments_fromTMM.py
"""

from easygui import *
import pandas as pd
# import os
from pathlib import Path
import faulthandler
import matplotlib.pyplot as pyplot
# import time
# import math
import sys
# import horizontal

verbose = False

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
    browse_warning = False
    Browsing = True
    # Count_Total_Rows = False
    # Plot_Frames = True
    # horizontal_warning = True
    # Plot_horizontal = True
    # return_gaps = False
    # Plot_Seconds = False
    # framerate = 33 # default
    # custom_framerate = True # DEFAULT True
    # length_in_seconds = 208 # Depending on the PIECE!!!
    ##-----------


    # print("args:", args, len(args[0]))
    parsed_args_list = args[0]
    if verbose:
        print(parsed_args_list)


    # This gets rid of the first element of the list if it is the script name itself (e.g. when typing it in the terminal)
    if parsed_args_list and parsed_args_list[0] == 'comparesegments_cmd.py':
        parsed_args_list.pop(0)

    if verbose:
        print("parsed_args_list:", parsed_args_list)
        print(len(parsed_args_list))
        print("(original arguments list)", args)

    if len(args[0]) <= 1:  # Meaning, it was run from the terminal, with no additional arguments
        print("run from terminal!")
        Browsing = True
    else:
        print("called from another script!")
        Browsing = False
        # custom_framerate = False
        # length_in_seconds = float(args[1])    AAB
        # Plot_horizontal = True     # will be plotted in the end   AAB
        # return_gaps = False   AAB

    if verbose:
        print("Browsing:", Browsing)
    
    # Dialog to choose cutsf.csv
    if Browsing:
        import gui_cuts
        path_cutsf = gui_cuts.main(browse_warning=browse_warning)
        # exit()
        if path_cutsf == None:
            path_cutsf = True
            #default value if the dialog is closed prematurely
    else:
        path_cutsf = parsed_args_list[0]
    
    if verbose:
        print("Cutsf file chosen:", path_cutsf)

    
    ## READ cutsf ONTO DATAFRAME
    try:
        df1 = pd.read_csv(path_cutsf)
        # if df1.empty:
        #     print("The CSV file is empty.")
        # else:
        #     print("The CSV file has data.")

        if df1.columns.size == 0:
            print("The CSV file has no columns.")
        else:
            # The DataFrame has columns (and possibly data)
            print("The CSV file has columns.")

            if verbose:
                print(df1.head())

            # Extracting source_name from path stem
            splitting_cutsf = Path(path_cutsf)
            splitting_stem = splitting_cutsf.stem
            source_name = splitting_stem[:-1]       #source_name seems to be the file name without f/b as last character
            if verbose:
                print("source_name:", source_name)
            
            # Finding the name for the cutsb file
            new_stem_b = splitting_stem[:-1] + 'b.csv'
            splitting_parts = list(splitting_cutsf.parts)
            splitting_length = len(splitting_parts)-1

            
            # Substitute the last part of the path
            splitting_parts[splitting_length] = new_stem_b
            path_cutsb = Path(*splitting_parts)

            print("Cutsb file chosen:", path_cutsb)
            
            # try:
            #     df1 = pd.read_csv(path_cutsf)
            #     if df1.empty:
            #         print("The CSV file is empty.")
            #     else:
            #         print("The CSV file has data.")



            ## READ 'cutsb' ONTO A DATAFRAME
            df2 = pd.read_csv(path_cutsb)
            if df2.columns.size == 0:
                print("The CSV2 file has no columns.")
            else:
                # The DataFrame has columns (and possibly data)
                print("The CSV2 file has columns.")

                if Browsing:
                    import gui_abstractions.gui_lastframe as gui_lastframe
                    highest_frame = gui_lastframe.main('whatever')  # E.g. 8247
                else:
                    highest_frame = int(parsed_args_list[1])

                if verbose:    
                    print("highest_frame:", highest_frame)
                
                if Browsing:
                    import gui_abstractions.gui_framerate as gui_framerate
                    (length_seconds, source_framerate, framerate_rounded) = gui_framerate.main(highest_frame)
                else:
                    length_seconds = float(parsed_args_list[2])
                    source_framerate = float(parsed_args_list[3])
                    framerate_rounded = float(parsed_args_list[4])

                if verbose:
                    print("source_framerate", source_framerate)
                    print("length_seconds", length_seconds)
                    print("framerate_rounded", framerate_rounded)   # E.g. 30 (Mediapipe)


                ##---- Export values as DICT
                import json_cuts
                json_cuts.main(df1, df2, source_name, highest_frame, framerate_rounded, length_seconds,
                               current_filename=source_name)

    except pd.errors.EmptyDataError:
        print("No data in CSV file.")
    except FileNotFoundError:
        print("CSV file not found.")

    return "done!"

if __name__ == '__main__':
    main(sys.argv)