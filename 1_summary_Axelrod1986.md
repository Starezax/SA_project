---
title: "Summary: Axelrod (1986), An Evolutionary Approach to Norms"
author: "Arsen Botsko, Ivan Zarytskyi, Solomiia Hadiychuk"
date: "System Analysis project"
geometry: margin=2cm
fontsize: 11pt
---

Paper: R. Axelrod, "An Evolutionary Approach to Norms", *American Political Science Review* 80(4), 1986, 1095-1111.

## What the paper is about

In a social dilemma each person gains by breaking a rule (not paying, polluting, cutting in line), but everyone is better off if nobody breaks it. Societies handle this with norms. Axelrod defines a norm this way: "a norm exists in a given social setting to the extent that individuals usually act in a certain way and are often punished when seen not to be acting in this way".

Punishing someone costs the punisher time, effort or risk, and this creates a second dilemma. Everyone wants rule breakers punished, but each person would rather let someone else do it. Axelrod asks how a norm can appear and stay alive when enforcing it is costly. He uses an evolutionary approach: strategies that earn more in one period are more likely to be used in the next. This makes the model hard to solve on paper, so he studies it with computer simulation.

## The models

The Norms game has 20 agents. Each agent has two traits, and each trait is a 3-bit number with eight possible values from 0/7 to 7/7:

- boldness: the agent defects if its boldness is higher than its chance of being seen;
- vengefulness: the probability that it punishes a defection it sees.

In each round every agent gets one chance to defect. The chance of being seen, S, is drawn at random between 0 and 1 for each chance. A defector gains T = 3 and every other agent loses H = 1. Each other agent sees the defection with probability S and then punishes it with probability equal to its own vengefulness. The defector loses P = 9 and the punisher pays E = 2.

Four rounds make a generation. Agents whose score is at least one standard deviation above the average get two children, agents at least one standard deviation below it get none, and the rest get one. Each bit of a child flips with probability 0.01, so the model works like a small genetic algorithm.

The Metanorms game adds a norm about the norm: you should punish people who fail to punish a defector. If an agent sees a defection and does nothing, each of the other agents can notice this with the same probability S. It then punishes the "lazy" agent with probability equal to its own vengefulness, so one trait controls both kinds of punishment. The meta-punished agent loses 9 and the meta-punisher pays 2.

## Main results

- Norms game: Axelrod ran 5 runs of 100 generations. The runs gave three quite different outcomes. He argued from them that in the long run vengefulness dies out, boldness grows, and the norm collapses. Costly punishment alone does not hold a norm in place.
- Metanorms game: again 5 runs of 100 generations. In all five the norm was clearly established, with high vengefulness and low boldness. His conclusion was that "the metanorms game can prevent defections if the initial conditions are favourable enough" (p. 1102).
- In the rest of the paper Axelrod discusses other ways norms can be supported: dominance of a powerful group, internalization, deterrence, social proof, membership in groups, law, and reputation.

## Why it is important

The paper was one of the first agent-based models of social norms. It states the second-order problem of costly punishment (who will pay to punish the rule breakers?) and proposes one answer to it, metanorms. It also shows a way to study norms with simulation when the mathematics is too hard.

Galán and Izquierdo (2005, JASSS 8(3) 2) later re-implemented the model and ran 1000 runs for up to a million generations. The Norms result held: the norm collapses almost always. The Metanorms result held only in the short run. After 100 generations the norm is almost always established, but in the long run it usually collapses. The result also changes when the mutation rate, the meta-punishment payoffs, the temptation T or the selection rule change. Their work shows that 5 runs of 100 generations were not enough to judge the model, so this project runs both Axelrod's short experiments and much longer ones.
