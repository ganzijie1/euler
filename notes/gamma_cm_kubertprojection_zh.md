# 用有限个素数把平均值上界推到更小的分母

设[奇分布](gamma_cm_kubertcommute_zh.md)在固定开区间 \(I\) 的有理点上有界，界为 \(B\)。取平方自由数 \(M\) 使 \(\varphi(M)+1<|I|M\)。对 \(M\mid q\) 有
\[
 A(q)\le C_M\left(B+\sum_{\substack{d\mid M\\d>1}} A(q/d)\right).
\]

对 \(x\) 在 \(q\) 分网格上，考察 \(u_j=f(x+j/M),\ j\bmod M\)。令 \(P_p\) 为对步长 \(M/p\) 的平移子群作均值。由分布公式，
\[
 v_j=\left(\prod_{p\mid M}(1-P_p)u\right)_j
 =\sum_{d\mid M}\frac{\mu(d)}{d} f(dx+dj/M).
\]
\(v\) 的加法频率只在模 \(M\) 的单位上。连续 \(\varphi(M)\) 项决定其余各项，由有限 Vandermonde 逆，放大至多固定常数。取这些连续项使 \(x+j/M\in I\bmod1\)，则 \(d=1\) 部分受 \(B\) 控制。故
\[
 |f(x)|\ll_M B+\sum_{d\mid M,\,d>1}\sum_{j\bmod M}|f(dx+dj/M)|.
\]
对 \(x\) 取平均即得。

迭代时每下降一次至少将分母减半，故
\[
 A(q)\le O_M(q^{c_M})\left(B+\max_{d\mid q,\ M\nmid d}A(d)\right).
\]
也可以先取有限素数集 \(\mathcal P\)，允许其中所有满足上述宽度的子集依次使用，常数仍固定。令 \(R_d=\prod_{p\mid d,\, p\in\mathcal P}p\)。只需对满足
\(\varphi(R_d)+1\ge |I|R_d\) 的边界分母给出多项式界，即可在[交换测试](gamma_cm_kubertcommute_zh.md)中得到同样的结论。边界分母可能仍很大，这一步没有给出它们的无条件上界。
