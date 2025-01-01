# Computational Thinking & Problem Solving Basics

A 31-lesson path for first- and second-year B.Tech students, from decomposition to a capstone.

## Structure
Each `Day-XX/` folder contains:
- `README.md`: concept notes, logic, formulas and library examples
- `solution.py`: commented script with sample output in comments
- `metadata.json`: topic, curriculum date and suggested commit messages

## Curriculum
| Day | Topic |
|---|---|
| 01 | [Four Pillars of Computational Thinking](Day-01/README.md) |
| 02 | [Translating Real-World Problems into Flowcharts & Pseudocode](Day-02/README.md) |
| 03 | [Number Systems, Base Conversions & Bitwise Basics](Day-03/README.md) |
| 04 | [Dry-Run Tracing Tables & Loop Invariants](Day-04/README.md) |
| 05 | [Conditional Logic, Guard Clauses & Truth Table Simplification](Day-05/README.md) |
| 06 | [Iterative Patterns: Accumulators, Counters, Flags & Sentinels](Day-06/README.md) |
| 07 | [Mathematical Problem Solving: GCD, LCM, Sieve of Eratosthenes](Day-07/README.md) |
| 08 | [String Manipulation, Palindromes & Frequency Counting](Day-08/README.md) |
| 09 | [1D Arrays & Prefix Sum Technique for Range Queries](Day-09/README.md) |
| 10 | [Two-Pointer Technique: Pair Sum, Reversal & Partitioning](Day-10/README.md) |
| 11 | [Sliding Window Basics: Fixed & Variable Window Subarray Sums](Day-11/README.md) |
| 12 | [2D Matrices: Grid Traversal, Transpose & Spiral Walk](Day-12/README.md) |
| 13 | [Linear Search & Binary Search Intuition](Day-13/README.md) |
| 14 | [Elementary Sorting: Bubble, Selection & Insertion Sort](Day-14/README.md) |
| 15 | [Divide & Conquer: Merge Sort & Quick Sort](Day-15/README.md) |
| 16 | [Recursion Fundamentals: Base Cases, Call Stack & Tree Tracing](Day-16/README.md) |
| 17 | [Backtracking Intuition: Generating Subsets & Permutations](Day-17/README.md) |
| 18 | [Hashing, Dictionaries & Sets for O(1) Average Lookup](Day-18/README.md) |
| 19 | [Stacks: LIFO, Balanced Parentheses & Postfix Evaluation](Day-19/README.md) |
| 20 | [Queues & Deques: FIFO Task Scheduling](Day-20/README.md) |
| 21 | [Linked Lists: Singly Linked Node Traversal & Insertion](Day-21/README.md) |
| 22 | [Trees & Binary Search Trees: Traversals](Day-22/README.md) |
| 23 | [Priority Queues & Heaps: Top-K Elements](Day-23/README.md) |
| 24 | [Graph Representation: Adjacency Lists, Matrices, BFS & DFS](Day-24/README.md) |
| 25 | [Greedy Thinking: Coin Change & Activity Selection](Day-25/README.md) |
| 26 | [Memoization & Tabulation: Intro to Dynamic Programming](Day-26/README.md) |
| 27 | [Modular Code Design, Functions & Edge-Case Testing](Day-27/README.md) |
| 28 | [Intro to Big-O Time & Space Complexity Estimation](Day-28/README.md) |
| 29 | [Mini-Project 1: Student Gradebook & GPA Analyzer CLI](Day-29/README.md) |
| 30 | [Mini-Project 2: Campus Library Book Search & Checkout Simulator](Day-30/README.md) |
| 31 | [Capstone: Maze Pathfinding & Expense Splitter Suite](Day-31/README.md) |

## Usage
Requires Python 3.9 or newer. No third-party packages.

```bash
python Day-01/solution.py
python Day-29/solution.py --menu
```

The sample outputs in comments were worked out by hand. The code has not been executed or tested, so run each script and compare.

## Publishing to GitHub
```bash
python commit_pipeline.py
```
The script commits the files with the current date and time, then asks before pushing.

## A Note on Dates
The January 2025 dates in the metadata files are curriculum slot labels. They do not record when the material was written or committed.

## Study Tip
Read the notes, predict each output on paper, run the script, then try the practice question.
