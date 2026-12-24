# 素数的欧拉常数次幂的次数下界

令 \(B=2^{33219381}>10^{10000000}\)。约定超越数的次数为无穷。对任意三个不同素数 \(p,q,r\)，有
\[
 \max\{\deg_{\mathbb Q}p^\gamma,\deg_{\mathbb Q}q^\gamma,\deg_{\mathbb Q}r^\gamma\}\ge B.
\]
特别地，所有素数中至多两个例外，其余 \(p^\gamma\) 全部无理。这个结论不需要 Schanuel 不等式。

若 \(\gamma\) 无理，把 \((1,\gamma)\) 和 \((\log p,\log q,\log r)\) 代入[六指数定理](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LegacyRamanujan2012.pdf#page=58)，立刻得到至少一个超越数。若 \(\gamma=u/v\) 为既约正分数，按[一千万位整数检验](gamma_ten_million_bound_zh.md)，有 \(v\ge B\)。因 \(\gcd(u,v)=1\)，由 Bézout 恒等式 \(\mathbb Q(p^{u/v})=\mathbb Q(p^{1/v})\)。多项式 \(X^v-p\) 满足 Eisenstein 判别法，故每个素数对应的次数都为 \(v\)。

若采用 [Schanuel 不等式](gamma_schanuel_prime_powers_zh.md)，则三个素数可减少到两个。在两种版本中，有限次数下界都兼容于 \(\gamma\) 有理。
