# script to plot all spectra from the BRUKER ULTRAFLEXTREME MS device
# by: Kai Ruth; mail: contact@kairuth.ch

# imports
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import os
import sys
import json
import time
from scipy.signal import find_peaks as fp
from tqdm import tqdm

# !!! enter your directory here !!! -else the terminal will prompt you!
directory = "/Users/dummy/Desktop/folder_with_spectra_only"
def Greet_User():
    print("Hello fellow chemist! This is a free mass spec visualizer :)\n"\
        "If you enjoyed it or have suggestions, please feel free give me some "\
         "feedback via mail: \ncontact@kairuth.ch")
    time.sleep(5)
    print("LOADING AWESOME MASS SPECTRA ...")
    total_iterations = 100
    progress_bar = tqdm(total=total_iterations, unit='iteration')
    for i in range(total_iterations):
        # Do some work
        time.sleep(0.02)

        # Update the progress bar
        progress_bar.update(1)

    # Close the progress bar
    progress_bar.close()
    time.sleep(2)
Greet_User()
if (directory == "/Users/dummy/Desktop/folder_with_spectra_only"):
    directory = input("Please enter your directory as absolute path:\n")
figure_path = f'{os.path.dirname(directory)}/figures'
if not os.path.exists(figure_path):
    os.makedirs(figure_path)
    print(f"Folder '{figure_path}' created.")
peak_lists_path = f'{os.path.dirname(directory)}/peak_lists'
if not os.path.exists(peak_lists_path):
    os.makedirs(peak_lists_path)
    print(f"Folder '{peak_lists_path}' created.")
mpl.rcParams['savefig.dpi'] = 350  # Set the default resolution to 350 DPI

detection_threshold = 0.03
min_distance = 1
def plot_spectra_with_peaks():
    global detection_threshold, min_distance, directory # Declare variables as global
    global directory
    for subset in all_names:
        satisfied=False
        while (satisfied==False):
            data = data_sets[subset]
            # print(f'Now printing file: {subset}:\n{data_sets[subset]}')
            plt.plot(data[:, 0], (data[:, 1] / np.max(data[:, 1]))*100)
            # scaling factor k the ratio of (m/z) : (#indices)
            k = max(data[:, 0]) / len(data[:, 0])
            peak_ind, peak_height = fp(data[:, 1], height=float(detection_threshold)*max(data[:, 1]), distance=np.floor(float(min_distance)/k))
            plt.plot(data[peak_ind, 0], ((data[peak_ind, 1])/np.max(data[:, 1]))*100, "x")
            # vertical shift of labels
            with open(f'{os.path.dirname(directory)}/peak_lists/{subset}.txt', 'w') as f:
                # f.write((data[peak_ind, 0]).tolist())
                f.write(' '.join(str(x) for x in data[peak_ind, 0]))
            y_shift = 0
            for peak_label in peak_ind:
                plt.text(data[peak_label, 0], ((( (data[peak_label, 1])/np.max(data[:, 1]) )*100)+y_shift), f'{np.round(data[peak_label, 0], 2)}', fontsize=10)
            plt.title(subset)
            plt.xlabel("m/z")
            plt.ylabel("counts")
            plt.grid()
            plt.show(block=False)
            detection_threshold, min_distance, satisfied = user_feedback(subset)
def user_feedback(subset):
    print("Do you like the parameters? (y/n)")
    answer = input()
    if (answer == "y"):
        global directory
        print("Great, the plot will be saved to the set location!")
        # satisfied=True
        plt.savefig(f'{os.path.dirname(directory)}/figures/{subset}.png', dpi=350)
        plt.close()
        return 0.03, 1, True
    elif (answer=='q'):
        sys.exit()
    else:
        print("Okay, let's change the parameters!"\
            "\nPlease enter a new value for the detection as a percentage of"\
            "the max. height!")
        detection_threshold = input("Enter a number between 0 and 1\n")
        if (detection_threshold == 'q'):
            sys.exit()
        print("Okay, let's change the parameters!"\
            "\nEnter horizontal distance!")
        min_distance = input("Enter the number of indices that the values"\
            "need to be apart at least to be detected as separate peaks!\n")
        if (min_distance=='q'):
            sys.exit()
        plt.close()
        return detection_threshold, min_distance, False
# read in all the files
data_sets = {}  # Initialize an empty dictionary to store the data sets
all_names = []
# Loop through all files in the directory
for filename in os.listdir(directory):
    filepath = os.path.join(directory, filename)
    if os.path.isfile(filepath):  # Check if it's a file (not a subdirectory)
        print("File:", filename)
        data = np.loadtxt(filepath)  # Load the data from the file
        data_set_name = filename.split('.')[0]  # Extract the data set name from the filename
        data_sets[data_set_name] = data  # Store the data in the dictionary with the corresponding key
        all_names.append(data_set_name)
        print('---')
plot_spectra_with_peaks()
print("SUCCESS! All set and done. See you again next time! :)")

