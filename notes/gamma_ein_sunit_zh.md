# 固定素数集的全部幂积中至多删去多少端点

以下记
\[
 X=e,\quad Y_m=e^m\operatorname{Ein}(m),\quad
 G_m=e^m E_1(m),\quad G=G_1.
\]
先采用[有限端点的取值独立性](gamma_ein_value_orbit_zh.md)。固定含 \(r\) 个素数的集合 \(S\)，记 \(M\) 为素因子都在 \(S\) 中的全部整数 \(m>1\)。取
\[
 B=\overline{\mathbb Q}(X,Y_1,\gamma,(\log p)_{p\in S}).
\]
从 \(M\) 至多删掉 \(r+1\) 个数后，剩余全部 \(G_m\) 在 \(B\) 上代数独立。若 \(\gamma\) 为代数数，至多删掉 \(r\) 个数。

事实上 \(Y_m\) 在 \(\overline{\mathbb Q}(X,Y_1)\) 上代数独立。每添加一个底域元素，交换性质允许从原独立集至多删去一个元素。最后使用
\[
 G_m=Y_m-X^m(\gamma+\log m)
\]
即可。以单个素数为例，若欧拉常数有理，那么在 \(G_p,G_{p^2},\ldots\) 中至多删除一个，就使余下全部值在 \(\overline{\mathbb Q}(e,G,\log p)\) 上代数独立。这里尚未用到 Schanuel。

## 零绕数下的全部常值分式

设 \(\gamma\) 为代数数，并采用 [OpenAI 预印本的 Schanuel 结论](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。则可从所有素数中先删去至多一个，此后对任一有限子集 \(S\) 按上一段删去至多 \(r\) 个端点。令 \(J\) 表示剩余端点。此时
\[
 \overline{\mathbb Q}(G)(X,(Y_m)_{m\in J})
\]
在[零绕数变换](gamma_ein_power_invariant_zh.md)下像为常值的分式恰好为 \(\overline{\mathbb Q}(G)\)。

由 Schanuel 作用于 \(1,\log p\)，\(X\) 与全部 \(\log p\) 代数独立。集合的有理线性无关性用 \(e\) 超越及素因子分解。加入 \(G\) 后至多损失一个素数。因此对选好的 \(S,J\)，在 \(k=\overline{\mathbb Q}(G)\) 上，\(X,(\log p)_{p\in S},(G_m)_{m\in J}\) 联合代数独立。

写 \(Z_m=Y_m-\gamma X^m\)，变换为 \(X\mapsto t,\ Z_m\mapsto G_m+t^m\log m\)。若分式 \(P(X,Z)\) 的像恒定，求导再代入 \(t=X\)，得到
\[
 P_X+\sum_{p\in S}\log p\sum_m m v_p(m)X^{m-1}P_{Z_m}=0.
\]
只涉及有限多个变量。因换元后 \(X,Z,\log p\) 仍在 \(k\) 上联合独立，各项系数均恒为零。先得 \(P_X=0\)，再比较 \(X\) 的不同次数得每个 \(P_{Z_m}=0\)。反方向直接成立。

即使有这些独立性，\(Y_1-\gamma X=G\) 在有理假设下仍提供一个定义在有理数上的常值方向。
