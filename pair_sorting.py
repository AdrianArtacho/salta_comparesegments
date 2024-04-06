def main(forward_cuts, backward_cuts, verbose=False):

    print("forward_cuts:", forward_cuts)
    print("backward_cuts:", backward_cuts)
    # exit()

    for_list_reversed = forward_cuts[::-1]
    print(for_list_reversed)
    # exit()

    def pair_cuts(forward_cuts, backward_cuts):
        pairs = []
        lonely_forward_cuts = []
        lonely_backward_cuts = []

        # Iterate through each backward cut
        for backward_cut in backward_cuts:
            print(">b",backward_cut)
            pair_found = False
            for forward_cut in forward_cuts[::-1]:
                print("f<",forward_cut)
                # If a forward cut is found that matches the current backward cut
                if forward_cut <= backward_cut:
                    pairs.append((forward_cut, backward_cut))
                    forward_cuts.remove(forward_cut)  # Remove the paired forward cut
                    pair_found = True
                    break
            
            # If no forward cut was found for the current backward cut
            if not pair_found:
                lonely_backward_cuts.append(backward_cut)

        # Any remaining forward cuts are lonely
        lonely_forward_cuts.extend(forward_cuts)

        return pairs, lonely_forward_cuts, lonely_backward_cuts

    

    pairs, lonely_forward_cuts, lonely_backward_cuts = pair_cuts(forward_cuts, backward_cuts)

    if verbose:
        print("Pairs:",pairs)
        print("Lonely forward cuts  (preliminary):", lonely_forward_cuts)
        print("Lonely backward cuts (preliminary):", lonely_backward_cuts)

    # exit()
    import find_overlaps
    (overlap_forward, 
    overlap_backward, 
    lonely_forward, 
    lonely_backward) = find_overlaps.main(pairs,
                                          lonely_forward_cuts,
                                          lonely_backward_cuts,
                                          verbose=verbose)
    if verbose:
        print("overlap_forward:", overlap_forward)
        print("overlap_backward:", overlap_backward)
        print("lonely_forward:", lonely_forward)
        print("lonely_backward", lonely_backward)

    return pairs, overlap_forward, overlap_backward, lonely_forward, lonely_backward

if __name__ == '__main__':
    # Example lists of forward and backward cuts
    forward_cuts = [685, 868, 1039, 1234, 1595, 1783, 2300]
    backward_cuts = [1276, 2307]
    main(forward_cuts, backward_cuts,
         verbose=True)