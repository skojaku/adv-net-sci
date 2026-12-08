---
marp: true
theme: house
paginate: true
math: katex
html: true
footer: ""
---

<style>
section.L-d .overlay.r { left: auto; right: 44px; }
section.L-d .overlay .big { font-size: 44px; line-height: 1.25; font-weight: 700; }
section.L-d .overlay .q { font-family: 'Libre Baskerville', Georgia, serif; font-style: italic; font-size: 40px; line-height: 1.35; }
section.L-d .overlay .who { display: block; margin-top: 8px; font-size: 24px; color: #6b6b6b; }
section .fig.sk { width: 1000px; margin: 0 auto; }
</style>

<!-- _class: L-f -->

## What does network science teach you about your <span class="hot">life</span>?

<!--
[1] The last 5 to 6 minutes of the course. Six slides: 0.5 + 1 + 1 + 1 + 1.5 + 1 min.
Ask the room and take one or two answers before the next slide.
-->

---

<!-- _class: L-a -->

## A node is described by its neighbours

<div class="fig sk"><svg viewBox="0 0 1000 430" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;max-height:430px;"><defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="g"/><feColorMatrix in="g" type="matrix" values="0.2 0 0 0 0.8  0.2 0 0 0 0.8  0.2 0 0 0 0.8  0 0 0 0 1" result="gg"/><feBlend in="d" in2="gg" mode="multiply" result="m"/><feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -0.7 -0.7 -0.7 0 2.0" result="mk"/><feComposite in="mk" in2="d" operator="in" result="mk2"/><feComposite in="m" in2="mk2" operator="in" result="gr"/><feMerge><feMergeNode in="d"/><feMergeNode in="gr"/></feMerge></filter></defs><g filter="url(#rough)"><circle cx="170" cy="190" r="34" fill="#B14434" stroke="#000000" stroke-width="4"/><text x="170" y="290" text-anchor="middle" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:44px;font-weight:600;">alone</text><text x="170" y="338" text-anchor="middle" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:36px;font-weight:600;">nothing to compute</text><line x1="795.1600873076836" y1="103.96353454734309" x2="940" y2="70" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="815.0492824296749" y1="241.3030214988503" x2="940" y2="70" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="815.0492824296749" y1="241.3030214988503" x2="950" y2="300" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="674.3806975533636" y1="339.4292047137618" x2="950" y2="300" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="645.6193024466364" y1="40.570795286238166" x2="400" y2="60" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="517.1058083755677" y1="115.00000000000001" x2="400" y2="60" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="517.1058083755677" y1="265.0" x2="395" y2="320" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="517.1058083755677" y1="115.00000000000001" x2="395" y2="320" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="517.1058083755677" y1="115.00000000000001" x2="645.6193024466364" y2="40.570795286238166" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="795.1600873076836" y1="103.96353454734309" x2="815.0492824296749" y2="241.3030214988503" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="674.3806975533636" y1="339.4292047137618" x2="517.1058083755677" y2="265.0" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round"/><line x1="660" y1="190" x2="517.1058083755677" y2="115.00000000000001" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="660" y1="190" x2="645.6193024466364" y2="40.570795286238166" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="660" y1="190" x2="795.1600873076836" y2="103.96353454734309" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="660" y1="190" x2="815.0492824296749" y2="241.3030214988503" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="660" y1="190" x2="674.3806975533636" y2="339.4292047137618" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="660" y1="190" x2="517.1058083755677" y2="265.0" stroke="#000000" stroke-width="5" stroke-linecap="round"/><circle cx="940" cy="70" r="17" fill="#E4E1DA" stroke="#6B6B6B" stroke-width="3"/><circle cx="950" cy="300" r="17" fill="#E4E1DA" stroke="#6B6B6B" stroke-width="3"/><circle cx="400" cy="60" r="17" fill="#E4E1DA" stroke="#6B6B6B" stroke-width="3"/><circle cx="395" cy="320" r="17" fill="#E4E1DA" stroke="#6B6B6B" stroke-width="3"/><circle cx="517.1058083755677" cy="115.00000000000001" r="25" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="645.6193024466364" cy="40.570795286238166" r="25" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="795.1600873076836" cy="103.96353454734309" r="25" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="815.0492824296749" cy="241.3030214988503" r="25" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="674.3806975533636" cy="339.4292047137618" r="25" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="517.1058083755677" cy="265.0" r="25" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="660" cy="190" r="34" fill="#B14434" stroke="#000000" stroke-width="4"/><text x="670" y="408" text-anchor="middle" fill="#3959A6" style="font-family:'Caveat',cursive;font-size:40px;font-weight:600;">degree, centrality, community, embedding</text><line x1="260" y1="190" x2="372" y2="190" stroke="#6B6B6B" stroke-width="5" stroke-linecap="round"/><polyline points="357.5928463623572,196.95944854577968 372,190 357.5928463623572,183.04055145422032" fill="none" stroke="#6B6B6B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></svg></div>

<p class="take">Your tastes come from <span class="hot">your neighbours</span> too.</p>

<!--
[2] Everything we computed in this course came from the links: degree, centrality (M06), community (M05),
embedding (M08), a GNN's message passing (M09). A node without links has nothing to compute.
The same holds for a person: what you think and like depends partly on who is around you.
-->

---

<!-- _class: L-d -->

## Usain Bolt ran 100 m in 9.58 s. Who is the second fastest?

<div class="fig">

![](assets/bolt_pose.jpg)

</div>

<div class="overlay r">

<span class="big">Usain Bolt: 100 m in <span class="hot">9.58 s</span></span>
The second fastest ran 9.69 s. Who is it? 🤔

<span class="credit">Photo: Fernando Frazão / Agência Brasil, Rio 2016, CC BY 3.0 BR (cropped)</span>

</div>

<!--
[3] Example: success. Ask the room; wait. Almost nobody knows.
Answer (say it, it is not on the slide): Tyson Gay (2009) and Yohan Blake (2012), both 9.69 s. That is 1% slower than Bolt.
Performance differs by 1%. Fame differs by far more than 1%.
World record 9.58 s: Berlin, 16 Aug 2009. The photo is the Rio 2016 final (he ran 9.81 s there).
Check before class that 9.69 s is still the second-fastest time (true as of my last information).
Optional joke: "I also run. Nobody takes my picture."
-->

---

<!-- _class: L-d -->

## Performance is about you. Success is about us.

<div class="fig">

![](assets/bolt_fans.jpg)

</div>

<div class="overlay">

<span class="q">“Performance is about <span class="cool">you</span>. … Success, however, is about <span class="hot">us</span>.”</span>
<span class="who">Albert-László Barabási, <i>The Formula</i> (2018)</span>

<span class="credit">Photo: Fernando Frazão / Agência Brasil, Rio 2016, CC BY 3.0 BR (cropped)</span>

</div>

<!--
[4] Same person, same day, the other half of the picture. He ran alone; the success is the people at the fence.
Barabási: performance is what you do; success is how the people around you respond to it. Success is a property of the network.
-->

---

<!-- _class: L-a -->
<!-- _footer: "S. Kojaku et al. Community-centric modeling of citation dynamics. Nat. Commun. (2026).  Q. Ke et al. Defining and identifying Sleeping Beauties in science. PNAS (2015)." -->

## The karate club paper: few citations for 25 years

<div class="fig sk"><svg viewBox="0 0 1000 400" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;max-height:410px;"><defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="g"/><feColorMatrix in="g" type="matrix" values="0.2 0 0 0 0.8  0.2 0 0 0 0.8  0.2 0 0 0 0.8  0 0 0 0 1" result="gg"/><feBlend in="d" in2="gg" mode="multiply" result="m"/><feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -0.7 -0.7 -0.7 0 2.0" result="mk"/><feComposite in="mk" in2="d" operator="in" result="mk2"/><feComposite in="m" in2="mk2" operator="in" result="gr"/><feMerge><feMergeNode in="d"/><feMergeNode in="gr"/></feMerge></filter></defs><g filter="url(#rough)"><line x1="110" y1="330" x2="950" y2="330" stroke="#000000" stroke-width="4" stroke-linecap="round"/><line x1="110" y1="330" x2="110" y2="40" stroke="#000000" stroke-width="4" stroke-linecap="round"/><polyline points="116,320 200,314 300,319 400,312 500,317 610,310" fill="none" stroke="#6B6B6B" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><polyline points="610,310 680,270 750,205 820,125 900,45" fill="none" stroke="#B14434" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><line x1="610" y1="334" x2="610" y2="120" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round" stroke-dasharray="8 8"/><text x="110" y="378" text-anchor="middle" fill="#000000" style="font-family:'Caveat',cursive;font-size:38px;font-weight:600;">1977</text><text x="610" y="378" text-anchor="middle" fill="#000000" style="font-family:'Caveat',cursive;font-size:38px;font-weight:600;">2002</text><text x="60" y="185" text-anchor="middle" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:36px;font-weight:600;transform-box:fill-box;transform-origin:center;transform:rotate(-90deg);">citations per year</text><text x="360" y="250" text-anchor="middle" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:42px;font-weight:600;">same paper, same quality</text><text x="590" y="62" text-anchor="end" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:38px;font-weight:600;">Girvan &amp; Newman use it</text><text x="590" y="102" text-anchor="end" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:38px;font-weight:600;">to test community detection</text><text x="905" y="378" text-anchor="middle" fill="#000000" style="font-family:'Caveat',cursive;font-size:38px;font-weight:600;">today</text></g></svg></div>

<p class="take">Citations also depend on the <span class="hot">community</span>.</p>

<!--
[5] My own research in one slide (Community-centric modeling of citation dynamics, Nat. Comm. 2026).
In science, performance = the quality of a paper; success = citations.
Zachary's karate club paper (1977), which you used in this course: few citations until Girvan and Newman (2002) used it
as a benchmark for community detection. Ke et al. (PNAS 2015) date its awakening to 2005. The paper did not change. The community did.
A high-quality paper does not always get many citations, and a highly cited paper is not always high quality.
Our model: a paper is cited when a community's attention is near it. Citations are success given by the people around the paper.
The curve is a sketch, not data: no numbers on the vertical axis.
-->

---

<!-- _class: L-f -->

## Take care of the <span class="hot">people around you</span>.

You need them to succeed.

They need you to succeed.

<!--
[6] The message. Whether you succeed is not decided by you alone: it also depends on who you are with.
You cannot succeed without someone's help, and you have the power to make someone else succeed.
Optional joke to end: "You can start with the course evaluation."
-->
