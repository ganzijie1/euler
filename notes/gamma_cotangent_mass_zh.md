# 直接逼近欧拉常数的分圆线性形式与局部赋值

取 \(p\ge5,\ P=p^h,\ N_j=1+pj\)。对偶数 \(k\ge2\) 令
\[
 A_{h,k}=\frac1{p^k k!}\sum_{j=0}^{k}(-1)^{k-j}
 \binom kj N_j^kY_{PN_j}.
\]
固定 \(h\) 后，这给出只用下标随 \(k\) 线性增长的分圆对数及 \(\pi\) 的代数线性组合。总权重为 1。存在绝对常数 \(C\)，使得
\[
 |A_{h,k}-\gamma|\le (C/(pP))^k.
\]
因此对充分大的固定 \(P\) 有几何收敛。权重最小公分母恰为 \(p^k k!\)，因为第零项分子为 1。

## 实端估计

次数为 \(k\) 的多项式 \((1+pj)^k\) 的第 \(k\) 阶差分为 \(p^k k!\)，所有 \(1/M^l,\ 1\le l\le k\) 项精确消失。将[一致余差](gamma_cotangent_fast_zh.md)取到 \(k\) 阶，以绝对值求和得
\[
 |A_{h,k}-\gamma|\ll \frac{2^k(C_0 k)^k}{(pP)^k k!}.
\]
这给出结论。令 \(h\to\infty,\ k\to\infty,\ k=o(\log P)\)，则首个未消去的矩对应 \(k+2\)，且
\[
 A_{h,k}-\gamma\sim
 \frac{2(B_{k+2}-1)\zeta(k+2)}{(k+2)p^k k!P^{k+2}}
 \int_0^1(-\log x)(1-x^p)^k\,dx .
\]
积分等于 \(\sum(-1)^j\binom kj/N_j^2\)，量级为 \(k^{-1/p}\log k\)，由 Beta 积分或代换 \(x=k^{-1/p}y\) 得到。与[零总量构造](gamma_cotangent_fast_zh.md)相同，余差相对首项至多 \(P^{-2}\exp(O_p(k))\)。

## 局部端

将有限对数形式的 \(\log(-1)\) 送到零，其余纯分圆对数按 Iwasawa 对数计算，记作 \(A_{h,k,p}\)。令 \(Q=p^{h-1+k}k!\)。由第一项与其他项的[惯性差值](gamma_cotangent_inertia_zh.md)，对 \(1\le r<h\)，\(v_p(\chi(\sigma)-1)=r\) 的惯性元素有
\[
 v_p\big((\sigma-1)Q A_{h,k,p}\big)=r+\frac{1-p^{1-r}}{p-1}.
\]
故对每个固定 \(h\ge2\) 和每个 \(b\in\mathbb Q_p\)，
\[
 v_p(A_{h,k,p}-b)\le 2-h-k-v_p(k!).
\]
实端几何收敛可与局部范数指数增长同时出现。

## 权重分母在 \(p\) 处的最小代价

考虑所有有限支撑有理权重，要求
\[
 \sum w_N f(1/N)=f(0)\quad(\deg f\le k).
\]
若下标限于 \(N\equiv1\bmod p\)，则权重公分母的最小 \(p\) 赋值为 \(k+v_p(k!)\)。上界由本文的差分得到。下界取
\(f(t)=\binom{(t-1)/p}k\)，在每个输入处都是 \(p\) 进整数，但在零点赋值为 \(-k-v_p(k!)\)。

若放宽到 \(p\nmid N\)，最小赋值恰为
\[
 E_p(k)=\sum_{r\ge1}\left\lfloor\frac{k}{\varphi(p^r)}\right\rfloor
 =\frac{p}{(p-1)^2}k+O_p(\log(2k)).
\]
取不被 \(p\) 整除的正整数从小到大为 \(n_0,n_1,\ldots\)。每 \(\varphi(p^r)\) 个连续下标在模 \(p^r\) 下遍历全部单位，倒数也一样。故 \(\prod_{i<k}(t-1/n_i)\) 在任意单位处赋值至少 \(E_p(k)\)，而在零处取单位。这给出下界。反向在前 \(k+1\) 点上用 Lagrange 插值。每个分母上模 \(p^r\) 与该点相同的其他点至多有 \(\lfloor k/\varphi(p^r)\rfloor\) 个，故达到下界。
