---
layout: page
title: mountain scene
description: Animated griffins, normal mapping and a day-night cycle in OpenGL (MSc coursework, C++)
img: assets/img/projects/mountain_overview.jpg
importance: 4
category: graphics
---

<p><a href="https://github.com/jjzsilva9/opengl-graphics">Code</a></p>

The individual OpenGL project for CS7GV6, the Computer Graphics module at Trinity College Dublin: a mountainous scene with animated griffins, Blinn-Phong shading with tangent-space normal mapping, and a day-night cycle that drives the lighting, fog and skybox. A GUI allows the scene's parameters to be changed live.

<div style="position: relative; width: 100%; aspect-ratio: 16 / 9; margin-bottom: 1rem;">
  <iframe src="https://www.youtube-nocookie.com/embed/HNvmNoOzFQk" title="Mountain scene demo" style="position: absolute; inset: 0; width: 100%; height: 100%; border: 0;" allowfullscreen loading="lazy"></iframe>
</div>

## Lighting and shading

Directional lighting is calculated in tangent space to support normal mapping, with the TBN matrix built in the vertex shader using the Gram-Schmidt process and a runtime-adjustable normal map intensity. The day-night cycle divides time into night, dawn, day and dusk, smoothly interpolating the light's colour, intensity and position; the time of day also sets the colour of the fog and the skybox hue.

<div class="row">
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/projects/mountain_day_night.jpg" title="day-night cycle" class="img-fluid rounded z-depth-1" %}
    </div>
</div>
<div class="caption">The day-night cycle sets the light, fog and skybox colour.</div>

## Animation, skybox and fog

Nine griffins fly with hierarchical animation: each is built from three models with parent-child relationships, spawned at different positions with varied flight parameters. A cube-mapped skybox is tinted to match the time of day, and fog is computed per fragment in view space, with linear, exponential and exponential-squared modes.

<div class="row">
    <div class="col-sm-6 mt-3 mt-md-0">
        {% include figure.liquid path="assets/img/projects/mountain_griffin.jpg" title="hierarchically animated griffins" class="img-fluid rounded z-depth-1" %}
    </div>
    <div class="col-sm-6 mt-3 mt-md-0">
        {% include figure.liquid path="assets/img/projects/mountain_fog.jpg" title="per-fragment fog" class="img-fluid rounded z-depth-1" %}
    </div>
</div>
<div class="caption">Left: hierarchically animated griffins. Right: per-fragment fog.</div>

## Credits

Models from Sketchfab: [snowy mountain](https://skfb.ly/oEYOw), [griffin](https://skfb.ly/oG8py), [nest](https://skfb.ly/6CUxK) and [rocks](https://skfb.ly/opCKY). Skybox from [Free Stylized](https://freestylized.com/skybox/sky_39/). Built with [Assimp](http://assimp.org/), [Dear ImGui](https://github.com/ocornut/imgui) and [stb_image](https://github.com/nothings/stb).
