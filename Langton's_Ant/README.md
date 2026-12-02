# Langton's Ant

A tiny terminal-based simulation of Langton's Ant, written in Python using only the standard library.

## Introduction

Langton's Ant is a simple cellular automaton introduced by Christopher Langton in 1986.

It consists of an ant moving across an initially white, theoretically infinite grid. Its behavior is governed by just two simple rules:

- On a white cell: turn right, flip the cell to black, and move forward.
- On a black cell: turn left, flip the cell to white, and move forward.

Despite its simplicity, the system produces surprisingly complex patterns. Starting from an empty grid, the ant initially exhibits seemingly chaotic movement. After roughly ten thousand steps, it eventually develops a repeating pattern known as the **Highway**.

This project implements the simulation and visualizes its evolution directly in the terminal.

## Features

- Terminal-based real-time visualization.
- A viewport that follows the ant as it moves across the grid.
- Configurable simulation steps and animation speed.
- Adjustable display dimensions.
- Configurable rendering intervals.
- No third-party dependencies.

## Requirements

- Python 3.8 or newer.
- A terminal supporting ANSI escape sequences.

## Usage

Run the simulation with default settings:

```bash
python langtons_ant.py
```

Display available command-line options:

```bash
python langtons_ant.py --help
```

Run the simulation for 12,000 steps:

```bash
python langtons_ant.py --steps 12000
```

Adjust the animation speed:

```bash
python langtons_ant.py --steps 5000 --delay 0.01
```

Render a larger viewport:

```bash
python langtons_ant.py --width 61 --height 31
```

Reduce rendering frequency for faster simulations:

```bash
python langtons_ant.py --steps 12000 --render-every 100
```

Press `Ctrl+C` to interrupt the simulation.

## Implementation

The simulation uses a sparse representation of the grid. Only black cells are stored in a Python `set`, while all cells absent from the set are considered white.

The ant maintains its position, direction, and the number of completed steps.

The simulation logic is separated from terminal rendering, allowing the same simulation state to be displayed independently of its presentation.

## Why This Project?

A simple experiment in emergent behavior, deterministic systems, and the joy of programming.

Two rules. One ant. An unexpectedly complicated world.