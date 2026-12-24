# 固定一个二次幂节点并移动另外三个节点

令 \(X=2^k,\ X\le n\le2X\)，沿用 \(g_n=H_n-1/(2n)\)。设
\[
 R_n=g_X-k(g_{2n}-g_n),\quad D_n=g_n-2g_{2n}+g_{4n},\quad
 t_n(z)=\frac{z-R_n}{D_n}.
\]
有 \(\log X-k\log2=0\)，故可让 \(n\) 逐一取整数并保留对数消去。以下为待复核推导。

对固定 \(0<\varepsilon<1/3\)，除去 \(O_\varepsilon(X^{2/3+\varepsilon})\) 个 \(n\) 后，有
\[
 \sum_{p>4n}v_p(D_n)\log p=4n+o(X).
\]
从而对每个固定有理数 \(z\)，其余下标均满足
\[
 \sum_{p>4n}\max(0,-v_p(t_n(z)))\log p\ \ge\ 2n-o(X).
\]
特别地，若 \(\gamma\) 有理，大于所有节点的素因子在几乎所有移动参数的分母中必须给出指数级贡献。

## 分母和分子

由[按整数商分组](gamma_mixed_support_zh.md)，所有 \(X\le n\le2X\) 中，能在 \(p\le4n\) 满足 \(v_p(D_n)\ge0\) 的素数并集对数和为 \(O(X^{2/3})\)。事实上先收录 \(p\le(2X)^{2/3}\)，再把 \(v\le8X^{1/3}\) 的非零整数 \(L_v U_v\) 的素因子全部收录。这些整数只取决于 \(v\)。故由素数定理，\(\log\operatorname{den}D_n=4n+o(X)\) 一致成立。又 \(D_n\sim-3/(64n^2)\)，所以 \(\log|\operatorname{num}D_n|=4n+o(X)\)。

## 控制素数重数

固定一个素数 \(p\)，记 \(w_n=\max(0,v_p(D_n))\log p\)。由[正修正项积分](gamma_mixed_steps_zh.md)，
\[
 -D_n=\int_0^\infty(e^{-nx}-e^{-2nx})
 \left(\tfrac12\coth(x/2)-\tfrac14\coth(x/4)\right)dx.
\]
为保证严格单调，直接利用
\[
 g_{2n}-g_n-(g_{2n+2}-g_{n+1})
 =\frac{1}{4n(n+1)(2n+1)}=u_n .
\]
故 \(D_{n+1}-D_n=u_n-u_{2n}-u_{2n+1}>0\)，由 \(u_{2n+1}<u_{2n}<u_n/2\) 得到。对 \(X\le n<n+j\le2X\)，将这个差分求和，通分分母对数为 \(O(j\log X)\)，非零分子亦然。因此
\[
 \min(w_n,w_{n+j})\ll j\log X.
\]
于是 \(w_n\ge y>0\) 的下标至多有 \(1+O(X\log X/y)\) 个。结合 \(w_n=O(X)\) 积分得 \(\sum_n w_n=O(X\log^2 X)\)。再对上面的素数并集求和，总损失至多 \(O(X^{5/3}\log^2X)\)。由此排去 \(O_\varepsilon(X^{2/3+\varepsilon})\) 个例外后，损失至多 \(X^{1-\varepsilon/2}=o(X)\)。

## 与参数相消

\(z-R_n\) 的分母整除 \(2\operatorname{den}(z)L_{2n}\)，且绝对值有界。若 \(z=\gamma\)，则 \(\gamma-R_n>0\)，否则 \(R_n\to\gamma\) 保证最终非零。因此分子的对数绝对值至多 \(2n+o(X)\)，可抵消的大素因子贡献不超过此数。

## 大素数赋值的列独立性

设 \(z\) 是任意固定实代数数，\(F=\mathbb Q(z), d=[F:\mathbb Q]\)。取上述排除例外后的任意一组下标 \(S\)，设 \(a=\min S\) 及 \(\max S-a\le h=\lfloor c\sqrt{X/\log X}\rfloor\)，其中绝对常数 \(c>0\) 足够小。则
\[
 \big(v_p(\operatorname{Norm}_{F/\mathbb Q}t_n(z))\big)_{p>4a,\ n\in S}
\]
列满秩，甚至对任意实数向量 \(e_n\) 有
\[
 \sum_{p>4a}\log p\left|\sum_{n\in S}e_n v_p(\operatorname{Norm}t_n(z))\right|
 \ge d X\sum_{n\in S}|e_n| .
\]

证明时先取列 \(b_{n,p}=\max(0,v_p(D_n))\log p\)，其和至少为 \(4n-o(X)\)。对不同 \(n,m\)，有
\[
 \sum_{p>4a}\min(b_{n,p},b_{m,p})\le
 \log|\operatorname{num}(D_n-D_m)|\ll |n-m|\log X.
\]
这是由同一个差分通分估计得到的。每行的正负相消量至多为所有异号对的较小项之和，而
\(\min(|e_n|b_{n,p},|e_m|b_{m,p})\le(|e_n|+|e_m|)\min(b_{n,p},b_{m,p})\)。所以
\[
 \sum_{p>4a}\left|\sum_n e_n b_{n,p}\right|
 \ge\sum_n|e_n|(4n-o(X)-O(h^2\log X)).
\]
\(D_n\) 的负赋值在所取范围只可能来自 \(4a<p\le4n\)，每列的损失为 \(O(h\log X)\)。

另一方面，\(\operatorname{Norm}(z-R_n)\) 是分母整除 \((C_z\,2L_{2n})^d\) 的有理数，\(C_z\) 为使 \(C_z z\) 整的固定正整数。所有共轭的绝对值有界，故该范数的分子对数至多为 \(2dn+o(X)\)。在 \(p>4a\) 它没有负赋值。由反三角不等式，减去这些列后仍有结论所述的下界。若 \(z\ne\gamma\) 则 \(z-R_n\) 一致趋于非零值，若 \(z=\gamma\) 则由正性保证非零。

因此即使允许任意不超过 \(4a\) 的素数作为乘法因子，也不能使这些 \(|t_n(z)|\) 产生乘法关系。
