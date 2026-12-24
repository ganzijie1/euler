# 首个非零矩控制系数高度与有效分母

沿用[积分表达式](gamma_ein_shift_cut_zh.md)。设 \(F(t)=B+\sum_{j=1}^m c_j t^j\) 非恒定，记
\(k=\min\{j\ge1:c_j\ne0\}\)，\(D=m-k+1\)，\(H=\max_{j\ge1}|c_j|\)。则
\[
 \prod_{p\le D}p\mid k c_k,\qquad
 \vartheta(D)\le\log(mH).
\]
这里 \(\vartheta\) 是素数对数和。事实上有截断整性
\[
 F(-\log(1-Z))\equiv P(1-Z)\pmod {Z^{m+1}}.
\]
取 \(p\le D\)，看 \(Z^{k+p-1}\) 的系数。在 k 个 \(\sum_{i\ge1}Z^i/i\) 的乘积中，要出现含 p 分母只能恰取一个 \(i=p\)，其余全为 1。更高次幂中所有 i 都小于 p。因此该系数模 \(\mathbb Z_p\) 等于 \(k c_k/p\)，证明整除性。这里甚至无需对数相消。

## 对次指数高度的结论

若 \(\log H=o(m)\)，则 \(D=o(m)\)，于是
\[
 \operatorname{den}(T)\mid\operatorname{lcm}(k,\ldots,m)
 \mid \binom mD\operatorname{lcm}(1,\ldots,D),\qquad
 \log\operatorname{den}(T)=o(m).
\]
第二个整除关系由每个素数幂计数得到。窗口内 \(p^j\) 的倍数至少有 \(\lfloor D/p^j\rfloor\) 个，且从 D 以上到窗口内最大 p 幂的每个层级都至少贡献一个。最后用 \(\binom mD\le(em/D)^D\)。若 \(H\le m^C\)，则 \(D=O_C(\log m)\)，有效分母对数至多 \(O_C((\log m)^2)\)。

若另有 \(B=1\) 和对数相消，则每个 \(p\le k\) 都有 \(p^2\le N\)。否则 p 的倍数上的质量为零，故 \(M_{p-1}\equiv1\pmod p\)，与首项下标矛盾。次指数高度因此要求 \(N\ge(1-o(1))m^2\)，加强了一般情形的[平方下界](gamma_ein_shift_square_zh.md)。

若 \(N=O(m^2)\)，再要求绝对积分 \(E\le e^{-\lambda m}\)，前面的端点消失给出 \(D\ge(\lambda/2-o(1))m/\log m\)。因为 \(F'\) 等于 \(t^{k-1}\) 乘一个次数至多 \(D-1\) 的非零多项式，而 F 在 1 处的重数至多 D。故
\[
 \log H\ge(\lambda/2-o(1))m/\log m.
\]
这排除了全部多项式高度的同号指数精度构造。这里 H 指 t 的普通幂系数，不能直接替换成 \(v_j\) 的高度。
