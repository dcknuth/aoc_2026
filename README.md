# Advent of Code 2026
Advent of Code 2026! Intend to do both Python and Rust again

## Day 1
### Python
First pass of day one complete
### Rust
Needed to update my Rust version and then stop the terminal from automatically running R (don't know how that happened). Rust version is done, but didn't do any optimization. Just got this year started and running in debug

## Day 2
### Python
Brute force for part one and then a count and formula for part two
### Rust
Seemed like pretty good approaches for Python, so just copied for Rust. Release version was 10.4 micro seconds for part one and 15.9 for part two, so that seems fine. Not doing any optimization

## Day 3
### Python
This one got a bit more challenging. Used the fact that any squares would have two points in the same row. Had an idea for how to handle rotation, but it took some time to get it to work correctly. Felt kinda brute force and part two took about five seconds to run
### Rust
TODO

## Day 4
### Python
#### Part 1
Looks like brute force might work, especially if we short-cut a couple things, as eight question marks is the worst case. Yes, that works for part one in about 3 seconds
#### Part 2
Predictably, it does not work for part two. Let's try working from the longest backward with a custom comparison. No, how about forward with a custom compare. Yes, takes about 0.16 seconds
### Rust
TODO

## Day 5
### Python
#### Part 1
This part can be brut forced without too much code. 0.0004733 seconds
#### Part 2
This part cannot be brut forced, as predicted, with only a bit of variation in the problem from what I expected. I tried a brute force that would finish in two hours and it did't work. I then tried saving new display states and trying new button presses only on those and that worked (after an incorrect implementation). It was reasonably fast with a time of 0.0211638 seconds
### Rust
TODO

## Day 6
### Python
#### Part 1
I used NetworkX and found corners, then the midpoints then the center. It took some time to get coded up, but the idea worked in about 0.009 seconds of runtime
#### Part 2
I pushed all the nodes into a 2D matrix which again took some coding. Then I assumed relative position checks would work with edge lengths of 1 as there were test points outside my minimal matrix. Then I used NumPy to do the flips and rotations and there was a constant x and y offset, so this also worked. It took a bunch of code, but ran in 0.1 seconds. Didn't optimize
### Rust
TODO

## Day 7
### Python
#### Part 1
There is a bit of code, but was straightforward
#### Part 2
Didn't work with just part one's code. Needed to recognize that things need to be found that don't start the line. Even then, it didn't work. Then noted some nodes seem equivalent. I keep adding ways to resolve and get equivalents, but still in progress
### Rust
TODO

## Day 8
### Python
#### Part 1
Brute force works and coding is pretty quick. Ran in about one millisecond
#### Part 2
Brute force melts down, so I looked for a repeating sequence. That failed, so I guess I need a number theory or position tracking method. After a few hours, I was getting nowhere, so I asked a limited question of an LLM to get a formula based on the position/index. With some testing and minor updates, that worked and ran in about 1.5 ms
### Rust
TODO
