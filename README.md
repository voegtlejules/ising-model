# Ising Model & Gibbs Sampling: Simulating Ferromagnetism

> ** Note:** This README provides an overview of the project in English. Please note that the comprehensive academic report (`Rapport_Bureau_Etude_OSTER_VOEGTLE.pdf`) is written in **French**.

## Academic Context
This repository contains a research project developed during our **3rd year of a Bachelor's degree (L3) in Applied Mathematics** at INSA Toulouse. The project focuses on statistical physics, specifically modeling ferromagnetism using the **Ising Model** and simulating it computationally via **Gibbs Sampling**.

*   **Authors:** Eliott Oster & Jules Voegtlé
*   **Course:** Bureau d'Étude (Applied Mathematics)

---

## Project Overview
Ferromagnetism is the property of certain materials to become strongly magnetized under the influence of an external magnetic field. In this project, we explore how the state of individual particles (spins oriented strictly up or down) depends on the orientation of their neighboring particles.

Our main research question was:
> *To what extent does a localized loss of ferromagnetic capacity (e.g., fractures, impurities) have a global impact on the spin orientation of a ferromagnetic material?*

---

## Mathematical Modeling

The Ising model is represented by a grid of $N$ particles, where each particle's state $w_i \in \{-1, 1\}$ represents an upward or downward spin.

### The Energy System
The energy of a given state $w$ is defined by the following Hamiltonian:

$$H(w) = -J \sum_{i=1}^{N} \sum_{j \sim i} w_i w_j - h \sum_{i=1}^{N} w_i$$

Where:
*   $J \in \mathbb{R}^+$ is the interaction constant favoring spin alignment.
*   $h \in \{-1, 1\}$ is an external magnetic field applied to each site.
*   $j \sim i$ indicates that the sum is performed over the direct neighbors of site $i$.

### Probability and Thermodynamics
The probability of observing a specific state $w$ relies on the inverse temperature $\beta = 1/T$. Using **Gibbs Sampling**, we compute the conditional probability of a single site flipping its spin while keeping the rest of the system constant.

---

## 🚀 Key Simulations & Results

We built numerical simulations to observe the model's evolution over time ($M$ iterations) and temperature variations ($\beta$) on a 2D square grid, as well as on specific geometries like toruses and triangles. 

Key findings detailed in the report include:
*   **Phase Transition:** We observed a distinct thermodynamic phase transition. At low temperatures ($\beta \gg 1$), the system stabilizes in a highly ordered ferromagnetic state. At high temperatures ($\beta \rightarrow 0$), thermal disorder takes over, increasing the system's energy variance and pushing the average magnetization toward zero.
*   **Impact of Fractures (Boundaries):** Creating explicit boundaries of inert sites significantly separates spin orientation zones, acting as a physical break in the magnetic alignment.
*   **Impact of Random Impurities (Doping):** Introducing 10% of random non-ferromagnetic impurities (like carbon atoms in iron) disrupts local spin coherence, demonstrating how real-world material defects reduce long-range magnetic properties[cite: 1].

