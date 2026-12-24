# 消去 Gompertz 常数后可取的最小欧拉常数系数

取[正积分](gamma_mixed_division_zh.md) \(A_j\)，有 \(A_j-jA_{j-1}=\gamma-H_j\)。对 \(n\ge2,\ 1\le h\le n\)，在 \(A_{n-1},\ldots,A_{n+h}\) 的整数线性组合中要求 Gompertz 常数的系数为零。所有这种组合恰能写成
\[
 \sum_{j=n}^{n+h}w_j(A_j-jA_{j-1})=B\gamma-C,\quad
 B=\sum w_j,\quad C=\sum w_j H_j,\qquad w_j\in\mathbb Z.
\]
因为相邻差消去阶乘系数，按次数从高到低消元后 \(A_{n-1}\) 的系数必为零。

## 最小系数

令 \(L=\operatorname{lcm}(n+1,\ldots,n+h)\)，\(d=\operatorname{den}H_n\)。固定 \(B\) 后可取的 \(C\) 恰好为
\(BH_n+L^{-1}\mathbb Z\)，因为相邻调和数的差为 \(1/j\)。故要求 \(C\) 为整数时，最小正 \(B\) 为
\[
 B_*=\frac d{\gcd(d,L)}.
\]
对任意 \(B_*\) 的倍数，所有整数 \(C\) 均能取到。对 \(h/n\to\alpha\in[0,1]\)，有
\[
 \lim\frac{\log B_*}{n}=\sum_{k=1}^\infty
 \left(\frac1k-\frac{1+\alpha}{k+1}\right)_+.
\]
事实上，由[调和数分母估计](gamma_factorial_rare_zh.md)，可以将 \(d\) 换为 \(\operatorname{lcm}(1,\ldots,n)\)，对数只改变 \(o(n)\)。高次素数幂的贡献也是 \(o(n)\)。首幂素数未被覆盖恰好要求 \(\lfloor(n+h)/p\rfloor=\lfloor n/p\rfloor=k\ge1\)。对固定 \(k\) 用素数定理，再用 \(p\le n/K\) 控制 \(k\ge K\) 的剩余项即可。

## 临界区间的精确公式

当 \(n/2\le h\le n\) 时
\[
 B_*=\prod_{(n+h)/2<p^a\le n} p .
\]
任何不超过 \(h\) 的素数幂在长度 \(h\) 的区间中都有倍数。介于 \(h\) 和 \((n+h)/2\) 之间的素数幂可取两倍。剩余的 \(p^a\) 在 \(1,\ldots,n\) 中仅有自身是其倍数，故 \(v_p(H_n)=-a\)，而 \(p^{a-1}\le h\)。由此得到公式。尤其是充分大时使 \(B_*=1\) 的最小 \(h\) 恰好为 \(2P(n)-n\)，其中 \(P(n)\) 是不超过 \(n\) 的最大素数幂。

[精确计算](../check_gamma_factorial_window.py)对 \(1\le n\le512\) 的 66048 组临界区间进行了检验。

## 实现指定系数的最小代价

令 \(m=n+h\)，\(B>0\) 为 \(B_*\) 的倍数，\(C\in\mathbb Z,\ C\le BH_n\)。记
\[
 v=\frac{BH_n-C}{H_m-H_n},\qquad J=nB+(n+m)v.
\]
则实现 \(B\gamma-C\) 的原始 \(A_j\) 系数绝对值之和的最小值为
\[
 J+O(J/n+n^3).
\]
这里要求形式上的两个系数分别相等。

先考察 \(\sum j|w_j|\)。允许实数权重时，\(w_n=B+v,\ w_m=-v\) 给出 \(J\)。对偶函数
\(f_j=n-(n+m)(H_j-H_n)/(H_m-H_n)\)
满足 \(-j\le f_j\le j\)，因为 \(f_n=n,\ f_m=-m\)，且相邻下降量至少为 \((n+m)/(m(H_m-H_n))>1\)。故 \(\sum j|w_j|\ge\sum f_j w_j=J\)。

将 \(v\) 换为最近整数后，\(B\) 保持不变，\(C\) 的差值属于 \(L^{-1}\mathbb Z\)，绝对值小于 1。表示为 \(\sum_{n<j\le m}t_j/j\)，每个 \(t_j\) 先模 \(j\) 化到 \([0,j)\)，再用 \(j=m\) 的一项抵消剩余的整数差。所有 \(|t_j|\) 的和为 \(O(n^2)\)。相邻差修正后代价增加 \(O(n^3)\)。最后从 \(w_j\) 转回 \(A_j\) 的系数，绝对值之和与 \(\sum j|w_j|\) 的差至多 \(\sum |w_j|\)，得证。对 \(h\le(1-\epsilon)n\) 有 \(B\ge\exp((\epsilon/2+o(1))n)\)，于是相对误差为 \(O(1/n)\)。

## 完整区间的小系数

取 \(h=n\)，固定 \(B\ne0,C\in\mathbb Z\)，记 \(K_n\) 为实现这些系数的最小原始代价。则
\[
 n^{28/15-o(1)}\le K_n\ll_{B,C}n^2\log n .
\]
上界可用如下公式实现。每个 \(i\le n\) 取最小的二次幂 \(a_i\) 使 \(j_i=a_i i>n\)，则 \(j_i\le2n\)，且 \(H_n=\sum_{i\le n}a_i/j_i\)。从 \(w_n=B\) 出发，用相邻差修正 \(-BH_n+C\)，所需权重绝对值和至多
\(|B|+2|B|\sum_i a_i+4n|C|=O_{B,C}(n\log n)\)。

下界记 \(U_j=\sum_{k\ge j}w_k\)，若 \(\sum|w_j|>n/4\) 已经足够。否则对 \(n<q<2n\) 的素数，\(qC\equiv U_q\bmod q\)，故 \(U_q=0\)。对 \(3n/4<p<4n/5\) 的素数，\(2pC\equiv2B+U_{2p}\bmod p\)，故 \(U_{2p}=-2B\)。

取 \(y=\lceil n^{2/15+\epsilon}\rceil\)。由 [Guth–Maynard 推论 1.4](https://arxiv.org/pdf/2405.20552#page=3)，对 \(3n/4<x<4n/5-2y\) 中除去 \(o(n)\) 个整数起点，\((x,x+y]\) 和 \((2x+2y,2x+3y]\) 均有素数，分别记作 \(p,q\)。贪心取出 \(\gg n/y\) 个起点使区间 \([2x,2x+3y]\) 彼此不交。每段中 \(U\) 的变差至少 \(2|B|\)，故 \(\sum |w_j|\gg |B|n/y\)。转到原始系数至少再乘 \(n-1\)，即得下界。
