# Task 1: Comparison of randomized and deterministic QuickSort

This project implements and compares two variants of the QuickSort sorting algorithm:

- **Randomized QuickSort** — the pivot element is chosen randomly.
- **Deterministic QuickSort** — the pivot element is chosen deterministically (middle element).

---

## Project Description

The goal is to evaluate and compare the average runtime performance of both algorithms on arrays of different sizes filled with random integers.


## Implemented Features

- Two sorting functions:
  - `randomized_quick_sort(arr)` — pivot randomly selected.
  - `deterministic_quick_sort(arr)` — pivot is the middle element.
- Generation of test arrays with sizes: 10,000; 50,000; 100,000; 500,000 elements.
- Measurement of average execution time over 5 runs for each algorithm and array size.
- Tabular display of results.
- Graphical comparison using matplotlib with labeled axes and legend.
- Brief performance analysis printed in the console.

## How to Run

1. Make sure you have Python 3.x installed.

2. Install required dependencies and run:

```bash
pip install matplotlib
python python quick_sort.py
```

## Result

![Logistics Network Graph](results/quick_sort.jpg)

---

