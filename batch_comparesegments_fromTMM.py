import comparesegments_fromTMM
import gui_abstractions.gui_choosefile as gui_choosefile
from easygui import *
from pathlib import Path
import horizontal

first_cutsfile = gui_choosefile.main(["Choose the largest numbered (e.g. 33f) file in 'cutsf.csv' folder", 
                                      "input", 
                                      "f.csv"])
print("Value returned:", first_cutsfile)

length_in_seconds = enterbox("Enter the length (in seconds) of the sequence:", 
                             "Calculate framerate", 
                             "273")

defining_string = enterbox("Write the defining id string (e.g. '_1f_')", 
                             "Identifying string", 
                             "tsr_1f_cuts")
print("defining_string", defining_string)

charposition = 0
numericchars = []
for char in defining_string:
    # print("position", charposition, "character:",char)
    # print(char.isnumeric())
    if char.isnumeric():
       numericchars.append(charposition) 
    charposition = charposition + 1

print("numericchars", numericchars)
# print(min(numericchars))
print(max(numericchars))
string_before = ''.join(defining_string[:min(numericchars)])
print("string_before:", string_before)
string_after = ''.join(defining_string[(max(numericchars)+1):])
print("string_after:", string_after)

reference_path = Path(first_cutsfile)
print("reference_path", reference_path)
reference_stem = reference_path.stem
print("reference_stem", reference_stem)

where_ref_begins = reference_stem.find(string_before)
print("where_ref_begins", where_ref_begins)

series_beforestring = reference_stem[:where_ref_begins]+string_before
print("series_beforestring",series_beforestring)

where_ref_ends = reference_stem.find(string_after)
print("where_ref_ends", where_ref_ends)

series_afterstring = reference_stem[where_ref_ends:]
print("series_afterstring",series_afterstring)

provided_number = reference_stem[(where_ref_begins+len(string_before)):where_ref_ends]
print("provided_number", provided_number)

all_gap_lists = {}

n = 1
while n <= int(provided_number):
    current_inputfile = 'input/'+series_beforestring+str(n)+series_afterstring+'.csv'
    print("processing:", current_inputfile)
    gaplist = comparesegments_fromTMM.main(current_inputfile, length_in_seconds)
    listname = str(n)+'f'
    all_gap_lists[listname] = gaplist
    n = n + 1

# quit()
# first_cutsfile = '/Users/artacho/Documents/pythonsandbox/SALTA/comparesegments/input/Damiansolo_piped_trs/cutsf.csv'
# comparesegments_fromTMM.main(first_cutsfile, length_in_seconds)
print("series finished!")

# horizontal.main('dictionary', all_gap_lists)

# print(all_gap_lists)
