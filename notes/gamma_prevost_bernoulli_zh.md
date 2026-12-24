# 任意有理输出对称求积的质量整除性

设 \(\mathcal D\) 是有限的正整数集合，含所有因子，即 \(m\in\mathcal D,d\mid m\) 时 \(d\in\mathcal D\)。在既约分母属于 \(\mathcal D\) 的点上取整数权重，按 \(x\sim1-x\) 合并，记其泛函为 \(T\)，总权重 \(s\)。要求
\[
 T(F)\in\mathbb Q,\qquad T(P)=s\int_0^1 P(x)dx
\]
对[分圆层函数](gamma_prevost_fourier_zh.md) \(F\) 和所有次数不超过 \(d\) 的反射对称多项式 \(P\) 成立。设奇素数 \(p\) 不整除 \(\mathcal D\) 中任何合数。若 \(p^{a-1}(p-1)\le d,\ a\ge1\)，则
\[
 p^{2a}\mid s.
\]

## 限制到实际节点集合

[整数关系定理](gamma_prevost_saturation_zh.md)仍适用于 \(\mathcal D\)，只留 \(l\cdot\operatorname{den}(x)\in\mathcal D\) 的生成关系，其中 \(l\) 为素数。确实，去反射的归约按分母递增只用因子。秩下界取导子属于 \(\mathcal D\) 的全部非主特征及属于 \(\mathcal D\) 的素数贡献的平凡分量，可在公共最小公倍数上按特征分解。每个既约分母 \(m\) 的新特征数正是
\(\prod_{l^e\parallel m}(\varphi(l^e)-\varphi(l^{e-1}))\)，由按导子分组及 Möbius 反演得到。故相同的整数证明成立。

于是 \(2T\) 是 \(2s[0]\) 与整数倍 \(l(D_l(x)-D_l(0))\) 之和。非平凡关系中 \(l\ne p\) 且 \(x\in\mathbb Z_p\)。这是因为 \(p\) 能出现的分母只有孤立素数 \(p\)，其从分母 1 提升的差为零。

## 高素数幂

取 \(k=p^{a-1}(p-1)\)，Bernoulli 多项式 \(B_k\) 关于中点对称且积分为零。关系在此多项式上的取值为
\[
 l(l^{-k}-1)(B_k(x)-B_k(0)).
\]
第一括号赋值至少 \(a\)。第二括号赋值至少 \(a-1\)，因为在非负整数 \(m\) 上它为 \(k\sum_{i<m}i^{k-1}\)，再用 \(p\) 进连续性。故 \(v_p(2sB_k(0))\ge2a-1\)，而 von Staudt–Clausen 给 \(v_p(B_k(0))=-1\)，得证。

特别地，若允许所有分母至多 \(Q\) 的点，全部 \(Q/2<p\le d+1\) 的奇素数都有 \(p^2\mid s\)。当 \(Q/d\to\lambda<2\) 且 \(s\ne0\) 时，\(\log|s|\ge(2-\lambda+o(1))d\)。这将[此前显式求积的限制](gamma_quadrature_log_zh.md)推广到所有满足有理输出的对称权重。

