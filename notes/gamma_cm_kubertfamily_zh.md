# 随分母缩小的有理参数族

取 \(0<\epsilon<1\)。存在 \(q_0(\epsilon)\)，使得对所有既约分数
\[
 \mathcal X=\{x=a/q: q\ge q_0,\ 1\le a\le q^{1-\epsilon}\},
\]
权重 \(\{ux\}\) 模常数线性无关。这里考察任意有限子族，单位 \(u\) 遍历这些分母的公倍数的单位群。

**证明。** 假设有非平凡线性关系，删掉零系数。按[原始特征估计](gamma_cm_kubertprimitive_zh.md)取最大导子 \(d\)。只保留对应分母 \(d,2d\) 的项来计算原始奇特征投影。这些项的参数都不超过 \(d^{-\epsilon}\)，因此 \(H\le4d^{1-\epsilon}\)。其他较小分母的参数无需满足这个上界，因为它们的投影为零。前文的 Gram 矩阵正定性给出至少一个非零投影，与常数函数矛盾。

## 加入欧拉常数

以下采用 [Long 与 Le Blanc 预印本定理 9.2 的假设](https://hexagonmath.org/pdf/2612.01535v1#page=25)。令 \(K\) 为全部奇数阶 \(\zeta(2j+1)\ (j\ge1)\) 的指数代数闭包。由该定理，所有 \(\Gamma(1+x)\ (x\in\mathcal X)\) 在 \(K\) 上指数代数独立。因为乘以非零有理数、取正实对数都不改变指数代数闭包，所以 \(A_x=\log\Gamma(1+x)\) 也有相同结论。

令 \(R_x=A_x+x\gamma\)。进一步提高分母门槛后，全族 \(R_x\) 在 \(\operatorname{ecl}(K,\gamma)\) 上指数代数独立。事实上若 \(\gamma\notin\operatorname{ecl}(K,\{A_x\})\)，直接由交换性质得到。否则由有限性可取有限的 \(S\subset\mathcal X\) 使 \(\gamma\in\operatorname{ecl}(K,\{A_x:x\in S\})\)。剩余的 \(A_x\) 在此更大闭包上仍独立，去掉 \(S\) 即可。最后在含 \(\gamma\) 的底域上平移各坐标。

此门槛可能无法从 \(\epsilon\) 的数值有效求出。即使 \(\gamma\) 是有理数，以上独立性结论也成立。因此对这一整族
\[
 R_x=\sum_{m\ge2}\frac{(-1)^m}{m}\zeta(m)x^m
\]
不能仅由各 Taylor 系数都属于 \(K\)，就把求和结果放进 \(K\)。
