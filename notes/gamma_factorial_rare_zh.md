# 阶乘截断的有理项分母很少损失固定指数比例

记 \(e_n=n!\sum_{j=0}^n1/j!\)，\(M_n=\operatorname{lcm}(1,\ldots,n)\)，\(H_n=\sum_{j=1}^n1/j\)。设
\[
 W_n=n!\sum_{j=1}^n H_j/j!,\qquad d_n=\operatorname{den}(W_n).
\]
对固定 \(\epsilon>0\)，有
\[
 \#\{N\le n\le2N:\log(M_n/d_n)\ge\epsilon N\}
 =O_\epsilon(\log N).
\]
事实上，长度 \(c_\epsilon N/\log N\) 的每个子区间只有 \(O_\epsilon(1)\) 个例外。结论也适用于将 \(W_n\) 改为 \(W_n-r e_n\)，其中 \(r\) 是任意固定有理数。

## 证明

由 \(e_n=ne_{n-1}+1\) 可得 \(e_n H_n-W_n\) 是整数，因其满足[整数递推](gamma_factorial_bridge_zh.md) \(D_n=nD_{n-1}+e_{n-1}\)。写 \(h_n=\operatorname{den} H_n\)，则
\[
 d_n=h_n/\gcd(h_n,e_n).
\]
一致地有 \(\log(M_n/h_n)=o(n)\)。确实，固定 \(\alpha>0\)，对 \(\alpha n<p\le n\)，有 \(pH_n\equiv H_{\lfloor n/p\rfloor}\bmod p\)，右端取自有限个非零有理数，充分大时不为零。剩余素数的贡献至多 \(\pi(\alpha n)\log n\)，让 \(\alpha\to0\) 即可。固定有理平移只影响有限个素数，且分母变化比在固定上下界之间。

令 \(g_n=\gcd(M_{2N},e_n)\)，则每个例外有 \(\log g_n\ge\epsilon N/2\)。若 \(N\le n<m\le2N\)，
\[
 \gcd(g_n,g_m)\mid e_m-\frac{m!}{n!}e_n
 =\sum_{j=n+1}^m\frac{m!}{j!}\in[1,(2N)^{m-n}].
\]
取 \(K>8/\epsilon\) 为固定整数，若有 \(K\) 个例外落在长度 \(cN/\log(2N)\) 的区间内，则
\[
 (2+o(1))N=\log M_{2N}\ge\log\operatorname{lcm}_i g_{n_i}
 \ge K\epsilon N/2-\binom K2 cN .
\]
取足够小的 \(c\) 即矛盾。

## 与常数问题的联系

由[正积分](gamma_mixed_division_zh.md)，若 \(\gamma=r\in\mathbb Q\)，则
\[
 n!\delta=W_n-r e_n + A_n,\quad
 \delta=\int_0^\infty\frac{e^{-t}}{1+t}\,dt,\quad
 A_n=\int_0^1 x^nG(1-x)\,dx=O(\log(n+1)/n),
\]
其中 \(G(y)=\int_0^\infty e^{-t}/(y+t)\,dt\)。因此对固定 \(r\) 直接清除有理项分母一般需要约 \(\exp(n)\) 的倍数，超过该余项的衰减速度。[核验](../check_gamma_factorial_rare.py)覆盖 \(1\le n\le4096\)，其中前 100 项还检查了有限和。
