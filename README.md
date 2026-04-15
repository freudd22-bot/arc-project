# ARC Recursive Reasoning Project

## Overview
This project implements a lightweight recursive reasoning system for solving ARC (Abstraction and Reasoning Corpus) tasks using structured transformations and symbolic operations.

## Approach
Instead of training a large neural network, the system tries simple geometric transformations such as:
- Rotation
- Reflection
- Identity mapping

The goal is to approximate rule discovery in grid-based reasoning problems.

## Files
- main.py → entry point
- solver.py → transformation logic
- utils.py → helper functions

## How to run
```bash
python main.py