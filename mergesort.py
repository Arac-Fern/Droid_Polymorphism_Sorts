"""Merge sort Module"""

# Aracely F
# CIS 226
# Oct. 26, 2026


class MergeSort:
    """Class for merge sort"""

    def price_sort(self, sortable):
        """Sort list by price"""

        length = len(sortable)
        for i in range(length):
            # Loop from 0 to length of list -1 (highest number)
            for j in range(length):
                # Now have two different indexes into spots in the sortable
                # If the thing in the j spot is greater than the thing in the i spot,
                # we want to swap the elements.
                if sortable[i].total_cost < sortable[j].total_cost:
                    # Store the j item in a temp swap var
                    temp = sortable[j]
                    # Move the i item to the j spot
                    sortable[j] = sortable[i]
                    # Move the temp to the 1 sport now that its contents have been moved
                    sortable[i] = temp
