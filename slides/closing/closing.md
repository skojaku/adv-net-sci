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
section.L-d .overlay .q { font-family: 'Libre Baskerville', Georgia, serif; font-style: italic; font-size: 54px; line-height: 1.3; }
section.L-d .overlay.top { top: 0; bottom: auto; left: 0; right: 0; height: 200px; box-sizing: border-box; max-width: none; text-align: center; padding: 14px 30px 0; border-radius: 0; background: #FDFBF7 url('figures/washi-scan.jpg') center / cover no-repeat; }
section.L-d .overlay.top .q { font-size: 50px; line-height: 1.25; }
section.L-d .fig.low { top: 200px; }
section.L-d .fig.low img { width: 1280px !important; height: 520px; max-height: none; object-fit: cover; object-position: 50% 0; }
section.L-d .credit.br { position: absolute; left: 16px; bottom: 10px; font-size: 16px; color: #ffffff; text-shadow: 0 0 4px #000; }
section.L-d .overlay .who { display: block; margin-top: 8px; font-size: 24px; color: #6b6b6b; }
section .fig.sk { width: 1000px; margin: 0 auto; }
section .vid { display:flex; justify-content:center; align-items:flex-start; margin:0; position:absolute; top:0; left:0; right:0; }
section .vid video { height: 692px; width: auto; display:block; }
</style>

<!-- _class: L-f -->

## What does network science teach you about your <span class="hot">life</span>?

<!--
[1] The last 5 to 6 minutes of the course. Seven slides: 0.5 + 1 + 1 + 1 + 1 + 1 + 0.5 min.
Ask the room and take one or two answers before the next slide.
-->

---

<!-- _class: L-a -->

## A node is described by its neighbours

<div class="fig sk"><svg viewBox="0 0 1000 400" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;max-height:400px;"><defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="g"/><feColorMatrix in="g" type="matrix" values="0.2 0 0 0 0.8  0.2 0 0 0 0.8  0.2 0 0 0 0.8  0 0 0 0 1" result="gg"/><feBlend in="d" in2="gg" mode="multiply" result="m"/><feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -0.7 -0.7 -0.7 0 2.0" result="mk"/><feComposite in="mk" in2="d" operator="in" result="mk2"/><feComposite in="m" in2="mk2" operator="in" result="gr"/><feMerge><feMergeNode in="d"/><feMergeNode in="gr"/></feMerge></filter></defs><g filter="url(#rough)"><circle cx="190" cy="200" r="40" fill="#B14434" stroke="#000000" stroke-width="4"/><line x1="300" y1="200" x2="430" y2="200" stroke="#6B6B6B" stroke-width="6" stroke-linecap="round"/><polyline points="413.7919521576518,207.82937961400214 430,200 413.7919521576518,192.17062038599786" fill="none" stroke="#6B6B6B" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><line x1="720" y1="200" x2="539.2992619039209" y2="150.5572809000084" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="720" y1="200" x2="720.0" y2="40.0" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="720" y1="200" x2="900.7007380960791" y2="150.5572809000084" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="720" y1="200" x2="831.6791979355698" y2="329.44271909999156" stroke="#000000" stroke-width="5" stroke-linecap="round"/><line x1="720" y1="200" x2="608.3208020644302" y2="329.44271909999156" stroke="#000000" stroke-width="5" stroke-linecap="round"/><circle cx="539.2992619039209" cy="150.5572809000084" r="30" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="720.0" cy="40.0" r="30" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="900.7007380960791" cy="150.5572809000084" r="30" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="831.6791979355698" cy="329.44271909999156" r="30" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="608.3208020644302" cy="329.44271909999156" r="30" fill="#C9D3EC" stroke="#3959A6" stroke-width="4"/><circle cx="720" cy="200" r="40" fill="#B14434" stroke="#000000" stroke-width="4"/></g></svg></div>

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

<div class="fig low">

![](assets/bolt_fans.jpg)

</div>

<div class="overlay top">

<span class="q">“Performance is about <span class="cool">you</span>. …<br>Success, however, is about <span class="hot">us</span>.”</span>
<span class="who">Albert-László Barabási, <i>The Formula</i> (2018)</span>

</div>

<span class="credit br">Photo: Fernando Frazão / Agência Brasil, Rio 2016, CC BY 3.0 BR (cropped)</span>

<!--
[4] Same person, same day, the other half of the picture. He ran alone; the success is the people at the fence.
Barabási: performance is what you do; success is how the people around you respond to it. Success is a property of the network.
-->

---

<!-- _class: L-a -->
<!-- _footer: "S. Kojaku et al. Community-centric modeling of citation dynamics. Nat. Commun. (2026).  Q. Ke et al. Defining and identifying Sleeping Beauties in science. PNAS (2015)." -->

## The karate club paper: few citations for 25 years

<div class="fig sk"><svg viewBox="0 0 1000 400" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;max-height:410px;"><defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="g"/><feColorMatrix in="g" type="matrix" values="0.2 0 0 0 0.8  0.2 0 0 0 0.8  0.2 0 0 0 0.8  0 0 0 0 1" result="gg"/><feBlend in="d" in2="gg" mode="multiply" result="m"/><feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -0.7 -0.7 -0.7 0 2.0" result="mk"/><feComposite in="mk" in2="d" operator="in" result="mk2"/><feComposite in="m" in2="mk2" operator="in" result="gr"/><feMerge><feMergeNode in="d"/><feMergeNode in="gr"/></feMerge></filter></defs><g filter="url(#rough)"><line x1="110" y1="330" x2="950" y2="330" stroke="#000000" stroke-width="4" stroke-linecap="round"/><line x1="110" y1="330" x2="110" y2="40" stroke="#000000" stroke-width="4" stroke-linecap="round"/><polyline points="116,320 200,314 300,319 400,312 500,317 610,310" fill="none" stroke="#6B6B6B" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><polyline points="610,310 680,270 750,205 820,125 900,45" fill="none" stroke="#B14434" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><line x1="610" y1="334" x2="610" y2="150" stroke="#6B6B6B" stroke-width="3" stroke-linecap="round" stroke-dasharray="8 8"/><text x="110" y="378" text-anchor="middle" fill="#000000" style="font-family:'Caveat',cursive;font-size:40px;font-weight:600;">1977</text><text x="610" y="378" text-anchor="middle" fill="#000000" style="font-family:'Caveat',cursive;font-size:40px;font-weight:600;">2002</text><text x="905" y="378" text-anchor="middle" fill="#000000" style="font-family:'Caveat',cursive;font-size:40px;font-weight:600;">today</text><text x="610" y="125" text-anchor="middle" fill="#6B6B6B" style="font-family:'Caveat',cursive;font-size:42px;font-weight:600;">Girvan &amp; Newman</text></g></svg></div>

<p class="take">Citations also depend on the <span class="hot">community</span>.</p>

<!--
[5] My own research in one slide (Community-centric modeling of citation dynamics, Nat. Comm. 2026).
In science, performance = the quality of a paper; success = citations.
Zachary's karate club paper (1977), which you used in this course: few citations until Girvan and Newman (2002) used it
as a benchmark for community detection. Ke et al. (PNAS 2015) date its awakening to 2005. The paper did not change. The community did.
A high-quality paper does not always get many citations, and a highly cited paper is not always high quality.
Our model: a paper is cited when a community's attention is near it. Citations are success given by the people around the paper.
The curve is a sketch of citations per year, not data: no vertical scale. Flat = same paper, same quality.
-->

---

<!-- _class: L-d -->
<!-- _footer: "S. Kojaku et al. Community-centric modeling of citation dynamics. Nat. Commun. (2026).  Q. Ke et al. Defining and identifying Sleeping Beauties in science. PNAS (2015)." -->
<!-- _backgroundColor: "#001C48" -->

## Sleeping beauties wake up when a community moves to them

<div class="vid"><video src="assets/aps.mp4" poster="assets/aps-poster.png" autoplay loop muted playsinline></video></div>

<!--
[6] Screen recording from the paper (Fig. 3B, animated): physics papers (APS) on the map learned by the model, 1951 onward.
Yellow: where one community publishes in that year. Red dots: sleeping beauties (papers ignored for decades) that wake up in 1994.
The community is far from them at first and drifts toward them; then they are cited. Ask the room: can you find the moment?
Plays only in the HTML export; the PDF shows the first frame.
-->

---

<!-- _class: L-f -->

## Take care of the <span class="hot">people around you</span>.

You need them to succeed.

They need you to succeed.

<!--
[7] The message. Whether you succeed is not decided by you alone: it also depends on who you are with.
You cannot succeed without someone's help, and you have the power to make someone else succeed.
Optional joke to end: "You can start with the course evaluation."
-->
