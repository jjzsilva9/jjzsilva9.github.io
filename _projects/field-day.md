---
layout: page
title: Field Day
description: A daily coding puzzle site for 2027, built end to end by directing Claude Code
img: assets/img/projects/field_day.jpg
importance: 7
category: web
---

<p><a href="https://jjzsilva9.github.io/field-day/">Play it</a> · <a href="https://github.com/jjzsilva9/field-day">Code</a></p>

I love the habit of a daily coding puzzle, but most puzzle sites only run for a month and stick to classic algorithm problems. I wanted something that runs all year and nudges me into areas I use less often, like signal processing, image analysis, machine learning and optimisation.

Field Day is the result: one new puzzle every day of 2027. Each puzzle is a short story set at a remote island research station, and it never says what kind of problem it is. Working out which toolkit cracks it is part of the challenge. You copy your input, solve it on your own machine in any language, and paste the answer back. Nothing runs on the site.

<img src="/assets/img/projects/field_day_puzzle.jpg" alt="A Field Day puzzle page" style="width: 100%; margin-bottom: 1rem;">

- **Two parts per day.** Both share one input. Part 2 changes the question, so you adapt your code rather than your data, and a slow approach often stops being good enough.
- **Hints that don't give it away.** Each part has a folded-away hint that suggests a way of looking at the problem without naming a library or function.
- **Real-looking images.** Vision puzzles use procedurally generated, photo-like images rather than noise.
- **A climb as you solve.** Every star takes your expedition 50 m higher through meadows, forest, crags and snowfields, alongside a daily streak and stats.
- **No server.** It is a static site on GitHub Pages. Progress lives in your browser, or optionally in a private gist on your own GitHub account.

<img src="/assets/img/projects/field_day_stats.jpg" alt="The Field Day stats page" style="width: 100%; margin-bottom: 1rem;">

## How it was built

This project was also an experiment in a different way of building software. I wrote almost none of the code myself. Instead I built Field Day by directing Claude Code: I set the goals, made the design calls (the look, the story, how hints should work, what counts as a good puzzle) and reviewed the results, while Claude wrote the site, the puzzle generators and the test suite that checks every answer against an independent solver.

It was an interesting way to work. It moved my effort from writing code to deciding what to build and judging whether it was right, and it let me get from an idea to a live site in an afternoon.
