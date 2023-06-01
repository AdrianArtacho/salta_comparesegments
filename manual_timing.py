import gui_abstractions.gui_choosefile as gui_choosefile
import horizontal
from pathlib import Path

def timestring(string):
    print("string:", string)
    parts = string.split(':')
    secs = (int(parts[0]) * 60) + float(parts[1])
    return secs

timings_file = gui_choosefile.main(["Choose .txt file", 
                                      "input/timings", 
                                      ".txt"])

values_in_seconds = []
with open(timings_file) as f:
    # lines = f.readlines()
    for line in f:
        unstripped_line = line.rstrip()
        # print(unstripped_line)
        splitted_line = unstripped_line.split(' ')
        # print(splitted_line)
        seconds = timestring(splitted_line[0])
        values_in_seconds.append(seconds)

file_stem = Path(timings_file).stem

# print(values_in_seconds)
horizontal.main('list',
                values_in_seconds,
                False,
                True,
                file_stem)