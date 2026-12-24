# 任意长度、任意稀疏分子的分母下界

令 \(C_n(X)=\sum c_a X^{a-1}\ne0\) 为任意整数多项式，允许随长度任意改变。设下标最大为 \(n^{O(1)}\)，系数非零项数至多 \(n^{\delta+o(1)}\)，且 \(\log(2+\sum|c_a|)\le n^{\beta+o(1)}\)，其中 \(\delta,\beta\ge0\)。记 \(\alpha=\min(1/3,(1-\beta)/2)\)。若 \(\delta<\alpha\)，则所有充分大 n 上都有
\[
 \boxed{\log\operatorname{den}(S_{n+1}(C_n))\ge
 (\alpha-\delta-o(1))n\log n.}
\]

## 证明

固定充分小的 \(\epsilon>0\)，取 \(B=\lceil n^{\delta+\epsilon}\rceil,\ K=\lfloor n^{\alpha-\epsilon}\rfloor\)。对满足 \(B\le k=\lfloor n/p\rfloor\le K\) 的素数，理想总贡献为
\[
 \sum_p(k+1)\log p=(\alpha-\delta-2\epsilon+o(1))n\log n
\]
由 \(\sum_{p\le x}(\log p)/p=\log x+O(1)\) 得到。使用[首层公式](gamma_cm_gregorybands_zh.md)。每个 k 至多一个素数因 \(n\ge(k+1)(p-1)\) 被排除，总损失 \(O(K^2\log n)\)。

若幂矩 \(M_k=\sum c_a a^k\ne0\)，该段还须排除整除它的素数，损失至多 \((k+1)\log|M_k|\)。故全部非零幂矩的损失至多
\[
 O(K^2 n^{\beta+o(1)}+K^3\log n)=o(n).
\]
若 \(M_k=0\)，丢去整段。由指数多项式的零点上界，函数 \(t\mapsto\sum c_a e^{t\log a}\) 的不同实零点少于非零项数，除以最小指数项再求导即可用 Rolle 定理归纳。每段整数至多有 \(n/(k(k+1))+1\) 个，因而丢去的总量至多
\[
 O\big(n^{\delta+o(1)}(n/B+K)\log n\big)=o(n).
\]
其余素数均有精确分母次数 \(k+1\)。令 \(\epsilon\) 趋零即得结论。

## 应用

[移动中心正例](gamma_cm_gregorymovingfull_zh.md)可取 \(\delta=\beta=0\)，于是原始分母乘严格正误差在全部长度上趋于无穷，即使选择任意稀疏的子列也不能完成无理性证明。

更一般地，若 \(P(t)=t^{n+1}C_n(1-1/t)\) 为非零整系数多项式、次数不超过 \(n+1\)，在 \([0,1]\) 不变号，且对数条件成立，则
\[
 |C_n(1)\gamma+S_{n+1}|\ge e^{-O(n)}.
\]
确实在 \([1/4,3/4]\) 上，首项系数绝对值至少 1，由 Chebyshev 界最大绝对值至少 \(8^{-n-1}\)，再由 Markov 不等式保持一半大小至长度 \(\gg n^{-2}\)。[积分核](gamma_cm_gregorysmall_zh.md)在该段至少为常数乘 \(1/n\)，得到结论。这里要求 \(\deg C_n\le n\) 以应用积分式。故在本篇参数范围内，所有这类不变号解乘分母后的误差必趋向无穷。
