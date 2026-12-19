<p>
<a href="header.py">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/header-dark.svg">
    <img alt="TEJASV, spelled out by the high ground left in a flooding valley while small agents climb to safety" src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/header-light.svg" width="100%">
  </picture>
</a>
</p>

<sub>A flood model, <a href="header.py">run in Mesa</a>. Everyone makes it.</sub>

I'm Tejasv, a **Google Summer of Code 2026** contributor at [Mesa](https://github.com/mesa/mesa) and a final-year electrical engineering student at NIT Hamirpur. I take a feature from idea to production, and I own what happens next.

I want to join a small startup early, work remotely, and be the person a feature belongs to. If you're building one, [email me](mailto:tejasvhada1@gmail.com) or find me on [LinkedIn](https://www.linkedin.com/in/tejasv-singh-hada/) or [X](https://x.com/tejasv_hada).

### Google Summer of Code 2026

<a href="https://summerofcode.withgoogle.com/archive/2026/projects/yzrhCVTm"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-gsoc.svg" width="100%" alt="Google Summer of Code 2026 with Mesa: 3 of 229 proposals picked, map loading about 200 times faster, 100+ tests written"></a>

Mesa is Python's library for simulating crowds, cities and ecosystems, and mesa-geo puts those simulations on real maps. It stored map data one Python object at a time, which made big maps slow. My project moves that data into NumPy arrays.

| On a 250,000-cell map | Last release | [My GSoC branch](https://github.com/mesa/mesa-geo/pull/338) | Speedup |
| :-- | --: | --: | --: |
| Load a map layer | 35 ms | 0.16 ms | about 200x |
| Read it back | 31 ms | 0.17 ms | about 180x |
| Filter cells and average them | 16 ms | 1.4 ms | about 11x |

I also gave map layers names, built a filter that reads like ordinary Python but runs at array speed, and rebuilt how maps are drawn. Since then I've been reviewing other contributors' fixes to the same library.

**See for yourself:** [Google's project page](https://summerofcode.withgoogle.com/archive/2026/projects/yzrhCVTm), [my final report](https://gist.github.com/Tejasv-Singh/4cd8c712f710fa11bee11ffbd5c834c9), [the design](https://github.com/mesa/mesa-geo/discussions/327) and [the benchmark](benchmark.py).

### Judge me by this

| What | Result | Proof |
| :-- | :-- | :-- |
| Google Summer of Code 2026 | 1 of 3 picked from 229 proposals | [Google's list](https://summerofcode.withgoogle.com/programs/2026/organizations/project-mesa) |
| Pull requests merged into Mesa | 10 | [See them all](https://github.com/search?q=author%3ATejasv-Singh+is%3Apr+is%3Amerged+org%3Amesa&type=pullrequests) |
| Other people's pull requests reviewed | 5 | [See them all](https://github.com/search?q=reviewed-by%3ATejasv-Singh+is%3Apr+-author%3ATejasv-Singh+org%3Amesa&type=pullrequests) |
| Automated tests, all passing | 757 in three projects | [Tripwire](https://github.com/Tejasv-Singh/tripwire) 433, [geo-measure-api](https://github.com/Tejasv-Singh/geo-measure-api) 242, [Distill](https://github.com/Tejasv-Singh/Distill) 82 |
| Idea to live testnet trades | One week | [Demo video](https://youtu.be/yrlkeYx4UmQ) |
| Juniors taught data analytics | 77 over two years | [The workshop model](https://github.com/Tejasv-Singh/monkey-menace-mesa) |

| Hackathon | Result | Out of |
| :-- | :-- | --: |
| Smart India Hackathon 2025, institute round | 1st | 600 students |
| Hack on Hills 2025 | 2nd | 1,500 |
| Electrothon 6.0 | Best Beginner and Joget track | 2,000 |
| Andromeda StellarScape | Track winner | 400 |
| Digital Innovation Challenge 2025, finance | Top 10 | Worldwide |

**Only have five minutes?** Read [my GSoC report](https://gist.github.com/Tejasv-Singh/4cd8c712f710fa11bee11ffbd5c834c9) for how I think, and [geo-measure-api](https://github.com/Tejasv-Singh/geo-measure-api) for how I ship: it's tested on two databases, type-checked and run in Docker on every change.

### Things I've built

<p align="center">
<a href="https://github.com/Tejasv-Singh/tripwire"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-tripwire.svg" width="205" alt="Tripwire: open trades on smart glasses"></a>
<a href="https://github.com/Tejasv-Singh/Distill"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-distill.svg" width="205" alt="Distill: any website as a document, spreadsheet, slides or report"></a>
<a href="https://github.com/Tejasv-Singh/Williams-Strategy-Deck-Sprint-VIX-"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-sprint-vix.svg" width="205" alt="Sprint VIX: a fear index for software sprints"></a>
<a href="https://github.com/mesa/mesa-geo"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-mesa-geo.svg" width="205" alt="mesa-geo: loading a 250,000-cell map went from 35 ms to 0.16 ms"></a>
<a href="https://github.com/Tejasv-Singh/monkey-menace-mesa"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-monkeys.svg" width="205" alt="Monkeys: a simulation of campus monkeys stealing lunches"></a>
<a href="https://github.com/Tejasv-Singh/Otari_chat"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-rumour-to-relief.svg" width="205" alt="Rumour-to-Relief: will the flood warning reach villages in time?"></a>
<a href="https://github.com/Tejasv-Singh/lob_gym"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-lob-gym.svg" width="205" alt="LOB gym: an order book where an AI learns to trade"></a>
<a href="https://github.com/Tejasv-Singh/ee-bench-sim"><img src="https://raw.githubusercontent.com/Tejasv-Singh/Tejasv-Singh/main/card-ee-bench-sim.svg" width="205" alt="ee-bench-sim: can an AI model read a power meter?"></a>
</p>

<sub>Most cards replay real runs or data from the project. Click one to open it.</sub>

### About me

I grew up in Una, Himachal Pradesh. I got into open source by turning up: I joined Mesa's weekly developer calls in June 2025, started reading and reviewing pull requests that autumn, and had my first ones merged in December. A few months later, Mesa picked me for Google Summer of Code.

I like problems where code meets the real world, which is why my projects are about floods, power circuits, markets and monkeys.

I also like running things. I entered Electrothon as a beginner, won two prizes, and two editions later co-led it with Google DeepMind as title sponsor. I taught data analytics to my juniors in my second year, then did it again in my third.

Off the clock, I dance with Rhythmeecz, the college dance club, and I dance *well*. I tinker with inverters, I'm deep into mysticism, yoga and sadhana, and I use Arch btw.

### Toolkit

- **Languages:** Python first, then TypeScript, JavaScript, C++ and SQL
- **Tools:** NumPy, pandas, scikit-learn, Mesa, reinforcement learning, FastAPI, React, PostgreSQL, Docker, Vercel
- **Hardware:** power electronics, ArduPilot, RTOS
- **More projects:** [Eco-Credit Nexus](https://github.com/Tejasv-Singh/Eco-Credit-Nexus) (four agents review a business loan), [DealFlow](https://github.com/Tejasv-Singh/DealFlow) (agents that chase event sponsors), [Nexora](https://github.com/Tejasv-Singh/RL_agent_IPO) (splits capital across IPOs) and a [Kalman filter for volatility](https://github.com/Tejasv-Singh/kalman-filter)
