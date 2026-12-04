# Beam Modal and Structural Dynamics Analysis

[简体中文](README_CN.md)

Compare analytic, Rayleigh–Ritz and Hermite finite-element predictions for a beam.

**Technical stack** · MATLAB, finite elements, Rayleigh–Ritz analysis

## System architecture

```mermaid
flowchart LR
    A["Beam and boundary conditions"]
    B["Analytic, Ritz and FEM solutions"]
    C["Mode normalization and damping"]
    D["Modal comparison"]
    A --> B --> C --> D
```

## Boundary conditions and modal frequencies

Analytical Euler–Bernoulli roots give a reference frequency sequence. The Hermite finite-element model and the Rayleigh–Ritz basis give numerical approximations. Mode-shape comparisons require consistent sign, normalization and boundary conditions.

$$
\omega_n=\frac{\lambda_n^2}{L^2}\sqrt{\frac{EI}{\rho A}},\quad \cosh(\lambda_n)\cos(\lambda_n)=-1\quad\text{(clamped–free)}
$$

## Existing results and validation boundary

The historical MATLAB R2024a replay computed six modes and exported mode-shape comparisons. Its later response section stopped at undefined zA. The public numerical reference below covers analytical roots only.

![Archived numerical replay · clamped-clamped-modes](figures/clamped-clamped-modes.png)

![Archived numerical replay · clamped-free-modes](figures/clamped-free-modes.png)

## How to run

**Public reference implementation (this release)**

Python 3.8+ standard library. Run `python examples/beam_roots.py` to solve six clamped–free roots. The first root is 1.8751040687. The output frequencies use dimensionless normalization.

The reference uses generic parameters or synthetic inputs. The archived results were generated from their respective historical projects.

## Evidence and provenance

Sources: beam modal comparison scripts and the structural-dynamics course report.
