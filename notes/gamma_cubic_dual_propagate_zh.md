# 从一个最小公倍数向上递推

取 \(J=\lceil 10\log R\rceil\)，\(d=\lceil\log_2(2J)\rceil,\ B=4^d\)。若实数 \(\lambda\) 满足
\[
 \|\lambda/d_m\|\le\eta,\quad d_m=4m(m+1)(2m+1),\quad
 R/4\le m\le 2^dR,\qquad
 \eta\le 1/(1000J^3),
\]
且 \(\lambda=\lambda_0+t\)，其中 \(L_R\mid\lambda_0,\ |t|\le R^2\)，则充分大时
\[
 2L_{2R}\mid\lambda_0 .
\]
这里 \(L_X=\operatorname{lcm}(1,\ldots,\lfloor X\rfloor)\)。这去掉了[少量例外素数证明](gamma_cubic_dual_sparse_zh.md)的个数限制，起点仍需假定 \(L_R\mid\lambda_0\)。

## 二进递推

令 \(\delta=\eta+8/R\)。由下标范围有 \(\|\lambda_0/d_m\|\le\delta\)。定义
\[
 E_i=\max_{1\le n\le 2^i R}\|4^i\lambda_0/n\|.
\]
有 \(E_0=0\)。在第 \(i\) 层只需考虑 \(n>R\) 的情形。若 \(n=2m\)，有界 \(2E_{i-1}\)。若 \(n=2m+1\)，用
\[
 \frac1{2m+1}=\frac1{4m}+\frac1{4(m+1)}-\frac1{d_m}
\]
且 \(m,m+1\le2^{i-1}R\)，得到 \(E_i\le 2E_{i-1}+4^i\delta\)。所以 \(E_d\le2B\delta<1/(2J)\)。

## 同一余数

令 \(K=B\lambda_0\)。固定 \(n\le2R\)，将 \(K\) 模 \(jn\) 的中心代表记作 \(r_j\)，其中 \(1\le j\le J\)。由 \(E_d\) 的界有 \(|r_j|<n/2\)。全部 \(r_j\) 模 \(n\) 同余，所以彼此相等。又 \(L_J\mid K\)，因此公共余数被 \(L_J\) 整除。由于 \(L_J>2R\)，只能为零。故 \(L_{2R}\mid B\lambda_0\)，得到全部奇素数幂所需的整除性。

取 \(m\) 为不超过 \(R\) 的最大二次幂。若 \(2m+1>2R\)，则 \(R=m\)，此时改取 \(m-1\) 作为测试下标。两种情况下 \(d\) 对应分母的奇部都整除 \(L_{2R}\)，二进赋值恰为 \(v_2(m)+2\)。故 \(\lambda_0/d_{\rm test}\) 的分母至多为 4，距离最近整数小于 \(1/4\)，必为整数。这就恢复了 \(2L_{2R}\) 所需的全部二次幂。
