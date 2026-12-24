# 用整数条件描述上方逼近指数

沿用[八阶公式](gamma_eight_integer_zh.md)。对 \(M=2^k\)，考察支撑在 \([M/k,2M]\) 上的整数向量 \(w\)，要求
\[
 W_i\ge0,\qquad 1\le s=\sum w_n\le M^6,\qquad
 \sum P(n)w_n=0,\quad \prod n^{w_n}=1,\quad \sum C_n w_n=a\in\mathbb Z.
\]
可以用整数算术检验这些条件。令 \(s_k\) 为最小可行质量，无解记为无穷。对每个 \(k\) 这是有限搜索，因为
\[
 \sum_{i<2M} W_i(P(i+1)-P(i))=sP(2M)
\]
控制所有非负部分和。

**无理性判据。** 无穷多个 \(k\) 有解当且仅当 \(\gamma\) 无理。更精确地，若 \(\gamma\) 无理，定义
\[
 \mu_+=\limsup_{s\to\infty}\frac{\log(s/(\lceil s\gamma\rceil-s\gamma))}{\log s}.
\]
则
\[
 \liminf_{k\to\infty}\frac{\log s_k}{\log(2^k)}=\frac8{\min(4,\mu_+)}
\]
中的等式在额外施加 \(s\ge M^2\) 时成立。以下对指数公式一律施加此下界，对无理性判据可以任选是否施加。

## 从检验到逼近

正性和八阶展开给出
\[
 0<a-s\gamma=sG(2M)+\sum_{i<2M} W_i(G(i)-G(i+1))
 \ll sk^{11}/M^8=o(1).
\]
这里 \(P(i+1)-P(i)\gg (M/k)^2\) 在支撑上成立，所以 \(\sum W_i\ll sMk^2\)。因此无穷多次可解排除有理数，而且 \(a=\lceil s\gamma\rceil\) 最终成立。取对数即得上述下极限的下界。
## 从上方逼近到整数解

假设 \(\gamma\) 无理。上方连分数收敛分数给出 \(\mu_+\ge2\)。任取 \(3/2<\lambda<\min(4,\mu_+)\)，取任意大的 \(b\) 使
\(\varepsilon=\lceil b\gamma\rceil-b\gamma<b^{1-\lambda}\)。令
\[
 j=\left\lceil(b^{1-\lambda}/\varepsilon)^{1/\lambda}\right\rceil,\quad
 s=jb,\quad a=j\lceil b\gamma\rceil.
\]
则 \(s^{1-\lambda}\le a-s\gamma\le2^\lambda s^{1-\lambda}\)。由 \(\lambda<4\)，八阶构造适用，给出 \(M=s^{\lambda/8+o(1)}\)。这时 \(M^2\le s\le M^6\)，故有无穷多个解。令 \(\lambda\) 趋近上端点得到指数等式。

这两个方向构成了等价转换。尚未证明检验能独立于假设而无穷多次通过。


