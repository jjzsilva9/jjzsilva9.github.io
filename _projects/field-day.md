---
layout: page
title: Field Day
description: A year-round daily coding puzzle that stretches into new areas of computer science
img: assets/img/projects/field_day.jpg
importance: 7
category: web
---

<p><a href="https://jjzsilva9.github.io/field-day/">Play it</a> · <a href="https://github.com/jjzsilva9/field-day">Code</a></p>

This year I did Advent of Code for the first time, and I did it entirely without AI. I'd missed the joy of working through a problem myself, and when December ended I wanted to keep that going: something I could do every day, that would also push me beyond classic algorithm puzzles into other areas of computer science, like signal processing, image analysis, machine learning and optimisation.

Field Day is the result: one new puzzle every day of 2027. The puzzles follow a year-long expedition up Mount Halden, from the village of Hollin to the summit, along the trail of a surveyor who went up alone and never came back. Each day someone in the party brings you a problem, and each one falls into a different field of computer science.

<img src="/assets/img/projects/field_day_puzzle.jpg" alt="A Field Day puzzle page" style="width: 100%; margin-bottom: 1rem;">

- **Two parts per day.** Both share one input. Part 2 changes the question, so you often have to rethink your approach.
- **A climb as you solve.** Every star takes the expedition 50 m higher, from the meadows through the forest, crags and snowfields to the summit, alongside a daily streak and stats.

<img src="/assets/img/projects/field_day_stats.jpg" alt="The Field Day stats page" style="width: 100%; margin-bottom: 1rem;">

## How it was built

I also used Field Day to try out AI-assisted development end to end. I defined the concept and the rules of the game, developed the visual style, set the principles the puzzles follow (story first, readable by anyone, solvable without AI), made the hosting and release decisions, and steered the work through review and feedback. Claude Code wrote the implementation and the puzzles, along with an automated check of every answer against an independent solver.
