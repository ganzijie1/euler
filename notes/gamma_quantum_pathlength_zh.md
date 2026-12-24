# 分阶表示所需的末端下标

对[变阶判据](gamma_quantum_stair_zh.md)，令 \(K(N)\) 为能成功表示 1 的最小末端下标，若不存在则取无穷。沿成功且趋于无穷的 N，
\[
 K(N)\ge (1/2-o(1))N^2\log^2 N .
\]
若 \(\gamma\) 无理，则沿某个无穷子列还有
\[
 K(N)\le (2+o(1))N^2\log^2 N.
\]

## 必要的长度

写
\(y=\sum_{j=N}^K H_j v_j=(a,1,d)^\top\)。
则 \(N!\mid d\)。沿任何成功序列有 \(|a+g+\gamma d|\to0\)，由 \(0<g<1\) 知充分大时 \(d\ne0\)。另一方面，使用伴随矩阵第二、三行的关系
\[
 \|B_j-D_j/e\|_\infty\ll j^{O(1)} XZ\ll j^{O(1)}e^{\sqrt{2j}+o(\sqrt j)}
\]
即得 \(|1-d/e|\le e^{\sqrt{2K}+o(\sqrt K)}\)，其中用到 \(h(j)/j\to1\)，由 Stirling 公式立即得到。因此 \(\log(N!)\le\sqrt{2K}+o(\sqrt K)\)。

## 若欧拉常数无理

取互素整数 \(p,q\)，\(q\to\infty\)，使 \(|\gamma-p/q|\le q^{-2}\)。记 \(L_N=\operatorname{lcm}(1,\ldots,N)\)。令 N 为满足
\[
 q\ge L_N M_N e^{3\sqrt N}
\]
的最大整数。由 \(M_N=(N!)^2/h(N)!\)，\(\log L_N=O(N)\) 及 \(h(N)\sim N\)，知 \(\log q=(1+o(1))N\log N\)。因 \(C_N\) 的分母整除 \(L_N\)，数 \(p/q-C_N\) 的既约分母 \(q'\) 至少为 \(q/L_N\)，至多为 \(qL_N\)：若 \(C_N\) 分母为 b，则 q 整除 \(b q'\)。

因此可取 \(0\le t<q'\) 和整数 s 使得
\[
 \left| (g-T_N)/M_N+s+(\gamma-C_N)t\right|
 \le 1/q'+q'/q^2\le 2L_N/q .
\]
按变阶证明取对应的 y，有 \(|\ell y|\le2e^{-3\sqrt N}\)，由叉积下界这足以保证首端实系数不超过 1。并有
\[
 |d|=M_N t\le e^{(2+o(1))N\log N},\qquad
 |a|\le 1+g+|\gamma d|.
\]
首端实向量可选为 \(\|w_N\|_\infty\le e^{-(3-\sqrt2+o(1))\sqrt N}\)，但直接乘 \(H_N\) 的范数仍需估计。由三行的叉积表示，\(\|H_N\|\le e^{(2+o(1))N\log N}\)，因此余向量 z 也满足同一上界。在 L 核上的逆有
\[
 \|H_K^{-1}z\|\le e^{-\sqrt{2K}+O(\log K)}\|z\|.
\]
取任意固定 \(\epsilon>0\) 及 \(K=\lceil(2+\epsilon)N^2\log^2 N\rceil\) 即可，最后逐次缩小 \(\epsilon\)。

## 有限的纯整数实现

[整数程序](verify_gamma_quantum_path.py)对指定 N 和 K 使用
\[
 R=N^{10}H_NH_N^\top+K^{10}H_KH_K^\top .
\]
对 \(y=(-T_N+M_Ns-C_NM_Nt,1,M_Nt)^\top\)，\(y^\top R^{-1}y\) 等于两个实端系数向量的标准化平方和最小值。以这个二次型在 s、t 所在的二维格上作 Gauss 约化和最近平面取整。如果试出的 y 代价太大，程序只报告本次未获证书。否则从末端起将剩余向量系数舍入到相邻转移分母的倍数，分别检查每阶的界并用整数重新求和。

已通过的 \((N,K)\) 有 \((6,32),(10,80),(12,200),(16,700),(20,2600),(24,4800),(28,8600)\)。其中 \(N=20,24,28\) 在 \(K=1600,3000,5000\) 的对应试验分别超过所用代价上限。这些不是最短长度证明。
