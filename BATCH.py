import os
# from easygui import msgbox, diropenbox
# import gui.gui_lastframe as gui_lastframe
# import gui.gui_framerate_simple as gui_framerate
import gui.gui_browse_t as gui_browse
# # import comparesegments_cmd
# # import feat_relnorm
import gui.gui_button_t as gui_button
import pyt.paths.copy_folder as copy_folder
import gui.gui_multiple_t as gui_multiple
import pyt.paths.create_folder as create_folder
import pyt.paths.copy_file as copy_file
import pyt.paths.delete_file as delete_file
import gui.gui_enterstring_t as gui_enterstring



def main(directory_to_search='',
         verbose=True,
         highest_frame='',
         length_seconds='',
         source_framerate='',
         framerate_rounded=''):
    # exit()
    gui_options = ("Yes", "No")
    copy_over_cuts_from_TMM = gui_button.main(gui_options, default_option=0,
                                              dialog_text="COPY folder from `motseg/OUTPUT/` to `INPUT/`?",
                                              title="Copy Over Files?")
    print("returned:", copy_over_cuts_from_TMM)
    # exit()
    if copy_over_cuts_from_TMM == gui_options[0]:
        print("There we go!")

        # source_folder = "/Users/artacho/Work/Dissertation/CODE/salta/tmm2python/TMMMatlabCode/MotionSegmentation/OUTPUT"
        source_folder = "../motseg/OUTPUT"
        wrapping_folder_name = "exp?"
        destination_folder = "INPUT/"

        entered_string = gui_enterstring.main("(cuts FeatureCuts)", 
                                              "Enter set name", 
                                              "Name this set",
                                              font = ("Arial", 16), 
                                              default_text=wrapping_folder_name+"_cuts_?_FeatureCuts",
                                              verbose=False)
        
        wrapping_folder_name = entered_string
        print("wrapping_folder_name", wrapping_folder_name)

        # exit()

        multiple_files = gui_multiple.main(params_title = "Window title", 
                                           params_text = "Select one or more files:",
                                           params_initbrowser=source_folder, 
                                           params_extensions = '.csv', 
                                           verbose=False)
        # exit()
        # CREATE FOLDER IN TMM/OUTPUT/
        create_folder.main(wrapping_folder_name, local_folder = source_folder) 

        # exit()

        # MOVE FILES ONTO THAT FOLDER
        for file in multiple_files:
            copy_file.main(file, destination_folder, wrapping_folder_name) # LOCALLY
            copy_file.main(file, source_folder, wrapping_folder_name) # in TMM
            delete_file.main(file)

        # Call the function to copy the folder
        copy_folder.main(source_folder, destination_folder)

        directory_to_search = source_folder #AAB

    # exit()
    if verbose:
        print("directory_to_search:", directory_to_search)
        print("source_folder:", source_folder)
        
    # exit()

    ## SELECT DIRECTORY TO SEARCH FOR CUTSf/b FILES
    if directory_to_search == '':
        selected_file_path = gui_browse.main(params_title='Select one file in the directory to be processed...',
                                params_initbrowser='INPUT/',
                                params_extensions='',
                                # size=(40,20),
                                verbose=True)
        exit()
        print("selected_file_path:", selected_file_path)
        # exit()
        directory_to_search = os.path.dirname(selected_file_path)
    else:
        directory_to_search = directory_to_search
    
    print("The directory path is:", directory_to_search)
    exit()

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
                button_options = ["Enter highest frame manually", "Extract higest frame from file."]
                button_choice = gui_button.main(button_options, 
                                                default_option=0,
                                                dialog_text="Select an Option",
                                                title="Choice")
                print(button_choice)
                if button_choice == button_options[0]:   # Enter manually
                    manual_highest_frame = gui_enterstring.main("Enter highest frame", "Higest frame (Integer)", "Enter manually",
                                              font = ("Arial", 16), default_text="0",verbose=False)
                    highest_frame = int(manual_highest_frame)
                    print("Manually entered highest frame:", highest_frame)
                else:
                # exit()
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

                process_return = comparesegments_cmd.main([path_cutsf, highest_frame, length_seconds, source_framerate, framerate_rounded])
                print(process_return)

    # print("Choose now the folder, where all .json files were stored, to generate a 'relnorm' value for each of them")
    # feat_relnorm.main()
    return directory_to_search

if __name__ == '__main__':
    # main(directory_to_search="/Users/artacho/Work/Dissertation/CODE/salta/comparesegments/input/exp5b_audio/ee",
    #      highest_frame=4068, #4068
    #      length_seconds=136, #136
    #      source_framerate=29.91176470588235,
    #      framerate_rounded=30,
    #      verbose=True) 
    main()