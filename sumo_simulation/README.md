# SUMO Simulation

This directory contains the SUMO-based traffic simulation environment developed for evaluating traffic signal control strategies.

## Folder Structure

### config/
SUMO configuration files used to launch the simulation.

### network/
Road network definitions including nodes, edges, connections and generated network files.

### routes/
Traffic demand definitions used within the simulation.

### scripts/
Python implementations of:

- Fixed-Time Signal Control
- Adaptive Signal Control
- RL-Inspired Signal Control

### outputs/
Summary performance results generated from simulation experiments.

## Simulation Scenarios

Three signal control strategies were evaluated:

1. Fixed-Time Signal Control
2. Adaptive Signal Control
3. RL-Inspired Signal Control

## Results Summary

| Strategy | Average Queue Length |
|-----------|---------------------|
| Fixed-Time | 44.42 |
| Adaptive | 10.75 |
| RL-Inspired | 21.75 |

The adaptive controller achieved the lowest average queue length within the simulated intersection environment.