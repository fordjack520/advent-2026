# Advent of Code 2026

Shoutout to [Eric Wastl](https://was.tl) for putting this together.

This is my first time doing AoC, and it comes halfway through my SWE-adjacent
Master's program. It's Dead Week/RRR Week/Not-Restful-At-All-With-Final-Projects
Week right now, and I only remembered this was happening on Day 6, so I'm a bit
behind the 8-ball. Trying to do two a day.

Because each problem has test cases on the website (much appreciated, btw), I'm
building out the test cases before I do the work. Trying to keep it as minimal
Python as possible, but if it involves data or statistics, I'll probably just
use NumPy.

If I get the time, I'd really like to go back and do these in C++ or even Rust
to use this as an opportunity to use a bit less Python. It's just really easy to
do in Python, though.

## Main Goal

You can probably tell by the implementations that are here already, but I'm not
going for best time complexity or anything. I'm mostly just trying to think of
**interesting approaches** and implement them as quickly as possible, so it's more
of a **problem solving exercise** than a true algorithmic design exercise for me
(though I'm sure my DSA instructor would be gutted to hear that).

## Day 1: Most Common IDs

Just used NumPy for this one. Count up the unique occurrences of each ID,
argsort (either ascending or descending), grab top three indices from argsorted
and slice ID array with it. Super boring implementation.

| Part | Final Answer |
|:----:|:------------:|
| 1 (prod of top 3) | 206750750 |
| 2 (prod of bottom 3) | 25145320 |

Gonna go back and clean what I have up a bit; probably make a `__main__`
statement like I ended up doing for the rest of them.

> UPDATE: No I'm not. I just made more arrays to show the top 3 and bottom 3 at
> once instead of changing the sign inside `argsort`. It really is just a boring
> implementation.

## Day 2: Distance from Waypoint Sequences

This, on the other hand, I thought was a pretty interesting approach. I do all
the hard work up front by creating a map of maps to lookup the distance from any
starting point to any ending point, then just iterate over the characters in the
waypoint string. That way, since number of states $S$ is significantly smaller
than number of moves $N$, the upfront cost is $O(S^2)$ to build the map, then
the core iteration is $O(N)$, and the overall complexity is linear with number
of moves.

| Part | Final Answer |
|:----:|:------------:|
| 1 (distance as written) | 3527 |
| 2 (distance after transform) | 5851 |

I had to think through the construction of the pattern map a bit; it starts by
assuming you loop around (so the end "coordinate" becomes `LOC[end] + N_STATES`,
i.e. 'r' $=0\to6$), subtracts the beginning coordinate, then mods out the extra
loop, since the most you can move at any given time is `N_STATES` units. I got
lazy when it came to the full loop case, so it's just an if statement; if start
equals end, the distance is `N_STATES`.

Originally had the states in a list of strings (`['r', 'o', 'y', 'g', 'b',
'v']`), but I flipped it around into a dict to do lookups of distances a little
easier. What I *should* have done is make the dict dynamically from a sequence
of characters; that would have helped avoid the calls to `LOC.keys()`. That's a
constant time method anyway, but the vibes are just a little off.

Honestly, I might just go back and fix that. It's bothering me now that I think
about it. We hate hardcoding in this house.

> UPDATE: Did this. Just made the sequence a string (`'roygbv'`) and replaced
> all calls to `LOC.keys()` with `SEQ` as an iterable. Made the `LOC` dict with
> dict comprehension instead of hardcoding it like a loser. Vibes are a bit more
> back.

Then the transformation of the sequence is just sorting in reverse waypoint
order; the most you can move at any given time is `N_STATES` units, so you'll
move the most if you just do full loops repeatedly. Then you move `N_STATES - 1`
units by going to the second-farthest point, so it's blocks of full loops broken
up by almost full loops. Didn't want to reinvent the wheel on the sort, so just
defined a custom lambda for `sorted` and let that do its thing.

## Day 3: Count Squares in Map



## Day 4: Print Barcodes with Minimal Instructions



## Day 5: Microwave with Three or Fewer Button Presses



## Day 6: Exact Middle of Lighting Grid

