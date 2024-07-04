import feat_relnorm
import pyt.paths.create_folder as create_folder
import gui.gui_enterstring as gui_enterstring
import pyt.paths.copy_file as copy_file
import pyt.paths.delete_file as delete_file

def main(verbose=False):
    folder_path, json_files, png_files, path_parts = feat_relnorm.main()
    # exit()
    if verbose:
        print("folder_path", folder_path)
        # exit()
        print("json_files", json_files)
        print("png_files", png_files)
        print("path_parts", path_parts)

    # exit()
    new_folder_name = gui_enterstring.main("Enter the name for this JSON Exchange set", "Enter set name:", "JSON Exchange set", 
         font = ("Arial", 16), default_text=path_parts[0]+"_cuts_?_jsonExchange", 
         verbose=False)

    print("new_folder_name", new_folder_name)
    create_folder.main(new_folder_name, local_folder = folder_path)

    for json_file in json_files:
        destination_path = folder_path+'/'+new_folder_name+'/'+json_file
        print(destination_path)

        original_file_path = folder_path+'/'+ json_file

        copy_file.main(original_file_path, folder_path, new_folder_name)

        delete_file.main(original_file_path)

    for png_file in png_files:
        print(png_file)

        original_file_path = folder_path+'/'+ png_file

        copy_file.main(original_file_path, folder_path, new_folder_name+'/png')

        delete_file.main(original_file_path)

    # working_json_filepath = "INPUT/testu51/testu51_json.json"
#     destination_folder = "INTER"
#     destination_subfolder = "testu51"
#     main(working_json_filepath, destination_folder, destination_subfolder)


if __name__ == '__main__':
    main(verbose=False)