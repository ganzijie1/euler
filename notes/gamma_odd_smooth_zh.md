# 光滑整数的共同截断与短关系

取 \(X=2^k\to\infty,\ Y=\exp(\sqrt{\log X\log\log X})\)，令 \(\mathcal T\) 为 \([X,2X]\) 内素因子均不超过 \(Y\) 的整数，\(K=|\mathcal T|\)。对每个 \(T\in\mathcal T\)，取[奇数矩的截断](gamma_odd_denominator_zh.md)
\[
 A_T=H_{T-1}+1/(2T)+\sum_{j=1}^{\lfloor\pi T\rfloor}\frac{B_{2j}}{2jT^{2j}} .
\]
所有 \(A_T\) 都是有理数，且 \( |A_T-\gamma-\log T|\ll X^{-1/2}e^{-2\pi X}\)。

## 共同分母与维数

有 \(K\ge X\exp(-O(\sqrt{\log X\log\log X}))\)。取 \(r=\lfloor\log X/\log Y\rfloor\)，从 \([Y/2,Y]\) 内选 \(r\) 个不同素数，乘积再乘适当的二次幂落入 \([X,2X)\)。所得整数互异，故由二项式计数与素数定理得所述下界。

令 \(U=\prod_{p\le Y}p^{\lfloor\log_p(2X)\rfloor}\)，则 \(T\mid U\)。取 \(D=U^{2\lceil2\pi X\rceil}\operatorname{lcm}(1,\ldots,\lceil 20X\rceil)^3\)。按 von Staudt–Clausen 定理，所有 \(DA_T\) 都是整数，而且 \(\log D\le X\exp(O(\sqrt{\log X\log\log X}))\)。

令 \(W\) 为 \(\exp(Y^C)\) 以内的整数向量 \(z\) 满足
\[
 \sum_T z_T v_p(T)=0\quad (p\le Y),\qquad \sum_T z_T A_T\in\mathbb Z
\]
的有理张成空间。对任意固定 \(c>0\)，取充分大的固定 \(C\)，则
\[
 \dim W\ge K(1-Y^{-c}).
\]
令 \(H=\lfloor\exp(Y^C)\rfloor\)。在 \([0,H]^K\) 的整数点上，按各素数行的取值以及 \(\sum z_T DA_T\bmod D\) 分类。至多 \(D(1+KH\log_2(2X))^{\pi(Y)}\) 类。最大一类内差向量均符合条件。若差空间维数为 \(d\)，则在某 \(d\) 个坐标上的投影为单射，该类大小至多 \((H+1)^d\)。取对数代入上述估计即证。

## 两个剩余方向

写 \(S(z)=\sum z_T,\ A(z)=\sum z_T A_T\)。每个生成元满足
\[
 |S(z)\gamma-A(z)|\le e^{-(2\pi-o(1))X},\quad
 |S(z)|\le e^{X^{o(1)}}.
\]
任意两个生成元对应的投影行列式为整数，绝对值小于 1，故 \((S,A)(W)\) 的维数至多为 1。若强行另加 \(S=0\)，同样的分类只增加 \(1+KH\) 倍类数，全部短生成元自动满足 \(A=0\)。因此接近满维的估计本身与投影维数为零相容。若无穷多个 \(X\) 能得到实误差非零的这种生成元，就会推出 \(\gamma\) 是 Liouville 数。

还有一个结构性陷阱。若仅用上面计数时选出的节点，每个节点恰含 \(r\) 个奇素因子。奇素数行相加就迫使 \(rS=0\)。取全部光滑节点可避开这个特定障碍。例如 \(X,2X\) 两个节点已有完全加性行的整数核元素，系数 \(k+1,-k\)，其首坐标为 1。调和与 Bernoulli 分母的共同处理仍是单独条件。

