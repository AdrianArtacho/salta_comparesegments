import os
from easygui import msgbox, diropenbox
import gui.gui_lastframe as gui_lastframe
import gui.gui_framerate_simple as gui_framerate
import gui.gui_browse_t as gui_browse
import comparesegments_cmd
import feat_relnorm
import subprocess



def main(directory_to_search='',
         verbose=True,
         highest_frame='',
         length_seconds='',
         source_framerate='',
         framerate_rounded=''):
    
    # List to store subprocesses
    # processes = []

    if verbose:
        print("directory_to_search:", directory_to_search)
        # exit()

    ## SELECT DIRECTORY TO SEARCH FOR CUTSf/b FILES
    if directory_to_search == '':
        selected_file_path = gui_browse.main(params_title='Select one file in the directory to be processed...',
                                params_initbrowser='INPUT/',
                                params_extensions='',
                                size=(40,20),
                                verbose=True)

        print("selected_file_path:", selected_file_path)
        # exit()
        directory_to_search = os.path.dirname(selected_file_path)
    else:
        directory_to_search = directory_to_search
    
    print("The directory path is:", directory_to_search)
    # exit()

    ## FIND 'CUTSF' FILES
    # Ensure the user selected a folder
    if not directory_to_search:
        print("No folder was selected. Exiting script.")
    else:
        # Find all files in the directory ending with 'cutsf.csv'
        cutsf_files = [os.path.join(directory_to_search, f) for f in os.listdir(directory_to_search) if f.endswith('cutsf.csv')]
        
        # Check if no files were found
        if not cutsf_files:
            print("No files ending with 'cutsf.csv' were found in the selected folder.")
        else:
            

            # If no values are provided via command, ask the user to locate origina CSV file
            if highest_frame == '':
                print("no highest_frame provided")
                msgbox("Choose the original .csv file to extract highest frame", "Highest frame", "(spacebar)")
                highest_frame = gui_lastframe.main('whatever')  # E.g. 4068
            else:
                # print("highest_frame provided:", highest_frame)
                highest_frame = highest_frame
            
            if verbose:
                print("highest_frame (arg2):", highest_frame)

            if length_seconds == '':
                (length_seconds, source_framerate, framerate_rounded) = gui_framerate.main(highest_frame)
            else:
                length_seconds = length_seconds
                source_framerate = source_framerate
                framerate_rounded = framerate_rounded

            if verbose:
                print("length_seconds (arg3):", length_seconds)
                print("source_framerate (arg4):", source_framerate)
                print("framerate_rounded (arg5):", framerate_rounded)

            ## LOOP THROUGH ALL FILES AND PROCESS THEM
            for path_cutsf in cutsf_files:
                print("Processing file:", path_cutsf)

                if verbose:
                    print("CMD:")
                    print("python", "comparesegments_cmd.py", path_cutsf, highest_frame, length_seconds, source_framerate, framerate_rounded)

                # processes.append(subprocess.Popen(["python", "comparesegments_cmd.main([path_cutsf, highest_frame, length_seconds, source_framerate, framerate_rounded])"]))
                process_return = comparesegments_cmd.main([path_cutsf, highest_frame, length_seconds, source_framerate, framerate_rounded])
                print(process_return)

    # print("Choose now the folder, where all .json files were stored, to generate a 'relnorm' value for each of them")
    # feat_relnorm.main()
    # Add subprocesses to the list
    # processes.append(subprocess.Popen(["python", "script1.py"]))
    # processes.append(subprocess.Popen(["python", "script2.py"]))
    # Add more subprocesses if needed

    # Return the list of subprocesses
    return "Comparesegments_CMD is DONE."

if __name__ == '__main__':
    # main(directory_to_search="/Users/artacho/Work/Dissertation/CODE/salta/comparesegments/input/exp5b_audio/ee",
    #      highest_frame=4068, #4068
    #      length_seconds=136, #136
    #      source_framerate=29.91176470588235,
    #      framerate_rounded=30,
    #      verbose=True) 
    main()