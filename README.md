# Compare Segments

Process the different cuts.

---

## Usage

1. Activate venv:
   
   ```shell
   source .venv/bin/activate
   ```

2. run main script:
   
   ```python
   python comparesegments_fromTMM.py
   ```

3. Select `cutsf.csv` file: press ok on the info dialog
   
   - press ok on the info dialog
   - press `TAB` to see all selectable files appear in the dialog
   - click on one

4. You'll be asked to find the original file (`.csv`), in order to count the frames.

5. You will be asked how long the source sequence is, to calculate framerate.

6. A JSON exchange file will be generated.

---

## Batch processing of files

The updated version of the script (`comparesegments_cmd.py`) can distinguish between being called just as a function (*Browsing = True*) in which case it will ask in sequence for the necessary paths and infos, or being called by another script. In this second case, these are the required arguments:

```shell
# Arguments:
[0] <forward_cuts_file> 
[1] <highest_frame> 
[2] <length_seconds> 
[3] <source_framerate>
[4] <framerate_rounded>

# Example:
python comparesegments_cmd.py INPUT/exp5_crop-L_S16_ts_cutsf.csv 4068 136.0 29.91176470588235 30 
```

You may process a bunch of `cutsf.csv` and  `cutsb.csv` by using the `BATCH.py` script:

```shell
python BATCH.py
```

1. Choose a file in the folder that will be parsed for cuts files

2. Browse to the original .csv file, to extract highest frame

3. set the length of the sequence

The resulting .json files will be exported to the `json/` folder!

4. In order to generate the `relnorm` value, you must run the script:

```shell
python feat_relnorm.py
```

5. Select the folder where the json files where just produced, and that's it!

6. Put all the generated files on a folder with the descriptive name

---

## USAGE (old, needs to be fixed)

4. An intermediate `.csv` file will be generated in the folder `inter/`, using the combined, sorted cut values with arbitrary binary values 1/-1.

5. A segment graph will be generated:
   
   ![segments_plot.png](doc/images/compare2_segments_plot.png)

6. Answer the horizontal plot dialog (Y/N). If yes, a horizontal plot will be generated:
   
   ![horizontal_plot](doc/images/compare1_horizontal_plot.png)

---

### Manual data entry

You may use the script `manual_timing.py` to process manually entered segments (stored in the `INPUT/timings/` folder) and generate a horizontal plot.

1. Launch script
   
   ```shell
   python manual_timing.py
   ```

2. Hit `TAB` to view the available files in `INPUT/timings/`

3. Select one, and click enter.

#### Manual data format

Here is an example of a manually entered data file (`.txt`):

```verbatim
0:00 setting up
0:25 music starts
1:09 to the floor
1:18 turn
1:26 sitting 
```

---

## Installation

Create .venv:

```shell
python3 -m venv ./.venv
source .venv/bin/activate
```

Install requirements:

```shell
pip install -r requirements.txt
```

---

### To-Do

- Number of seconds should be automatized!

---

### IndexError

I encounter this new error:

```python
File "/Users/artacho/Work/Dissertation/CODE/salta/comparesegments/json_cuts.py", line 57, in main
    dropped_backwardcuts.append(df2_list[item_list2])
File "/Users/artacho/Work/Dissertation/CODE/salta/comparesegments/json_cuts.py", line 57, in main
    dropped_backwardcuts.append(df2_list[item_list2])
IndexError: list index out of range
```

Fixing it:

> I added a condition, only to process stuff if the ranges exist...
