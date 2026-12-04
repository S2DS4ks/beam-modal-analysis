# 梁模态与结构动力学分析

[English](README.md)

对比梁解析解、Rayleigh–Ritz 和 Hermite 有限元预测。

**技术栈** · MATLAB, finite elements, Rayleigh–Ritz analysis

## 系统架构

```mermaid
flowchart LR
    A["Beam and boundary conditions"]
    B["Analytic, Ritz and FEM solutions"]
    C["Mode normalization and damping"]
    D["Modal comparison"]
    A --> B --> C --> D
```

## 边界条件与模态频率

Euler–Bernoulli 解析根提供参考频率序列。Hermite 有限元与 Rayleigh–Ritz 给出数值近似。比较振型需统一符号、归一化与边界条件。

$$
\omega_n=\frac{\lambda_n^2}{L^2}\sqrt{\frac{EI}{\rho A}},\quad \cosh(\lambda_n)\cos(\lambda_n)=-1\quad\text{(clamped–free)}
$$

## 历史结果与验证边界

历史 MATLAB R2024a 复算计算了前六阶并导出振型对比。后续响应段因 zA 未定义中断。本页公开计算示例仅覆盖解析根。

![历史离线脚本复算 · clamped-clamped-modes](figures/clamped-clamped-modes.png)

![历史离线脚本复算 · clamped-free-modes](figures/clamped-free-modes.png)

## 运行方式

**公开参考实现（本轮整理）**

Python 3.8+ 标准库。运行 `python examples/beam_roots.py` 求前六个固支–自由根，一阶根为 1.8751040687。输出频率为无量纲数。

公开参考使用通用参数或合成输入，历史结果来自各自原工程。

## 证据与来源

来源：梁模态比较脚本和结构动力学课程报告。
