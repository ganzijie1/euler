# 固定比例窗口中稀疏调和和的分母

固定 \(0<\lambda<1,\ \epsilon>0\)。设整数权重支撑在 \([\lambda N,N]\)，非零节点数 \(m\le N^{13/15-\epsilon}\)，高度至多 \(N^C\)，质量 \(s\ne0\)。则
\[
 \log\operatorname{den}\left(\sum w_nf_n\right)\gg_\lambda N .
\]
因而若要求调和项为整数，在多项式高度下必须至少有 \(N^{13/15-o(1)}\) 个非零节点。结论不需要乘积一或前缀非负。

## 莫比乌斯反演

令 \(a=\lambda/2,\ K=\lfloor 1/a\rfloor\)。对 \(x\ge aN\) 记
\[
 W(x)=\sum_{n>x} w_n,\qquad F(x)=\sum_{j\le K}W(jx)/j .
\]
由于 \(W\) 在 \(N\) 及以上为零，
\[
 W(x)=\sum_{k\le K}\frac{\mu(k)}k F(kx).
\]
在 \([aN,\lambda N)\) 左端函数恒为 \(s\ne0\)。故 \(E=\{x\in[aN,N]:F(x)\ne0\}\) 满足
\[
 (\lambda-a)N\le |E|\sum_{k\le K}|\mu(k)|/k.
\]
函数 \(F\) 至多有 \(Km\) 个跳点，皆来自 \(n/j\)。在每段非零常值区间，\(K!F\) 是一个大小至多 \(O_{\lambda,C}(N^{C+1})\) 的非零整数。

## 素数采样

以下用 [Gafni–Tao 对短区间素数定理的说明](https://arxiv.org/pdf/2505.24017)，任意固定 \(2/15<\theta<1\) 时，在密度一的起点上，\(\sum_{x\le n<x+x^\theta}\Lambda(n)\sim x^\theta\)。取 \(\theta<2/15+\epsilon\)。将 \(E\) 中每个常值区间右端截去 \(2N^\theta\)，短区间便不跨出该段。总损失为 \(O_\lambda((m+1)N^\theta)=o(N)\)。再删去素数定理的例外集，剩余测度仍 \(\gg_\lambda N\)。取整起点版本也可以逐个整数计数。

在剩余起点上对短区间的冯·曼戈尔特和积分，下界为常数倍 \(N^{1+\theta}\)。每个整数被计入的起点长度至多 \(N^\theta+1\)，故 \(E\) 中的权重和至少为常数倍 \(N\)。高次素数幂总权重为 \(o(N)\)，跳点和端点也只损失 \(O_\lambda((m+1)\log N)=o(N)\)。

记 \(R=\sum w_nf_n\)。对留下的素数 \(p\)，\(p^2>N\)，不整除任何活动节点。逐项取 \(p\) 倍，有 \(pR\equiv F(p)\pmod p\)。每个常值段中整除 \(K!F\) 的素数对数之和为 \(O_{\lambda,C}(\log N)\)，合计仍是 \(o(N)\)。故剩余素数全整除既约分母，证明完毕。

同一论证允许更高的权重，只需 \(m\log(2+\max|w_n|)=o(N)\)。[此前的整数投影构造](gamma_bernoulli_linearprefix_zh.md)允许稠密支撑，未被这一结果排除。

## 加入 RH 的均方估计

在 RH 下可以改成 \(m\le c_\lambda N/\log^2 N\)，其中 \(c_\lambda>0\) 充分小。用 [Selberg 积分估计](https://www.rnta.eu/SecondRNTA/4Zaccagnini-Campanini.pdf#page=2)，取 \(\delta=B\log^2 N/N\)。在 \([aN,N]\) 上分成固定个二进块，有
\[
 \int_{aN}^N|\psi(x+\delta x)-\psi(x)-\delta x|^2dx
 \ll_\lambda N^2\delta\log^2 N.
\]
短区间增量小于 \(\delta x/2\) 的起点测度至多为 \(O_\lambda(N/B)\)。先将 \(B\) 取为足够大的常数，再取 \(c_\lambda\) 足够小，使截去的总长度 \((Km+1)\delta N\) 与例外测度之和小于 \(E\) 的测度下界的一半。按上面同样的积分计数即可。

## 即使节点稠密也可约束总变差

额外假设 \(\max_x|W(x)|=o(N)\)。若 \(R\) 为整数，则
\[
 \sum|w_n|\ \ge\ |s|N^{13/15-o(1)},\qquad
 \text{在 RH 下}\quad\sum|w_n|\gg_\lambda |s|N/\log^2 N .
\]
设 \(D=\sum_{k\le K}|\mu(k)|/k\)。反演给出集合 \(\{|F|\ge |s|/D\}\) 的测度至少为 \((\lambda-a)N/D\)。在一段长度至多 \(h\) 的右邻域内，各跳点绝对跳幅之和记为 \(V_h(x)\)，计入两端。由于 \(F\) 的总变差至多为 \(H_K\sum|w_n|\)，有
\[
 \int_{aN}^N V_h(x)\,dx\le h H_K\sum|w_n|.
\]
取无条件的 \(h=N^\theta\) 或在 RH 下取 \(h=B\log^2N\)。若总变差小于充分小的常数倍 \(|s|N/h\)，则在正比例的起点上同时有 \(|F(x)|\ge|s|/D,\ V_h(x)<|s|/(2D)\)，且相应短区间包含素数。最后一点可忽略含高次素数幂的区间，或对全部好起点积分后扣除高次幂。截去 \(N\) 附近长度 \(h\) 的尾段。

此时即使素数 \(p\) 是跳点也可使用左右值的平均 \(F^\circ(p)\)。因为 \(f_n\) 的末项权重为一半，恰有 \(pR\equiv F^\circ(p)\pmod p\)。它的绝对值至少为 \(|s|/(2D)\)，而 \(2K!F^\circ(p)\) 是 \(o(N)\) 的整数，不可能被 \(p\ge aN\) 整除。矛盾。
