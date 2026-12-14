---
title: "Replicating Axelrod (1986): An Evolutionary Approach to Norms"
author: "Arsen Botsko, Ivan Zarytskyi, Solomia Hadiychuk"
date: "System Analysis project"
theme: "default"
aspectratio: 169
fontsize: 11pt
header-includes:
  - |
    ```{=latex}
    \setbeamertemplate{navigation symbols}{}
    \setbeamertemplate{footline}[frame number]
    ```
---

# The question

- Breaking a rule pays for one person, but everyone is better off if nobody breaks it
- Norms help: rule breakers get punished. But punishing costs the punisher
- So who punishes? And who punishes those who don't punish?
- Axelrod (1986) studied this with one of the first agent-based models of norms

# The model we rebuilt

- 20 agents, two genes: boldness (defect if boldness > chance of being seen) and vengefulness (chance to punish a defector you see)
- Defector +3, everybody else -1; punished defector -9, punisher -2
- Metanorms game: you can also be punished (-9) for not punishing; the meta-punisher pays -2
- Every 4 rounds: successful agents get 2 children, unsuccessful none; 1% of bits mutate

# Axelrod's short runs: replicated

:::: columns
::: {.column width="50%"}
![](figures/norms_5runs.png)

Norms: 5 runs of 100 generations go in different directions
:::
::: {.column width="50%"}
![](figures/metanorms_5runs.png)

Metanorms: all 5 runs reach low boldness and high vengefulness (4 inside the strict box); 89% of 1000 runs
:::
::::

# Long runs

:::: columns
::: {.column width="50%"}
![](figures/norms_long.png)

Norms: 100% collapse by 10,000 generations, as Axelrod said
:::
::: {.column width="50%"}
![](figures/metanorms_long.png)

Metanorms: established 91% -> 49%, collapsed 0% -> 47% by 100,000 generations
:::
::::

# The metanorms result depends on the parameters

![](figures/sensitivity.png){width=100%}

- Mutation 0.001, weaker meta-punishment or tournament selection: the norm collapses
- Bigger temptation T = 10: the norm holds in 100% of runs
- All four agree with Galán and Izquierdo (2005)

# Our extension: a separate gene for meta-punishing

![](figures/extension_shares.png){width=80%}

- Expected: the norm should fall faster. Found: it is more stable (0 collapses in 100,000 generations)
- Reason: the meta gene is almost never used, so mutation keeps it near 0.5; with mutation 0.001 it drifts to 0 and the norm collapses

# Conclusions: did it replicate?

- Axelrod's own experiments replicate: the Norms result, and the Metanorms result after 100 generations
- His claim that metanorms keep the norm alive holds only in the short run, as Galán and Izquierdo found
- The result depends on mutation rate, payoffs and selection rule
- Lesson: 5 runs of 100 generations showed only the start of the story
