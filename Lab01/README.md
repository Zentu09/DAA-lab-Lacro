# DAA-lab-Lacro
Art Louie R. Lacro
I hope that in this subject I will learn many techniques to sort, find and manage different types of data using algorithms.

# 4.1 Test it. Run find_max_v1 on each input and record the result. Then write the correct answer. 
Test Input                             find_max_v1 returns    Correct answer       Pass?
1. Normal [4, 9, 2, 7]                  9                           9               y
2. Negatives [-5, -2, -9]               0                          -2               n   
3. One item [5]                         5                           5               y
4. All the same [3, 3, 3]               3                           3               y
5. Sorted backwards [4, 3, 2, 1]        4                           4               y
6. Empty list []                        0                           0               y


# 4.2 Explain the bug. Which test failed, and why?
The Negatives one failed. I think one of the reason why it failed is because there is a global value for max_val. Since the list is full of negative all comparison will return 0.

# 5.3 Count the checks in the worst case. For each n, build a sorted list with A = list(range(n)) and search for key = n, which is not in the list. This forces the most checks.

n	            Linear	      Binary     Linear ÷ binary
10	            10	            4           2.5
100         	100	            7           14.29
1,000	        1,000	        10          100
10,000	        10,000	        14          714.29
100,000	        100,000	        17          5,882.35
1,000,000	    1,000,000	    20          50,000


# 5.4 Questions
1. When n becomes 10 times bigger, what happens to the linear search count? What about binary
search?
    Linear search becomes directly proportional to the n size while binary search only adds 3 or 4 steps every 10x.

2. In the lecture, we said binary search needs about 20 checks for 1,000,000 names. Does your table
agree?
    Yes

3. Binary search is much faster. Why can't we always use it?
    I tested earlier that if the n size is around 10 and you are looking for the first index, its much longer than linear search. Even though its much faster you must consider your list size to determine what type of search you must use to minimize steps.

# Part 6. Time it: steps vs. seconds
                            Run 1       Run 3       Run 3
Linear search time (s)      0.035075s   0.034214s   0.034341s
Binary search time (s)      0.000012s   0.000009s   0.000010s

# 6.1 Questions
1. Run it 3 times. Are the times exactly the same each run? Why or why not?
    No, it's because binary search takes fewer steps

2. Compare your times with a classmate's. Are they the same? What does this tell you about using a
stopwatch to compare algorithms?

# Part 7. AI code review

1. Read it: can I explain every line?                   Yes
2. Check the properties: is every step clear? Does      Yes and Yes
it always stop?
3. Try the edge cases from Part 4: which pass,          The empty list didn't pass
which fail?
4. Count the steps: about how many comparisons          In the code there is no step counter
for n items?

Did the AI's code have any problems? If it used Python's built-in max(), explain what it does with an
empty list.

    The AI's code had some missing steps and raised some errors on a empty list. When using Python's built in max(), It raised an Value Error when there is an empty list


# Reflection
1. Which part of today's lab was the hardest? What did you do when you got stuck?
    Binary search was the hardest because I had to write the code on paper first to understand how it works. I reviewed each step until I got it.

2. In your own words, why do we count steps instead of only timing our programs?
    We count steps to understand how efficient a program is, regardless of how fast the computer runs it.