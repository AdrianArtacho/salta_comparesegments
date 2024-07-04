import matplotlib.pyplot as plt

def plot_segment_with_points(highest_frame, df1_list, df2_list,
                             saveimage=True,
                             filepath='JSON/image',
                             graph_title='Segment with Points',
                             time_length=''):
    # Creating the plot
    fig, ax = plt.subplots()

    # Plotting the segment
    ax.plot([0, highest_frame], [0, 0], color='black', linestyle='-', linewidth=2)

    # Plotting points from df1_list as right pointing triangles and red numbers
    for i, point in enumerate(df1_list):
        ax.scatter(point, 0, color='red', marker='>', zorder=3)
        ax.text(point, 0.007, str(point), ha='center', va='bottom', color='red')

    # Plotting points from df2_list as left-looking triangles and blue numbers
    for i, point in enumerate(df2_list):
        ax.scatter(point, 0, color='blue', marker='<', zorder=3)
        ax.text(point, -0.007, str(point), ha='center', va='top', color='blue')

    # Setting the x-axis limits
    ax.set_xlim([0, highest_frame])

    # Removing y-axis
    ax.yaxis.set_visible(False)

    # Removing legend
    # ax.legend().remove()

    # Adding labels
    ax.set_xlabel('Segment')
    ax.set_title(graph_title)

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
    plot_segment_with_points(highest_frame, df1_list, df2_list)