# Advent of Code 2026

![Advent of Code Progress!](graphics/progress.svg)

## Day 1

### [Problem Description](https://adventofcode.com/2026/day/1)

### Part 1 Approach

I used a standard parsing setup to open the file, clean the line, and then add the characters to a string. Then I converted the string to an integer and appended it to a list. I then passed this list to **countFrequencies** which converted the list to a dictionary tracking frequencies. I used **nLargest**, passing n = 3, to aquire the three largest values, and then used **listProduct** to multiply the list together to find the answer.

### Part 2 Approach

The only difference from Part 1 was to write the wrapper function **nSmallest**, and then use it instead to solve the problem. 

## Day 2

### [Problem Description](https://adventofcode.com/2026/day/2)
### Part 1 Approach

To solve this problem I treated each instance of "roygbv" as it's own subsequence of the string. I assigned each waypoint, with a standard value describing how far it was from it's subsequences start. Then I considered three cases:

- Case 1: The current waypoint is the same as the desired next waypoint
- Case 2: The current waypoint comes before the desired waypoint in the pattern
- Case 3: The current waypoint comes after the desired waypoint in the pattern

To handle each of these cases I wrote the **simulate** function that treats each differently:

- Case 1: *curState* stays the same, the distance increments by 6, and the loop continues
- Case 2: the distance is incremented by the distance between the two waypoints, and *curState* is set equal to the desired waypoint
- Case 3: the distance is incremented by the distance between *curState* and the end of the loop. The case is then treated like case 2, but with *curState* as "r".

The simulate function outputs the distance that is travelled. 
### Part 2 Approach

We start on a red waypoint, so the red's should go first, then the next furthest jump is from red to violet, following this pattern the order should go: r->v->b->g->y->o. Then once the order has been established, I took the count of the input, and setup a custom list with the correct count lengths for each waypoint and the correct transitions. Once this custom list was created I ran it through the same simulation function from part 1 to get the output. 

## Day 5
### [Problem Description](https://adventofcode.com/2026/day/5)
### Part 1 Approach
I used BFS to get all possible combinations of the helper functions that represented a button press. Once I got all the possible combinations, I summed the set to get the output. 
## Day 9

### [Problem Description](https://adventofcode.com/2026/day/9)
### Part 1 Approach

I used helper functions to first import and pad the graph, then I calculated the number of open spaces, and required spaces around each index. Then if two required spaces were adjacent, I forced the index to be the correct piping, additionally if the sum of required spaces and open spaces equaled two, I also forced the index to be the correct piping. I iterated through the padded graph in a while loop, until this stopped updating the array. Once I had the sovled array, I used the equation for position factor and the type of each index to find the time required to print the board. 