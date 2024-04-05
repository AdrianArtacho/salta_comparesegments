import os
from easygui import msgbox, diropenbox
import gui_abstractions.gui_lastframe as gui_lastframe
import gui_abstractions.gui_framerate as gui_framerate
import gui_abstractions.gui_browse as gui_browse
import comparesegments_cmd

# # Specify the initial directory to the local 'input/' folder relative to the current working directory
# initial_directory = os.path.join(os.getcwd(), 'input')

# # Prompt the user to select a folder
# directory_to_search = diropenbox(msg='Select the folder containing the .csv files', 
#                                  title='Browse Folder', 
#                                  initialdir=initial_directory)

selected_file_path = gui_browse.main(params_title='Select one file in the directory to be processed...',
                        params_initbrowser='input/',
                        params_extensions='',)

directory_to_search = os.path.dirname(selected_file_path)
print("The directory path is:", directory_to_search)
# exit()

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
        # Loop through each file and process it
        # Assuming the rest of the script stays the same, including user dialogs
        dialog = msgbox("Choose the original .csv file to extract highest frame", "Highest frame", "(spacebar)")
        highest_frame = gui_lastframe.main('whatever')  # E.g. 4068
        print("highest_frame (arg2):", highest_frame)

        (length_seconds, source_framerate, framerate_rounded) = gui_framerate.main(highest_frame)
        print("length_seconds (arg3):", length_seconds)
        print("source_framerate (arg4):", source_framerate)
        print("framerate_rounded (arg5):", framerate_rounded)

        for path_cutsf in cutsf_files:
            print("Processing file:", path_cutsf)

            print("CMD:")
            print("python", "comparesegments_cmd.py", path_cutsf, highest_frame, length_seconds, source_framerate, framerate_rounded)

            process_return = comparesegments_cmd.main([path_cutsf, highest_frame, length_seconds, source_framerate, framerate_rounded])
            print(process_return)
