---
layout: about
title: about
permalink: /
subtitle: Computer scientist

profile:
  align: right
  image: prof_pic.jpg
  image_circular: false # crops the image to make it circular
  more_info: >
    <p><i class="fa-solid fa-envelope"></i>&nbsp;<a href="mailto:jjzsilva99@gmail.com">jjzsilva99@gmail.com</a></p>
    <p><i class="fa-brands fa-github"></i>&nbsp;<a href="https://github.com/jjzsilva9">github.com/jjzsilva9</a></p>
    <p><i class="fa-brands fa-linkedin"></i>&nbsp;<a href="https://www.linkedin.com/in/jjzsilva/">linkedin.com/in/jjzsilva</a></p>
    <p><i class="fa-solid fa-file-pdf"></i>&nbsp;<a href="/assets/pdf/cv.pdf">CV (PDF)</a></p>

selected_papers: false # set to true once there are papers in _bibliography/papers.bib marked selected={true}
social: true # includes social icons at the bottom of the page

announcements:
  enabled: false # includes a list of news items (add files to _news/ and set to true)

latest_posts:
  enabled: false
---

I'm currently at the [University of Cambridge](https://www.cl.cam.ac.uk/research/rainbow/), developing a quality metric for stereoscopic video in collaboration with Meta Reality Labs. Before that, I was an image processing intern at Dolby, where I built HDR tools for Dolby Vision 2 in C++ and Halide.

I've also completed two software engineering internships at Microsoft. In Edinburgh, I redesigned the installation process for a cloud-native distributed storage product, cutting deployment time 10×. In London, I worked on observability for Azure Operator Nexus, building automated end-to-end testing for its logs and giving customers more granular metrics.

I have an MSc in Computer Science with Distinction from [Trinity College Dublin](https://www.tcd.ie/), and a BEng in Computer Science from the [University of York](https://www.york.ac.uk/), where I graduated with First Class Honours and came 2nd in a cohort of around 200.

You can see my [projects](/projects/) and [CV](/cv/) here, or get in touch by [email](mailto:jjzsilva99@gmail.com).

### fun facts

{% assign ff = site.data.fun_facts %}

- I enjoy PlayStation platinum trophy hunting (I currently have {{ ff.platinums }}).
{% if ff.books_read %}- I've recently gotten back into reading: so far this year I've read {{ ff.books_read }} books{% if ff.current_book %}, and I'm currently reading [_{{ ff.current_book }}_]({{ ff.current_book_url }}) by {{ ff.current_book_author }}{% endif %}.
{% elsif ff.current_book %}- I've recently gotten back into reading, and I'm currently reading [_{{ ff.current_book }}_]({{ ff.current_book_url }}) by {{ ff.current_book_author }}.
{% endif %}
