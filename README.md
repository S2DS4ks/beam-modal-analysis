# Beam Modal and Structural Dynamics Analysis

[简体中文](README_CN.md)

## Project Overview

Compare analytic, Rayleigh–Ritz and Hermite finite-element predictions for a beam.

## System Architecture

```mermaid
flowchart LR
    A["Beam and boundary conditions"]
    B["Analytic, Ritz and FEM solutions"]
    C["Mode normalization and damping"]
    D["Modal comparison"]
    A --> B --> C --> D
```


## Mathematical Modeling

$$
K\phi=\omega^2 M\phi,\qquad C=\alpha M+\beta K
$$

## Algorithms and Implementation

The main script assembles beam mass and stiffness, reconstructs mode shapes, normalizes and aligns them, and includes Rayleigh damping, modal response and Newmark examples.

## Experimental or Simulation Results

The numerical study covers clamped–free and clamped–clamped conditions. The archived report and current replay are separate evidence. Mode agreement alone does not validate a physical structure.

The script computed six modes and produced mode comparison plots. It stopped at an undefined damping variable before the response section completed.

## Repository Structure

This entry contains the English and Chinese technical summaries. The corresponding local evidence package holds the supporting files and replay artifacts where available.

## Installation and Usage

MATLAB. Run structure_dynamics_full.m from a working copy. Historical MAT results belong to the matching response script.

## References and Attribution

structure_dynamics_full.m and the structural-dynamics report. The first simulated clamped–free analytical mode in this replay was 16.4504 Hz.

Course report and script provenance require review. Textbooks and lecture notes remain outside the repository.

Redistribution of source artifacts is subject to their respective owners' permission.
