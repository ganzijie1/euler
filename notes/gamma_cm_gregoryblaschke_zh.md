# 不限制项数的中心分子下界

在[任意长度定理](gamma_cm_gregoryalllength_zh.md)中，舍去非零项数限制。改设
\[
 C_n(1)\ne0,\quad \log(2+\|C_n\|_1)\le n^{\beta+o(1)},\quad
 B/A=n^{o(1)},\qquad 0\le\beta<1/3 ,
\]
其中 A,B 为非零项下标的最小值和最大值，\(B\le n^{O(1)}\)。则
\[
 \log\operatorname{den}(S_{n+1}(C_n))
 \ge (1/3-\beta-o(1))n\log n.
\]

## 幂矩零点的调和权重

令 \(F(z)=\sum c_a(a/B)^z\)。在半平面 \(\Re z>-R\) 上有 \(|F|\le\|C_n\|_1(B/A)^R\)。将半平面用 \(w=z/(z+2R)\) 映到单位盘。由 Jensen 不等式及 \(|F(0)|\ge1\)，
\[
 \sum_{k\ge1:\ M_k=0}\log(1+2R/k)
 \le\log\|C_n\|_1+R\log(B/A).
\]
因此取 \(R=n^{\beta+\epsilon}\)，有
\(\sum_{k\ge R,\ M_k=0}1/k=o(\log n)\)。

## 各段损失

取 \(R\le k\le n^{1/3-\epsilon}\)。对每个 k，区间
\((n/(k+1),n/k]\) 长为 \(y=n/(k(k+1))\)。由 [Brun–Titchmarsh 不等式，§12.1](https://archimede.pages.math.cnrs.fr/tme-emt-wiki/_downloads/7c45357d156132d1bf94ff51ee6d5c75/tme-emt-wiki.pdf#page=67) 取模数 1，素数个数至多 \(2y/\log y\)，故该段 \((k+1)\log p\) 的总和为 \(O(n/k)\)。所有零幂矩段合计损失为 \(o(n\log n)\)。其余各段按前篇的整数乘积估计即可。

## 允许任意支撑的一个推论

若 \(1\le A\le B\le n+1\)，\(C_n(1)\ne0\)，且
\(\log(2+\|C_n\|_1)=n^{o(1)}\)，仍可用同一方法估计，但零点权重上界可达 \((1/2+o(1))\log n\)，超过已有的 \(1/3\) 个主项。对任意支撑目前不能由上式得到正的统一系数。

## 对所有指数小候选的定量必要条件

固定 \(\eta>0,\ T>0,\ \deg C_n\le n,\ C_n(1)\ne0\)。若
\[
 \|t^{n+1}C_n(1-1/t)\|_{[0,1]}\le e^{-\eta n},\qquad
 \log\operatorname{den}(S_{n+1})\le Tn ,
\]
则
\[
 \log\|C_n\|_1\gg_{\eta,T}(n/\log n)^{1/3}.
\]
证明先由[端点消失](gamma_cm_gregorysign_zh.md)得到 \(A\ge c_\eta n\)，因为在 \(t=1\) 的消失阶正是 \(A-1\)。此步只用 P 的整系数性质。因此 \(B/A\le 2/c_\eta\)。

取 \(K=\lfloor(n/\log n)^{1/3}\rfloor,\ R=\lambda K\)，固定 \(0<\lambda<1/2\)。若 \(\log\|C_n\|_1\le R\)，则按前文对零点计数，\(R\le k\le K\) 的零幂矩段损失至多 \(O_\eta(n)\)，其中常数不依赖 \(\lambda\)。非零幂矩段及端点损失为
\(O(K^2R+K^3\log n)=O(n)\)。由素数定理对固定比例区间部分求和，这些段的理想总贡献为 \(n\log(1/\lambda)+o_\lambda(n)\)。取 \(\log(1/\lambda)\) 充分大，即与分母上界矛盾。

特别地，假设对数条件成立，P 不变号，且分母乘绝对误差趋零，则由[不变号积分下界](gamma_cm_gregoryalllength_zh.md)可取某个绝对常数 T。因此只要另有固定指数的范数节省，上述系数下界就不可避免。
