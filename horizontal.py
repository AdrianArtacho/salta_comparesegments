import pandas as pd
import matplotlib.pyplot as plt
import gui_abstractions.gui_choosefile as gui_choosefile
import sys
# from easygui import *

#--------variables
show_plot = True
save_plot = False
stem_name = 'horizontal_plot'

def main(*args):
    """ ('list'/'dictionary', 
        gaplist,        # Values
        False,          # Show?
        True,           # Save?
        stem_name
    """
    # Value = gui_choosefile.main(["Cutsf/b folder", "input", "f.csv"])
    # print("Value returned:", Value)
    print("args:", args)

    if args[0] == 'list':
        results = {'Series': args[1]}
        show_plot = args[2]
        save_plot = args[3]
        stem_name = args[4]
        # horizontal_warning = args[5]
    elif args[0] == 'dictionary':
        # print("args:", args)
        results = args[1]
        show_plot = args[2]
        save_plot = args[3]
        stem_name = args[4]
        # horizontal_warning = args[5]


    # results = {'Abbey': [16, 56, 4,0, 24, 89]}
    # quit()

    # category_names = ['Labour', 'LD', 'Indep', 'Green', 'Tory']
    # results = {'Abbey': [16, 56, 4,0, 24],
    #         'Albrighton': [0, 0, 32, 0, 68],
    #         'Alveley & Claverley': [0, 25, 0, 0, 75],
    #         'Bagley': [30, 30, 0, 0, 40],
    #         'Battlefield': [34, 0, 0, 9, 57],
    #         'Bayston Hill, Column & Sutton': [53, 4, 3, 7, 33],
    #         'Belle Vue': [43,28,0,5,24]}


    # setup dataframe using the dict provided in the OP
    df = pd.DataFrame(results)
    # df = pd.DataFrame(results, index=category_names)

    # display(df)


    # transpose df from the OP so Party is the in the columns and Ward is the index
    dft = df.T

    # plot
    ax = df.T.plot.barh(stacked=True, figsize=(16, 10))
    ax.get_legend().remove()

    # plt.legend(loc='center left', bbox_to_anchor=(1.0, 0.5))

    # annotations:
    # for c in ax.containers:
        
    #     # format the number of decimal places and replace 0 with an empty string
    #     labels = [f'{w:.0f}' if (w := v.get_width()) > 0 else '' for v in c ]
        
    #     ax.bar_label(c, labels=labels, label_type='center')

    # Hide X and Y axes label marks
    ax.xaxis.set_tick_params(labelbottom=False)
    ax.yaxis.set_tick_params(labelleft=False)

    # Hide X and Y axes tick marks
    ax.set_xticks([])
    ax.set_yticks([])

    # remove everything except the plotted line.
    ax.axis('off')

    if save_plot:
        saveplot_path = 'output/'+stem_name+'_horizont.png'
        plt.savefig(saveplot_path, transparent=True)
        print('horizontal plot saved in:', saveplot_path)
    if show_plot:
        plt.show()

if __name__ == '__main__':
    main(sys.argv)