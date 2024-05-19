import feat_relnorm

def main(verbose=False):
    folder_path, json_files, png_files = feat_relnorm.main()
    if verbose:
        print("folder_path", folder_path)
        print("json_files", json_files)
        print("png_files", png_files)

if __name__ == '__main__':
    main(verbose=True)