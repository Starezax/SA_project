---
title: "Replicating Axelrod (1986): the Norms and Metanorms games"
author: "Arsen Botsko, Ivan Zarytskyi, Solomia Hadiychuk"
date: "System Analysis project"
geometry: margin=2cm
fontsize: 11pt
header-includes:
  - |
    ```{=latex}
    \usepackage{float}
    \floatplacement{figure}{H}
    ```
---

# 1. Goal

We rebuilt the two agent-based models of Axelrod's "An Evolutionary Approach to Norms" (1986), the Norms game and the Metanorms game, and checked whether our simulations give his results. Axelrod reported 5 runs of 100 generations for each game. A modern laptop can run thousands of runs for tens of thousands of generations, so we could also test whether his conclusions survive longer runs. Galán and Izquierdo (2005, JASSS 8(3) 2) did the same check with their own Java version, and we compare our results with theirs too. Finally we tried one change of our own: giving punishment and meta-punishment separate genes.

Files:

- `axelrod.py`: the model
- `Axelrod_norms_replication_Botsko.ipynb`: all experiments with outputs; figures in `figures/`, tables in `results/`
- Seeds start at 52. The whole notebook runs in about 25 minutes on a laptop; most of that is the two 100,000-generation runs.

# 2. How our model works

## 2.1 Agents and one round

- 20 agents. Each has boldness b and vengefulness v, each stored as a 3-bit integer 0..7 and used as k/7.
- In a round every agent gets one chance to defect. For that chance a number S (the chance of being seen) is drawn uniformly from 0 to 1. The agent defects if b > S.
- A defector gets T = 3 and each of the other 19 agents gets H = -1.
- Each other agent sees the defection with probability S. If it sees it, it punishes with probability v: the defector gets P = -9 and the punisher E = -2.
- Metanorms game only: if agent i saw defector j and did not punish, each of the other 18 agents (not i, not j) sees that with the same S and meta-punishes i with probability equal to its own vengefulness. Agent i gets MP = -9 and the meta-punisher ME = -2.

## 2.2 Evolution

- 4 rounds make a generation. Payoffs start from zero each generation.
- With mean m and standard deviation sd of the 20 payoffs: agents with payoff >= m + sd get 2 children, agents with payoff <= m - sd get 0, the rest get 1. When all payoffs are equal (sd = 0), everyone gets 2 children and half are removed at random, as Galán and Izquierdo do.
- Axelrod does not say how the population returns to 20. Like Galán and Izquierdo, we remove random children if there are too many and copy random children if there are too few.
- Each of the 6 bits of a child flips with probability 0.01.
- States are classified as in Galán and Izquierdo. The norm has collapsed when average boldness >= 6/7 and average vengefulness <= 1/7. It is established when average boldness <= 2/7 and average vengefulness >= 5/7.

## 2.3 Implementation

All arrays have the shape (runs, agents), so hundreds of independent runs are simulated together with numpy. "Who sees whom" is a random 20 x 20 table per run. For the meta step we only draw random numbers for the cases where someone saw a defection and did nothing, which keeps long runs fast. 100 runs of 10,000 generations take between 20 seconds and 2 minutes, depending on how many defections happen.

# 3. Results and comparison

## 3.1 Norms game, Axelrod's setting (5 runs, 100 generations)

![Norms game: the path of average boldness and vengefulness in 5 runs. Dots are the final states.](figures/norms_5runs.png){width=55%}

The five runs end in different places. Two runs end with moderate vengefulness and almost no boldness (v = 0.52 and 0.59), two end with low vengefulness (0.05 and 0.11) and boldness growing, and one is in between. This matches Galán and Izquierdo's description of Axelrod's runs as showing "three completely different possible outcomes". Axelrod's five runs differ in one way: two of his ended with high boldness and almost no vengefulness, while none of ours had got that far by generation 100. With five runs this can be chance. In 1000 runs of 100 generations, only 15% have collapsed and 4% are established; 81% are somewhere in between. 100 generations are too few to tell where the model goes.

## 3.2 Norms game in the long run

![Norms game: share of 200 runs where the norm is established or collapsed.](figures/norms_long.png){width=65%}

| Generation | 100 | 300 | 1000 | 3000 | 10000 |
|---|---|---|---|---|---|
| Collapsed | 19% | 54% | 96% | 99% | 100% |
| Established | 5% | 2% | 0% | 0% | 0% |

The norm collapses in every run, as Axelrod argued and as Galán and Izquierdo found with a million generations ("the norm collapses almost always").

## 3.3 Metanorms game, Axelrod's setting (5 runs, 100 generations)

![Metanorms game: 5 runs of 100 generations.](figures/metanorms_5runs.png){width=55%}

All five runs reach low boldness (0.01 to 0.06) and high vengefulness (0.70 to 0.86). Four are inside the "established" box and the fifth is just below it (v = 0.70, the box starts at 0.71). In 1000 runs the norm is established in 89% after 100 generations and collapsed in none. This replicates Axelrod's result that "in all five runs the norm is clearly established".

## 3.4 Metanorms game in the long run

![Metanorms game: share of 100 runs where the norm is established or collapsed, up to 100,000 generations.](figures/metanorms_long.png){width=65%}

| Generation | 1000 | 10000 | 30000 | 50000 | 100000 |
|---|---|---|---|---|---|
| Established | 91% | 88% | 70% | 66% | 49% |
| Collapsed | 0% | 8% | 20% | 29% | 47% |

The norm holds for thousands of generations and then slowly breaks down. By 100,000 generations about half the runs have collapsed, and the share is still rising. This is the pattern Galán and Izquierdo report: "after 100 generations the norm is almost always established, [but] as time goes by the system approaches its limiting distribution, where the norm usually collapses". They ran 10 times longer than we could.

![Where the runs spend their time after generation 1000. Darker means more time.](figures/time_spent.png){width=90%}

The two pictures show the difference. In the Norms game nearly all the time is spent in the collapsed corner. In the Metanorms game time is split between the established corner and the collapsed corner, with runs moving from the first to the second.

## 3.5 Sensitivity tests from Galán and Izquierdo

Each case is 100 runs of 10,000 generations of the Metanorms game; the other parameters are Axelrod's.

![Metanorms game under the changes tested by Galán and Izquierdo.](figures/sensitivity.png){width=100%}

| Case | Established at 10,000 | Collapsed at 10,000 | Galán and Izquierdo | Agree? |
|---|---|---|---|---|
| Axelrod's parameters | 82% | 5% | slow move to collapse | yes |
| Mutation 0.001 | 23% | 75% | collapse comes much faster | yes |
| ME = -0.2, MP = -0.9 | 0% | 100% | "Axelrod's conclusions are reversed" | yes |
| T = 10 | 100% | 0% | established "in almost all runs" | yes |
| Random tournament selection | 0% | 100% | collapse "very close to one" | yes |

All four effects point the same way as in Galán and Izquierdo. The norm collapses with a lower mutation rate, with milder meta-punishment or with a noisier selection rule, so the metanorm result depends on Axelrod's particular choices. A larger temptation T makes the norm more stable. With more temptation agents defect a bit more often, so lazy non-punishers are seen and meta-punished more often.

# 4. Extension: separate genes for punishing and meta-punishing

In Axelrod's model one number, vengefulness, sets both the chance to punish a defector and the chance to punish a non-punisher. Galán and Izquierdo point out that the whole metanorm result depends on this link. They expect that without it the norm cannot last, because agents who follow the norm but never pay for enforcing it would do better.

We tested this by giving every agent a third 3-bit gene, meta-vengefulness M, used only for meta-punishment and inherited and mutated like the other two.

![Extension: one gene (Axelrod) against separate genes.](figures/extension_shares.png){width=95%}

![Extension: average genes over time with separate genes.](figures/extension_genes.png){width=65%}

With Axelrod's mutation rate the result is the opposite of the expectation. The norm stays established in about 75-80% of runs and never collapsed in 10,000 generations, while the one-gene model collapses in 5% of runs by then. Meta-vengefulness stays near 0.5, its random starting value, all the time.

We checked that this is not a short-run effect. In 50 runs of 100,000 generations no run collapsed, and 66-80% were established at each check. Then we lowered the mutation rate to 0.001 (100 runs, 20,000 generations):

| Generation | 5000 | 10000 | 20000 |
|---|---|---|---|
| One gene: collapsed | 55% | 77% | 93% |
| Separate gene: collapsed | 36% | 65% | 90% |
| Separate gene: average M | 0.27 | 0.15 | 0.04 |

![Extension with mutation rate 0.001.](figures/extension_lowmut.png){width=95%}

Once the norm holds, meta-punishment is almost never used: defections are rare, and when one is seen most observers punish it. Selection hardly touches M, so mutation keeps it near 0.5, and that leftover threat keeps vengefulness high. In Axelrod's version vengefulness drifts down during quiet periods and meta-punishment weakens with it, which opens the way to collapse. A separate gene cuts that link.

With a lower mutation rate nothing holds M up. It drifts toward zero and the norm collapses, as Galán and Izquierdo expected, only a little more slowly than with one gene.

# 5. Conclusions about the replication

We got the same results as Axelrod for the experiments he ran. In the Norms game, 5 runs of 100 generations give different outcomes and the long run ends in collapse. In the Metanorms game, the norm is established in all 5 short runs (4 inside the strict box, one just at its edge) and in 89% of 1000 short runs.

His conclusion about metanorms does not hold in the long run. Here our results agree with the later replication by Galán and Izquierdo. With Axelrod's own parameters the share of collapsed runs grows steadily, to about half of the runs at 100,000 generations. Their four sensitivity tests (mutation rate, meta-payoffs, temptation, selection rule) all give the same direction of change in our model.

The main lesson is about method: 5 runs of 100 generations showed only the start of the process. From our extension, keeping punishment and meta-punishment apart makes the norm more stable over 100,000 generations, but only through random drift. No force in the model rewards meta-punishers, so the result depends on the mutation rate, much like Axelrod's original result.

Some things were hard to replicate. Galán and Izquierdo note two points Axelrod leaves open, how the population returns to 20 and what happens when all payoffs are equal, and we followed their choices. That makes close agreement with their numbers easier; other choices could change the long-run results.
