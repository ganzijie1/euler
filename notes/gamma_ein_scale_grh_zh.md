# 利用 Dirichlet 广义黎曼猜想缩短伸缩区间

采用[整数伸缩的对偶条件](gamma_ein_scale_lattice_zh.md)和[周期差分的赋值公式](gamma_ein_scale_general_zh.md)。给定 \(d\) 个矩条件
\[
 \sum_{n=1}^M w_n=1,\quad \sum_n w_n n^k=0\ (1\le k<d),\quad
 \sum_n w_n\log n=0 .
\]
对有理权重，求最小公共分母。在 Dirichlet GRH 下，对充分大的 \(d\) 和
\[
 200d(\log d)^2\le M\le d^2
\]
最小分母为
\[
 b_*=\prod_{p\le d}p^{s_p},\qquad
 e_p=\lfloor\log_p M\rfloor,\qquad
 s_p=\max\left(0,\left\lfloor\frac{d-p^{e_p-1}}{p^{e_p}-p^{e_p-1}}\right\rfloor\right).
\]
用到 [Lamzouri、Li、Soundararajan 介绍的 Bach 界](https://www.math.ksu.edu/about/personal/xiannan/papers/QuaResL1ver2Sound.pdf#page=1)。在 GRH 下，模 \(Q\) 单位群由不整除 \(Q\) 且不超过 \(3\log^2 Q\) 的素数生成。关于 Dirichlet GRH 的新证明见[说明文章](https://arxiv.org/abs/2612.09198)。这里将该输入单列。

## 小素数与大素数

设 \(m=\lfloor M/d\rfloor\)。用有限差分的对偶论证，需对每个次数小于 \(d\) 的整值多项式 \(f\)，在模素数幂 \(q^h\) 下从
\[
 f(xy)=f(x)+f(y)\quad(x,y\ge1,\ xy\le M)
\]
推出 \(b_*f(0)=0\)。前文已证 \(f(ax)=f(x)\) 对所有 \(1\le a\le m\) 和全部整数 \(x\) 成立，又 \(f(1)=0\)，且 \(f\) 有某个 \(q\) 幂周期。

若 \(q\le m\)，重复乘 \(q\) 得 \(f(0)=0\)。若 \(m<q\le d^3\)，则 \(3\log^2(q^2)\le108\log^2 d\le m\)。故上述乘子生成模 \(q^2\) 的全部单位。因 \(q\) 为奇素数，存在乘子之积同余于 \(1+q\bmod q^2\)，其 \(q^i\) 次幂减一的赋值为 \(i+1\)，故这些乘子也生成模任意 \(q\) 幂的全部单位。于是 \(f\) 在单位上恒零。

若 \(q>d^3\)，在 \([(\log d)^2,2(\log d)^2]\) 中取
\[
 t=\lfloor 5\log d/(4\log\log d)\rfloor
\]
个不同素数相乘。这些积均不超过 \(d^{5/2+o(1)}<q\)，且由唯一分解和素数定理，积的个数至少为
\[
 \left(\frac{\pi(2(\log d)^2)-\pi((\log d)^2)}{t}\right)^t
 \ge d^{5/4-o(1)}>d.
\]
各积都是 \(f\) 的零点。模 \(q\) 互异且 \(q>d\)，插值得 \(f(0)=0\)。

## 周期差分收尾

剩下的 \(m<q\le d^3\) 中，若 \(q>d\)，则前 \(d\) 个整数均为单位，故 \(f(0)=0\)。若 \(q\le d\)，令 \(e=e_q,\ P=q^e,\ u=f(q)\)。在 \(1,\ldots,M\) 上有 \(f(n)=u g_e(n)\)，其中 \(g_e(n)=\sum_{i=1}^e {\bf1}_{q^i\mid n}\)。若 \(P>d\)，取前 \(P\) 项的 \(P-1\) 阶差分，\(g_e\) 的该差分模 \(q\) 为一，故 \(u=0\)。若 \(P\le d\)，可取全周期的 \(d\) 阶差分，前述赋值公式得 \(q^{s_q}u=0\)。两种情形下 \(b_* f\) 的前 \(d\) 项均为零，递推至零点即证充分性。

必要性仍由 \(g_e\) 模 \(q^{s_q}\) 时次数小于 \(d\) 给出。若 \(s_q>0\)，有 \(P\le d\)，所以 \(q>M/d\)，\(e\le2\log d/\log2<q\)。因此 \(g_e(0)=e\) 是单位。将权重乘其公共分母 \(D\)，由矩条件得 \(De\equiv0\bmod q^{s_q}\)，故 \(b_*\mid D\)。

特别地，\(M\asymp d\log^2 d\) 且满足上式下界时，
\[
 \log b_*=\tfrac12d\log d-d\log\log d+O(d).
\]
此处一次幂区间由 \(\sum_{p\le x}(\log p)/p=\log x+O(1)\) 给出，较高幂总计 \(O(d)\)。这量化了[有理伸缩构造](gamma_ein_rational_filter_zh.md)在近线性区间上无法消除的分母成本。
