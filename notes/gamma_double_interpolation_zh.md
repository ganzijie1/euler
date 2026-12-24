# 用外插构造符号确定的二重极点核

取整数 \(M\ge2\) 和 \(r\) 个不同正整数 \(a_i\le M\)。令 \(y_i=1/a_i^2,\ h=1/M^2\)。取插值权重
\[
 c_i=\int_0^h\prod_{j\ne i}\frac{y-y_j}{y_i-y_j}\,dy,\quad
 R(x)=\frac1{x+M^2}-\sum_i\frac{c_i a_i^4}{(x+a_i^2)^2}.
\]
权重有理。因首项是 \(\int_0^h(1+xy)^{-2}dy\)，故 \(R\) 是插值积分的余项。

## 正性与单调性

对 \(x>0\)，\(xR(x)\) 严格递增，极限为 1。事实上 \(1/(1+xy)\) 的插值余项是
\[
 \frac1{1+xy}\prod_i\frac{x(y_i-y)}{1+xy_i}.
\]
乘以 \(x\) 后求导即可得到平方分母的余项。因此
\[
 x R(x)=\int_0^{xh}\frac1{1+t}
 \prod_i\frac{xy_i-t}{1+xy_i}
 \left(\frac1{1+t}+\sum_i\frac1{1+xy_i}\right)\,dt .
\]
内部各因子非负。对固定 \(t<xh\)，乘积的对数导数为
\(\sum_i y_i(1+t)/((xy_i-t)(1+xy_i))\)。乘以括号后严格大于 \(\sum_i y_i/(1+xy_i)^2\)，足以抵消括号导数。上限也在增加，得证。另由原插值余项直接有
\[
 0<R(x)\le(r+1)h x^r\prod_i y_i .
\]

## 三个缩放同时消去对数和二次 ζ 值

令 \(M=2^k,\ k\ge1\)，设 \(R_\lambda(x)=\lambda^{-2}R(x/\lambda^2)\)，\(I_\lambda=\int R_\lambda\,d\mu\)，使用[二重极点公式](gamma_double_binet_zh.md)。缩放后简单极点在 \(\lambda M\)，二重极点在 \(\lambda a_i\)，其系数乘以 \(\lambda^2\)。故 \(\zeta(2)\) 的系数正好乘以 \(\lambda\)。取
\[
 E=2k I_1+(2-3k)I_2+(k-1)I_4.
\]
三权重和为 1，与 \((1,2,4)\) 及 \((k,k+1,k+2)\) 的内积均为零。故 \(E=\gamma-A\)，且 \(A\in\mathbb Q\)。

换元 \(x=\lambda^2 t\) 后，
\[
 I_\lambda=\int_0^\infty \frac{R(t)}{e^{2\pi\lambda\sqrt t}-1}dt
 \le I_1/\lambda\quad(\lambda\ge1).
\]
所以
\[
 (k/2+1) I_1\le E\le 3k I_1,\qquad
 I_1\le\frac{2(r+1)(2r+1)!\zeta(2r+2)}{M^2(2\pi)^{2r+2}\prod_i a_i^2}.
\]
这个严格正性是对积分而言，不要求合成后的核逐点同号。
