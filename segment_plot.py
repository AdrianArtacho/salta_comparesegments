import matplotlib.pyplot as plt

def plot_segment_with_points(highest_frame, df1_list, df2_list,
                             saveimage=True,
                             filepath='JSON/image',
                             graph_title='Segment, with Points',
                             time_length=''):
    # Creating the plot with a custom size (width, height)
    fig, ax1 = plt.subplots(figsize=(10, 1.5))  # Adjust the width and height as needed

    # Plotting the segment
    ax1.plot([0, highest_frame], [0, 0], color='black', linestyle='-', linewidth=2)

    # Plotting points from df1_list as right pointing triangles and red numbers
    for i, point in enumerate(df1_list):
        ax1.scatter(point, 0, color='red', marker='>', zorder=3)
        ax1.text(point, 0.007, str(point), ha='center', va='bottom', color='red')

    # Plotting points from df2_list as left-looking triangles and blue numbers
    for i, point in enumerate(df2_list):
        ax1.scatter(point, 0, color='blue', marker='<', zorder=3)
        ax1.text(point, -0.007, str(point), ha='center', va='top', color='blue')

    # Setting the x-axis limits
    ax1.set_xlim([0, highest_frame])

    # Removing y-axis
    ax1.yaxis.set_visible(False)

    # Adding labels
    ax1.set_xlabel('Frames [highest frame: '+str(highest_frame)+']')
    ax1.set_title(graph_title)

    # Creating a second x-axis for the time in seconds
    ax2 = ax1.twiny()

    # Setting the position of the second x-axis below the first one
    ax2.spines['bottom'].set_position(('outward', 40))

    # Setting the ticks and limits for the second x-axis
    ax2.set_xlim(ax1.get_xlim())
    if time_length:
        ax2.set_xticks(ax1.get_xticks())
        ax2.set_xticklabels([f'{time_length * (x / highest_frame):.2f}' for x in ax1.get_xticks()])
    ax2.set_xlabel('Time (s)'+' [total length : '+str(time_length)+']')

    # Adjusting the layout to add space above the title
    plt.subplots_adjust(top=0.75)

    # Displaying the plot
    plt.grid(True)

    # If filepath is provided, save the plot
    if saveimage:
        plt.savefig(filepath+'.png')
        print(f"Plot saved as {filepath+'.png'}")

    plt.show()

if __name__ == '__main__':
    segment_size = 10
    highest_frame = 15
    df1_list = [2, 4, 6, 8]
    df2_list = [1, 3, 5, 7, 9, 11, 13]
    time_length = 30  # Assuming the total time length is 30 seconds
    plot_segment_with_points(highest_frame, df1_list, df2_list, time_length=time_length)
