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

# Task 2: Scheduling classes using a greedy algorithm

This project implements a greedy algorithm to assign teachers to subjects in order to cover all subjects with a minimal number of teachers.


## Problem Description

Given a set of subjects and a list of teachers with the subjects they can teach, the goal is to create a schedule that:

- Covers all subjects.
- Minimizes the number of teachers assigned.
- Assigns teachers based on who covers the most uncovered subjects at each step.
- Breaks ties by selecting the youngest teacher.


## Implementation Details

- The program defines a `Teacher` class with attributes:
  - `first_name`
  - `last_name`
  - `age`
  - `email`
  - `can_teach_subjects` (set of subjects the teacher can teach)
  - `assigned_subjects` (set of subjects assigned in the final schedule)

- The main function `create_schedule(subjects, teachers)` applies a greedy set cover heuristic:
  - Iteratively selects the teacher who covers the most uncovered subjects.
  - In case of ties, selects the youngest teacher.
  - Assigns subjects and removes them from the uncovered set.
  - Returns a list of selected teachers with assigned subjects, or `None` if coverage is impossible.


## How to Run

```bash
python greedy_algorithm.py
```

## Result

![Logistics Network Graph](results/greedy_algorithm.jpg)