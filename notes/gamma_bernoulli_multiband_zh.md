# 同时消去多个素数幂区间

仍取 [平方根区间](gamma_bernoulli_primeband_zh.md) 的 \(N=\lceil e^{100}m\rceil,\ k=\lceil m/8\rceil\)。取任意固定整数 \(D\ge1\)，令 \(S\) 为以下素数区间的并集
\[
 N^{1/(j+1)}<p\le2 N^{1/(j+1)},\qquad 1\le j\le D.
\]
可用奇数节点 \(n\le N\) 同时消去 \(S\) 中所有对数，仍有误差 \(0<E<e^{-1.8m}\) 和整数质量及常数项。

## 原始频率

令 \(Q_p=p^{\lfloor\log_p N\rfloor}\)。在第 \(j\) 段中，充分大时 \(Q_p=p^j\)，故 \(\sum_{p\in S}Q_p=o(N)\)。将前文 \(R_p(z)\) 的步长改为 \(Q_q\)。按平移起点 \(a\) 模 \(Q_p\) 分组，取整数
\[
 v_a=\sum_i [z^i]R_p(z)\sum_{\ell=1}^j \mathbf1_{p^\ell\mid a+2i}.
\]
对本原 \(Q_p\) 次单位根 \(\zeta\)，每个较低频率部分求和为零，故
\[
 \sum_{a\bmod Q_p}v_a\zeta^a=R_p(\zeta^{-2}).
\]
右边的绝对范数为 \(p^{k+|S|-1}\)。于是
\[
 g_p=\gcd_a v_a\mid p^{\lfloor(k+|S|-1)/\varphi(Q_p)\rfloor}.
\]
取奇数起点代表时只需长 \(2Q_p\) 的区间。各系数绝对值至多 \(D2^{k+|S|-1}\)。沿用 Bézout 组合法，消元项的绝对值仍小于 \(e^{-12m}\)。此外
\[
 \sum_{p\in S}\frac{\log p}{\varphi(Q_p)}=\log2+o(1)
\]
因为 \(j\ge2\) 的固定段贡献趋零。其余证明同前。
