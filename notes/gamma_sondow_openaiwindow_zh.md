# 将二阶窗口判据接到 OpenAI 的整数子空间定理

设 \(H=2^k,\ J=H^2\)，下标限制在 \(J\le j\le100J\)。用 \(m_j=j(j+1)\)，\(r_j=6H_j-1/m_j\)，此处 \(H_j\) 是调和数。考虑整数权重
\[
 1\le |B|=\left|\sum b_j\right|\le H,\quad
 \prod m_j^{b_j}=2^{Ht},\quad 1\le |t|\le H,\quad
 \sum b_jr_j\in\mathbb Z .
\]
记 \(M(H)\) 为 \(\max_j|b_j|\) 的最小值。引用[整数子空间定理的二进推论](gamma_sondow_twoblocks_zh.md)，得到

* 对所有充分大的 \(H\)，有 \(M(H)\le H^{5+o(1)}\)，即使要求 \(B=1\) 也成立。
* 如果 \(\gamma\) 有理，则 \(M(H)=H^{5+o(1)}\)。
* 如果 \(\gamma\) 无理，则无穷多个 \(H\) 上有 \(M(H)\ll H^4\)。

换言之，若能在无穷多个尺度上将已知指数五改进任何固定正量，就能推出无理性。这里没有声称已经得到这种改进。

## 化成两变量逼近

给定 \(B,t\)，令 \(d(B,t)=\|6B\gamma+3Ht\log 2\|\)。按[显式窗口构造](gamma_sondow_explicitwindow_zh.md)，满足上述三个等式的最小高度 \(h(B,t)\) 有
\[
 H^6 d(B,t)\ll h(B,t)\ll H^4+H^6 d(B,t).
\]
事实上取 \(J=2^l\)，初始权重用 \(B A_J+(Ht/2-lB)P_J\)，这里 \(Ht\) 为偶数。其一范数 \(O(J)\)，积分 \(O(J^{-3})\)。修正有理项的两步不变。下界由绝对积分估计。

## 应用二进推论

这里使用 [OpenAI 原始定理的 Lean 版本](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 在前述笔记中采用的特例。对固定非零整数 \(v\)，一致有
\[
 \|3vHt\log2\|\ge H^{-1-o(1)}\qquad (1\le |t|\le H).
\]
于是若 \(6v\gamma\) 是整数，则 \(d(B,t)\ge H^{-1-o(1)}\)。另一方面，对 \(3H\log2\) 用分母至多 \(H\) 的 Dirichlet 逼近 \(a/q\)，取既约形式，误差至多 \(1/(qH)\)。上式给出 \(q\ge H^{1-o(1)}\)。在 \(1\le t\le q\) 中选 \(ta/q\) 最接近 \(-6\gamma\)，得 \(d(1,t)\le H^{-1+o(1)}\)。

若 \(6\gamma\) 无理，沿其相邻收敛分母 \(q_i,q_{i+1}\)，取二幂 \(q_{i+1}/4\le H\le q_{i+1}/2\)。对所有 \(1\le |B|\le H\)，有 \(\|6B\gamma\|\ge1/(2q_{i+1})\ge1/(8H)\)。在圆周上比较 \((H+1)^2\) 个点 \(6b\gamma+3Hs\log2\)，\(0\le b,s\le H\)。两个点距离至多 \(H^{-2}\)，且由两个一维下界可知两坐标差均非零。故 \(h(B,t)\ll H^4\)。

若不预设无理性，最后的抽屉步骤可能只选出 \(t=0\)。要绕过这一点，需要独立构造带非零乘积指数的短权重，或证明有无穷多个二幂排除这种退化。

[整数构造与复核](verify_gamma_sondow_explicitwindow.py)中取第二参数为真，\(H=2,4,8,16\) 时分别得到 \((B,Ht,\sum b_jr_j)=(2,2,11),(3,8,27),(1,32,70),(12,144,341)\)。四次构造均核验了全部素数的指数及有理项，最大系数小于 \(2300H^4\)。有限检验不足以给出无穷多个尺度的四次界。
