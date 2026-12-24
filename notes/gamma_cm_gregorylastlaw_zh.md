# 末段各步允许的修正范围有联合极限

设 \(p\) 在 \([X,2X]\) 的素数中均匀分布。按[末段平均界](gamma_cm_gregorylastdensity_zh.md)取 \(r=p-1-d,\ a=\lfloor d/2\rfloor\)，并记
\[
 V_d(p)=\sum_{l=0}^{a-1}(-1)^l\binom{a-1}l T_{r+l},\qquad
 H_d(p)=(b_r-1)|V_d(p)|.
\]
这里 \(H_d\) 是第 d 行允许的最大绝对修正，行号取 \(2\le d<p-1-J\)，范围外置零。则随机序列 \((H_d(p))_{d\ge2}\) 在 \(\ell^1\) 中依分布收敛，其总和的 s 次矩收敛，对
\(1\le s<1/(2(1-\log2))\) 成立。

## 极限的表达式

独立选取各素数 q 的 Haar 均匀单位 \(u_q\in\mathbb Z_q^\times\)。对固定 d 只需 \(q\le d+1\)。写
\[
 F_j(u)=\sum_{i=j}^d\frac{B_{i-j}}{u-1-d+i},\quad
 e_j(u;q)=\max\bigl(\{0\}\cup\{-v_q(F_i(u)):j\le i\le d\}\bigr).
\]
这里 \(B_i\) 是 \(z/(-\log(1-z))\) 的系数。定义
\[
 R_d=\prod_{q\le d+1}q^{e_0(u_q;q)-e_1(u_q;q)-v_q(u_q-1-d)},
 \qquad
 W_d=\sum_{l=0}^{a-1}(-1)^l\binom{a-1}l\sum_{j=0}^{d-l} B_j.
\]
所求极限为 \((R_d|W_d|)_{d\ge2}\)。

事实上 \(\lim pV_d(p)=W_d\)。对 \(q>d+1\)，各 \(B_i\) 在用到的范围均 q 整，三角变换对角元为 1。故 \(v_q(D_r)=\max_{r\le i\le p-1}v_q(i)\)，且长度 \(d+1<q\) 内至多一个 q 倍数，给出 \(v_q(b_r)=v_q(r)\)。因此把 \(u_q\) 全换成 p，\(R_d\) 恰为 \(b_r/r\)。

每个局部因子在除去有限个极点和零点后局部常值，例外集合 Haar 测度为零。由[固定模数的素数定理](https://www.math.purdue.edu/~sahay5/mth598.pdf#page=9)及中国剩余定理，任意有限组的联合分布收敛。固定 d 时 \(b_r/r\le\operatorname{lcm}(1,\ldots,d+1)\)，故有限组的各阶矩也收敛。最后用[末段平均界](gamma_cm_gregorylastdensity_zh.md)对截断尾部的 \(L^s\) 一致估计，有限维逼近即给结论。

## 第一行的显式概率

取 \(d=2,\ r=p-3,\ p>5\)。有
\[
 D_{r+1}T_r=r+4+4/r-(r+1)/6,\qquad W_2=5/12 .
\]
因 \(3\nmid r\)，3 处在 \(p\equiv1\bmod3\) 时贡献 3，其余贡献 1。置 \(t=v_2(r)\)。在 \(t=3\) 时两个半整数相消，在其余情形由最小赋值直接求分母，得
\[
 R_2=U\,V,\qquad
 U=\begin{cases}1&t=1\\1/2&t=2\\1/8&t=3\\1/4&t\ge4,\end{cases}
 \qquad V\in\{1,3\}.
\]
极限中 \(t=j\) 的概率为 \(2^{-j}\)，V 等概率取两个值且与 t 独立。故 \(\mathbb E U=43/64\)，\(\mathbb E(R_2|W_2|)=215/384\)。

这个分布描述每行可选范围。实际选中的系数取决于之前传入的同余值，其分布尚需另行研究。
