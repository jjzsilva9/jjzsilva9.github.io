---
layout: page
title: roulette predictor
description: Predicting where a roulette ball lands from video with a 3D CNN (Python/PyTorch)
img: assets/img/projects/roulette_wheel.jpg
importance: 6
category: ml
---

<p>
<a href="https://github.com/jjzsilva9/roulette-predictor">Code</a> ·
<a href="https://github.com/jjzsilva9/roulette-predictor/blob/main/Predicting-Roulette.pdf">Slides (PDF)</a>
</p>

Given a short clip of the ball spinning around the wheel, a 3D CNN outputs a probability distribution over the 37 pockets.

## Motivation

Roulette has been beaten before, always by modelling the physics: Thorp and Shannon's wearable computer (1961), Small and Tse's deterministic-chaos model (2012), and Kanhirun et al.'s image processing with a neural network (2008). All three hand-engineer physical parameters such as velocity, tilt and deceleration. The question here is different: **can a video model skip the physics and learn the relevant dynamics end-to-end?**

## Approach

- **Model:** `r3d_18` pretrained on Kinetics-400, chosen because it already encodes motion features, with a small classification head over the 37 pockets. The backbone is frozen except its last block, which is fine-tuned at a lower learning rate.
- **Input:** the first 16 frames of each clip, resized to 112×112.
- **Data:** [RouletteVision](https://huggingface.co/datasets/mp-coder/RouletteVision-Dataset), 1,703 spin videos with manually labelled landing pockets, using weighted sampling for class balance.

## Results

On a European wheel, a top-1 bet breaks even at 2.78% accuracy (random guessing gets 2.70%), and betting on the top 5 breaks even at 13.89%. On the held-out set, the best run reached:

| Strategy              | Test accuracy | Player edge |
| --------------------- | ------------- | ----------- |
| Top-1 betting         | 3.12%         | +12.0%      |
| Top-5 equal betting   | 14.84%        | +6.8%       |
| Top-5 proportional    | —             | +8.4%       |

These edges are small, measured on a test set of about 256 videos, and not stable across runs: the variance between runs is comparable to the effect. All the videos also come from a single wheel, so whether the model transfers to another table is untested.

Dataset and upstream OpenCV analysis code by [mpcodingdev/RouletteVision](https://github.com/mpcodingdev/RouletteVision). For research and educational purposes only.
