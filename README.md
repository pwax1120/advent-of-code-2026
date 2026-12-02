# Advent of Code 2026


## Day 1

### [Problem Description](https://adventofcode.com/2026/day/1)

### Part 1 Approach

I used a standard parsing setup to open the file, clean the line, and then add the characters to a string. Then I converted the string to an integer and appended it to a list. I then passed this list to **countFrequencies** which converted the list to a dictionary tracking frequencies. I used **nLargest**, passing n = 3, to aquire the three largest values, and then used **listProduct** to multiply the list together to find the answer.

### Part 2 Approach

The only difference from Part 1 was to write the wrapper function **nSmallest**, and then use it instead to solve the problem. 