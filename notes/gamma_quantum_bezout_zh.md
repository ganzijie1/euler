# 用伴随矩阵的本原行表示 1 的代价

取[快速逼近判据](gamma_quantum_fastrow_zh.md)中的三个整数行。对固定非零整数 b 考察有限支撑列 \(v_j\in\mathbb Z^3,\ j\ge N\)，满足
\[
 \sum_{j\ge N} B_j v_j=b .
\]
则其最小绝对值和满足
\[
 \log\min\sum_{j\ge N}\|v_j\|_1
 =\log(N!)+N\log4+O_b(\sqrt N).
\]

## 先压缩到单个模数

置 \(D=\sum D_jv_j,\ A=\sum A_jv_j,\ V=\sum\|v_j\|_1\)。由[逐素数检验](gamma_quantum_dualplaces_zh.md)有
\[
 N!\mid D,\qquad A+T_N b+C_N D\equiv0\bmod (N-1)! .
\]
第二式需要把不同阶的同余合并。对 \(j\ge N\)，\(T_j-T_N\) 是 \(N!\) 的倍数，且
\[
 (C_j-C_N)D_j
 =\left(2\sum_{i=N+1}^j\frac1i+\sum_{i=N}^{j-1}\frac1i\right)D_j
\]
的各分量都被 \((N-1)!\) 整除，因为 \(j!\mid D_j\)。这就避免直接清全部调和数的分母。

用[两种误差尺度](gamma_quantum_fastrow_zh.md)，有
\[
 |b-D/e|+|A+\operatorname{Ein}(1)D|
 \le V\,4^{-N}e^{\sqrt{2N}} N^{O(1)} .
\]
若 D 非零，第一项已至少为 \(N!/e-|b|\)。若 D 为零，则
\[
 A\equiv-b\sum_{i=0}^{N-2}(-1)^i i!\pmod{(N-1)!}.
\]
对固定 b 右边的代表元模长为 \((|b|+o(1))(N-2)!\)，故第二项也有足够大的下界。

## 只取第 N 阶的构造

记 \(M_N=N!N\)，选整数 \(a\equiv-bT_N\bmod M_N\)，使 \(|a|\le M_N/2\)。令
\[
 v_N=-F_N(1)(a,b,0)^\top/M_N .
\]
因前两列满足同余，所得列为整数，且 \(B_Nv_N=b\)。由前两列大小，这给出 \(N!4^N e^{\sqrt{2N}}N^{O_b(1)}\) 的上界。

若还要求 \(D=0\)，上面的单阶构造仍然适用。这时由较快的误差
\[
 |A+gb|\le V\,4^{-N}e^{-\sqrt{2N}}N^{O(1)}
\]
得到更精确的最小对数 \(\log(N!)+N\log4+\sqrt{2N}+O_b(\log N)\)。不加 D 限制时，目前两边界在平方根项上符号相反。
