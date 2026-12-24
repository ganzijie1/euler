# 调和值的整数步长可以取到 1

令 \(D=2d,\ m=D+1,\ h_j=H_j-1/(2j)\)。有整数权重 \(w_j\) 同时满足
\[
 \sum w_j=\sum w_j\log j=0,\quad
 \sum w_j j^{-r}=0\ (1\le r\le D),\quad
 \sum w_j h_j=1 .
\]
下标至多 \(12m+3\)，且 \(\sum|w_j|\le D^D e^{O(D)}\)。

## 两个互素的修正量

只需对 \(q=2,3\) 分别构造调和值为 \(q^{O(D)}\) 的一个纯 \(q\) 幂，再用 Bézout 等式。以下推广[半整数留数法](gamma_inverse_tensor_residue_zh.md)。

令 \(g_i=h_{qi}-h_i\)，则
\[
 R(X)=g_{X+1}-g_X=
 \sum_{l=1}^{q-1}\frac1{qX+l}
 -\frac{q-1}{2q}\left(\frac1X+\frac1{X+1}\right).
\]
这里左式先按正整数理解。对每个起点 \(a\ge1\) 取
\[
 U_a=\sum_{k=0}^m(-1)^{m-k}\binom mk(a+k)^D(e_{q(a+k)}-e_{a+k}).
\]
所要求的零关系来自 \(m\) 阶差分。其调和值是
\[
 Q(a),\qquad Q(X)=\sum_{k=1}^m(-1)^{m-k}\binom mk(X+k)^D
                 \sum_{j=0}^{k-1}R(X+j).
\]
该有理函数在无穷远为 \(O(1/X)\)，因在正整数上对 \(i^Dg_i\) 的有限渐近展开作 \(m\) 阶差分后，所有非负幂均消失。

记 \(n=qm,\ r=qm-1\)。在 \(X=-r/q\) 处只有 \(k=m,j=m-1,l=q-1\) 有贡献，故留数恰为 \(q^{-D-1}\)。另一方面 \(Q(X)\prod_{s=0}^n(qX+s)\) 是次数至多 \(n\) 的多项式。在节点 \(1,\ldots,n+1\) 插值得
\[
 q^{-D-1}=\frac{(-1)^r}{q}\binom nr
 \sum_{a=1}^{n+1} Q(a)(qa)\binom{qa+n}{n}L_a(-r/q)
\]
其中 \(L_a(X)=\binom{X-1}{a-1}\binom{n+1-X}{n+1-a}\)。这些插值系数对 \(p\ne q\) 整，因为整值二项式在 \(\mathbb Z_p\) 上取整。其分母整除 \(q^{2n}\)，由两阶乘的 \(q\) 赋值之和至多 \(n\) 即得。绝对值至多 \(e^{O(D)}\)。

乘 \(q^{2n+1}\) 即得整数权重表示 \(q^{2n-D}\)。两种乘数所得纯幂互素，且 Bézout 系数可取不超过较大的幂。于是调和值 1 可达。

## 任意整数目标

若整数 \(v\) 满足 \(\log(1+|v|)\le D\log D+o(D\log D)\)，用[半整数留数法](gamma_inverse_tensor_residue_zh.md)的奇数幂表示 \(v\) 除以该文 \(B_D\) 后的整数商乘 \(B_D\)。最高位的商至多 \(\exp(o(D\log D)+O(D))\)，其余商至多 \(3^D\)。余数用本节的单位修正。总变差至多 \(\exp(D\log D+o(D\log D))\)。

因此[连续尺度舍入](gamma_quantum_bessel_dense_round_zh.md)中已经取得整数调和值后，可以改成同一高度范围内任意指定的整数而不改变质量。这也给出该方法的限制。若把目标指定为最接近 \(b\gamma\) 的整数，仍然要独立证明 \(\|b\gamma\|\) 非零并沿子列趋零，构造自身没有提供这个结论。
