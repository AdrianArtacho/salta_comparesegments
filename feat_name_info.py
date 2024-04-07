import re

## EXTRACT INFO
def main(input_string, verbose=False):
    # Split the input string by underscores and spaces
    parts = re.split(r'[_\s]', input_string)
    
    # Get the last word and remove any leading/trailing spaces
    last_word = parts[-1].strip()
    
    # Get the float value (if exists) and remove any leading/trailing spaces
    float_value = None
    if parts[-2].replace('.', '').isdigit():
        float_value = float(parts[-2])
    
    # Get the Chroma Deviation string
    feature_string = parts[3].strip()
    # chroma_deviation = '_'.join(parts[:3]).strip()
    
    # Get the rest of the string
    name_string = '_'.join(parts[:-3]).strip()
    
    

    # Test the function
    # input_string = "exp5b_celloS67_ts_ChromaDeviation 19587.31473635905_cuts"
    # float_value, last_word, feature_name, rest = main(input_string)
    if verbose:
        print("Float value:", float_value)
        print("Last word:", last_word)
        print("Chroma Deviation:", feature_string)
        print("Rest:", name_string)

    return name_string, feature_string, float_value, last_word

if __name__ == '__main__':
    input_string = "exp5b_celloS67_ts_ChromaDeviation 19587.31473635905_cuts"
    main(input_string, verbose=True)
