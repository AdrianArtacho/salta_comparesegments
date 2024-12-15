import os
import json
import pandas as pd
import gui.gui_browse_t as gui_browse


def extract_path_beginning(json_files, verbose=False):
    example_json_path = json_files[0]
    if verbose:
        print(example_json_path)
    example_path_parts = example_json_path.split('_')
    return example_path_parts

def main(folder_path=''):
    
    # Step 1: Ask the user to choose which folder to look into
    if folder_path == '':
        selected_file_path = gui_browse.main(params_title='Select one JSON file in the directory to be processed...',
                                params_initbrowser='JSON/',
                                params_extensions='.json',)

        print(selected_file_path)
        # exit()

        folder_path = os.path.dirname(selected_file_path)
    else:
        folder_path = folder_path
    
    print("The directory path is:", folder_path)
    # exit()

    ## FIND 'CUTSF' FILES
    # Ensure the user selected a folder
    if not folder_path:
        print("No folder was selected. Exiting script.")
    else:

        # Step 2: List all .json files in that folder
        json_files = [f for f in os.listdir(folder_path) if f.endswith('.json')]

        # List to hold file data
        data_list = []

        # Go through each .json file, extracting the "relweight" value
        for file in json_files:
            with open(os.path.join(folder_path, file), 'r') as json_file:
                data = json.load(json_file)
                relweight = data.get("relweight")
                # print(relweight)
                # exit()
                if relweight is not None:
                    data_list.append({"FileName": file, "RelWeight": relweight})

        # Create a DataFrame
        df = pd.DataFrame(data_list)
        # print(df)
        if df.empty:
            # print("empty")
            highest_value = 0
            lowest_value = 0
            # Adding a new column 'RelWeight' with all values initialized to 0
            df['RelWeight'] = 0
            
        else:   # Not Empty
            # Calculate highest and lowest 'relweight' values
            highest_value = df['RelWeight'].max()
            lowest_value = df['RelWeight'].min()

            # Normalize 'relweight' values and add them as a new column
            df['NormalizedValue'] = (df['RelWeight'] - lowest_value) / (highest_value - lowest_value)

        # Update the JSON files with the normalized value
        for index, row in df.iterrows():
            file_path = os.path.join(folder_path, row['FileName'])
            with open(file_path, 'r+') as json_file:
                data = json.load(json_file)
                data['relnorm'] = row['NormalizedValue']
                json_file.seek(0)  # Go to the beginning of the file
                json.dump(data, json_file, indent=4)
                json_file.truncate()  # Remove remaining part of the old content

        print("Normalization and updates are completed.")
        # root.destroy()  # Close the Tkinter instance properly

        png_files = [f for f in os.listdir(folder_path) if f.endswith('.png')]

        path_parts = extract_path_beginning(json_files)

        return folder_path, json_files, png_files, path_parts

if __name__ == '__main__':
    main()