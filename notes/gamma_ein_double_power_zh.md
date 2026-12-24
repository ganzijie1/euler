# 迭代导子下的素数幂

沿用[双指数坐标](gamma_ein_double_zh.md)。令 \(d\ge3\)，
\(B\in\mathbb Z[e^w,e^{-w},F_d,\ldots,F_J]\)，\(T_p=D^p-D\)。对每个素数 \(p\) 和整数 \(n,r\ge0\)，有
\[
 v_p((D^n T_p^r B)(0))\ge r-2\lfloor r/d\rfloor
 \quad\text{当 }r\bmod d\le d-2.
\]
一般下界为
\[
 \min\{r-2\lfloor r/d\rfloor,(d-2)\lceil r/d\rceil\}\ge(1-2/d)r.
\]

只需处理单项式。把每个 \(F_j\) 展开并固定相应的正整数 \(k_j\)，允许同一个 \(j\) 重复出现。每项形如
\[
 \frac{\pm e^{aw}(e^w-1)^M}{\prod_j k_j!k_j},
 \quad M=\sum_j jk_j,\quad a\in\mathbb Z.
\]
令 \(t=\sum_j\lfloor k_j/p\rfloor\)，则分母赋值至多为 \(2t\)，分子在任意导数阶的零点取值都被 \(M!\) 整除，提供至少 \(dt\) 个 \(p\) 因子。另一方面分子展开为整数频率指数和，每个频率 \(\nu\) 被乘以 \((\nu^p-\nu)^r\)，提供至少 \(r\) 个 \(p\) 因子。每项因而有赋值至少 \(\max(dt,r)-2t\)，对整数 \(t\ge0\) 取最小值得证。

若 \(r=dt<p\)，对 \(B=F_d^t,\ n=0\)，赋值恰为 \((d-2)t\)。只有所有 \(k_j=p\) 时才可能达到此界。确实非零贡献要求 \(M\le pr\)，而 \(\sum\lfloor k_j/p\rfloor=t\) 迫使每项是 \(p\) 的正倍数，恰有 \(t\) 个因子。此时仅最高导数 \(D^{pr}\) 有贡献，赋值为 \(v_p((pr)!)-2t=r-2t\)。

## 增加线性项

允许 \(B\) 中另有次数至多 \(s\) 的 \(w\) 多项式因子。对每个频率取 \(\nu\) 后，\(T_p\) 在多项式部分成为 \((D+\nu)^p-(D+\nu)\)，常数项被 \(p\) 整除。非零贡献至多使用 \(s\) 次非常数项，故可以把上式最大值内部的 \(r\) 换成 \((r-s)_+\)。分子中的 \(M!\) 因子由 Leibniz 公式保持。此结论适用于 \(V=bU-a\) 次数至多 \(s\) 的情形，取 \(d=3\)。
