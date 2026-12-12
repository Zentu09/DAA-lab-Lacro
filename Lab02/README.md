# Benchmarking Basics: Watching Big-O Happen

Count steps, measure time, and plot how algorithms grow, to check this week's lecture with real
data.

1. **Timing function** run a function a few times and keeps the fastest time.
2. **Test inputs** lists of different sizes to feed the functions.
3. **Counting operations** counting the steps, which doesn't depend on how fast the computer is.
4. **Doubling test** doubling  and seeing how much the time grows.
5. **Plots** graphs that show the growth.
6. **Duplicate checker showdown** comparing nested loops, an AI-written version, and a set version.
7. **Best, worst, and average case** testing linear search.


# How to run
open the ipynb file from lab 2 and run it in google collab.



# Benchmark report
To evaluate algorithm performance, I tested the functions using a fair timing function, generated test inputs, and operation counters. I ran doubling tests across increasing input sizes and plotted the resulting growth curves to observe how execution time and operation counts scale. Finally, I tested a duplicate-checker showdown and evaluated how performance varies across best, average, and worst-case scenarios.