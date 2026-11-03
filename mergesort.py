"""Merge sort Module"""

# Aracely F
# CIS 226
# Oct. 26, 2026


class MergeSort:
    """Class for merge sort"""

    def __init__(self):
        """Constructor"""
        self._aux = []

    def sort(self, iterable):
        """Main entry to merge sort"""
        self._aux = [None for i in range(len(iterable))]
        self._sort(iterable, 0, len(iterable) - 1)

    def _sort(self, iterable, lo, hi):
        """Divide iterable then sort the parts"""
        # Base case
        if hi <= lo:
            return
        # Avoids rounding down when it should round up
        mid = lo + int((hi - lo) / 2)
        # Recursive calls to further divide
        self._sort(iterable, lo, mid)
        self._sort(iterable, mid + 1, hi)
        # Sort and merge the parts
        self._merge(iterable, lo, mid, hi)

    def _merge(self, iterable, lo, mid, hi):  # FIXME!!!
        """Merge parts in sorted order"""
        for k in range(lo, hi + 1):
            self._aux[k] = iterable[k]

        i = lo
        j = hi
        for k in range(lo, hi + 1):
            if i > mid:
                iterable[k] = self._aux[j]
                j += 1
            elif j > mid:
                iterable[k] = self._aux[i]
                i += 1
