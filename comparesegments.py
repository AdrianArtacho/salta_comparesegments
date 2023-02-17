import easygui
import pandas as pd
import os
import faulthandler


faulthandler.enable()

# Dialog to choose cutsf.csv
import gui_cuts
path_cutsf = gui_cuts.main('')
if path_cutsf == None:
    path_cutsf = True
    #default value if the dialog is closed prematurely
print("Cutsf file chosen:", path_cutsf)

df1 = pd.read_csv(path_cutsf)
# print(df1)

path_cutsb = easygui.fileopenbox()
print("Cutsb file chosen:", path_cutsb)

df2 = pd.read_csv(path_cutsb)
# print(df2)

frames = [df1, df2]

combined = pd.concat(frames)
print("combined:", combined)
values_list = combined.columns.values.tolist()
print("listed values:", values_list.sort())
# print(type(values_list))


