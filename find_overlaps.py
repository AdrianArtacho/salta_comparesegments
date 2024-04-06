def main(pairs,
         lonely_forward_cuts, 
         lonely_backward_cuts,
         verbose=False):

    def find_overlaps(pairs, lonely_forward_cuts, lonely_backward_cuts):
        overlap_forward = []
        overlap_backward = []
        lonely_forward = []
        lonely_backward = []

        # Initialize a new list to store the first elements of tuples
        first_elements = []

        # Iterate over each tuple in the pairs list
        for pair in pairs:
            first_elements.append(pair[0])  # Append the first element of the tuple

        # Print the list of first elements
        if verbose:
            print("First elements of tuples:", first_elements)

        # Check for lonely backward cuts
        for lonely_back in lonely_backward_cuts:
            if verbose:
                print("lonely_back:", lonely_back)

            # Initialize variables to track the closest eligible number
            closest_number = None
            min_difference = float('inf')

            # Iterate over each element in the first_elements list
            for number in first_elements:
                if number <= lonely_back:
                    difference = lonely_back - number
                    if difference < min_difference:
                        min_difference = difference
                        closest_number = number

            # Check if a eligible number was found
            if closest_number is not None:
                if verbose:
                    print("The closest eligible number equal or lower than", lonely_back, "is:", closest_number)
                overlap_backward.append((closest_number,lonely_back))
            else:
                if verbose:
                    print("No eligible number equal or lower than", lonely_back, "was found.")
                lonely_backward.append(lonely_back)


        # Initialize a new list to store the second elements of tuples
        second_elements = []

        # Iterate over each tuple in the pairs list
        for pair in pairs:
            second_elements.append(pair[1])  # Append the first element of the tuple

        # Print the list of first elements
        if verbose:
            print("Second elements of tuples:", second_elements)

        # Check for lonely forwards cuts
        for lonely_for in lonely_forward_cuts:
            if verbose:
                print("lonely_for:", lonely_for)

            # Initialize variables to track the closest eligible number
            closest_number = None
            min_difference = float('inf')

            # Iterate over each element in the first_elements list
            for number in second_elements:
                if number >= lonely_for:
                    difference = lonely_for - number
                    if difference < min_difference:
                        min_difference = difference
                        closest_number = number

            # Check if a eligible number was found
            if closest_number is not None:
                if verbose:
                    print("The closest eligible number equal or higher than", lonely_for, "is:", closest_number)
                overlap_forward.append((lonely_for, closest_number))
            else:
                if verbose:
                    print("No eligible number equal or higher than", lonely_for, "was found.")
                lonely_forward.append(lonely_for)

        return overlap_forward, overlap_backward, lonely_forward, lonely_backward

    

    overlap_forward, overlap_backward, lonely_forward, lonely_backward = find_overlaps(pairs, lonely_forward_cuts, lonely_backward_cuts)

    return overlap_forward, overlap_backward, lonely_forward, lonely_backward
    # print("Overlap Forward:", overlap_forward)
    # print("Overlap Backward:", overlap_backward)
    # print("Lonely Forward:", lonely_forward)
    # print("Lonely Backward:", lonely_backward)

if __name__ == '__main__':
    # Example lists of pairs and lonely cuts
    pairs = [(198, 204), (767, 796), (869, 978), (1552, 1645)]
    lonely_forward_cuts = [1907, 2291]
    lonely_backward_cuts = [1724]
    main(pairs, lonely_forward_cuts, lonely_backward_cuts,
         verbose=True)