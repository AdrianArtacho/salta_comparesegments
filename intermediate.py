import sys
import pandas as pd

def main(frames, values, splitting_stem):
    print("splitting_stem:", splitting_stem)
    splitted_stem = splitting_stem.split("_")
    print("splitted_stem:", splitted_stem)
    relevant_stem = splitted_stem[: -1]
    print("relevant_stem:", relevant_stem)
    # print("type:", type(relevant_stem))
    # derived_stem = relevant_stem.append("lolailo")
    # print("derived_stem:", derived_stem)

    # quit()

    rebuilt_string = "_".join(relevant_stem)
    derived_path = "inter/" + rebuilt_string + "_inter.csv"
    print("derived_string:", derived_path)

    # quit()

    
    data = {'BinaryValues': values}
    df = pd.DataFrame(data)
    print("Here are the combined values (per frame):")
    print(df.head(5))
    # df.to_csv(index=False)
    df.to_csv(derived_path)
    

if __name__ == '__main__':
    main(sys.argv)