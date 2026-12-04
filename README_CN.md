# 梁模态与结构动力学分析

[English](README.md)

**技术栈** · MATLAB, finite elements, Rayleigh–Ritz analysis

## 项目简介

对比梁解析解、Rayleigh–Ritz 和 Hermite 有限元预测。

## 系统架构

```mermaid
flowchart LR
    A["Beam and boundary conditions"]
    B["Analytic, Ritz and FEM solutions"]
    C["Mode normalization and damping"]
    D["Modal comparison"]
    A --> B --> C --> D
```


## 数学模型

$$
K\phi=\omega^2 M\phi,\qquad C=\alpha M+\beta K
$$

## 算法与实现

主脚本组装质量与刚度矩阵，重建、归一化并对齐振型，包含 Rayleigh 阻尼、模态响应和 Newmark 示例。

## 实验或仿真结果

数值研究涵盖固支–自由和两端固支。历史报告与本轮复现分别保留。振型一致性不能验证实物结构。

脚本计算前六阶频率并输出振型对比图，后续响应段因未定义阻尼变量而中断。

![固支–自由计算振型](figures/clamped-free-modes.png)

*固支–自由计算振型*

![两端固支计算振型](figures/clamped-clamped-modes.png)

*两端固支计算振型*

## 仓库结构

公开版本提供双语技术说明、架构图和已审查的计算曲线。下方运行说明对应历史工程环境与入口。

## 环境与用法

MATLAB。在副本运行 structure_dynamics_full.m。历史 MAT 数据应与对应响应脚本配套使用。

## 证据来源与署名

structure_dynamics_full.m 与结构动力学报告。本轮算得固支–自由解析模型的一阶频率为 16.4504 Hz。

课程报告与代码来源需确认。教材和讲义排除。

原始资产的再分发须获得相应权利人的许可。
