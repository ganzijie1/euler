# 奇素数处的满秩与取样范围

沿用[行列式余数](gamma_cm_factloopdet_zh.md)中的 \(h_n\)。对每个奇素数 \(p\) 和每个 \(c\in\mathbb Z_p\)，矩阵
\[
 (h_{pk+r}\bmod p)_{0\le k\le p(p-1)/2,\ 0\le r<p}
\]
列满秩。更一般地，对次数至多 \(d\) 的多项式列向量 \(w\ne0\)，有
\[
 \operatorname{ord}_{Y=0} w^t V\le pd+p(p-1)/2,\qquad V_r=\sum_{k\ge0}\bar h_{pk+r}Y^k .
\]

在 \(\mathbb F_p\) 上令 \(\ell(X)=\sum_{i=1}^{p-1} X^i/i\)，
\(\Lambda(X)=\sum_{n\ge1}X^n/(n/p^{v_p(n)})\)，分母先在整数中相除再约化。于是
\[
 \Lambda(Y)-\Lambda(Y)^p=\ell(Y)/(1-Y^p).
\]
右边在 1 处有 \(p-1\) 阶极点，因为 \(\ell(1)=0,\ \ell'(1)=-1\)。而有理函数 \(f-f^p\) 的极点阶必为 \(p\) 的倍数。故 \(\Lambda\) 在 \(\mathbb F_p(Y)\) 上的次数是 \(p\)。事实上其余根均为 \(\Lambda+a\)，分裂域的群嵌入 \(\mathbb F_p\) 的加法群，且无有理根。

写 \(\theta=X\,d/dX,\ Y=X^p\)，按 \(1,X,\ldots,X^{p-1}\) 为基。由 \(H\) 的对数导数
\[
 \theta H/H=\Lambda(X)+\bar c X/(1-X)
\]
得到特征方程
\[
 M V=\lambda V,\quad
 M=(1-Y)\theta-\ell(X)-\bar c\sum_{i=1}^{p-1}X^i,\qquad
 \lambda=(1-Y)\Lambda(Y)+\bar cY.
\]
两项多项式按乘法算子理解。矩阵元次数至多一，且 \(\lambda\) 的次数为 \(p\)，所以 \(M\) 的特征多项式不可约。

取各行为 \(w^t M^i,\ 0\le i<p\) 的矩阵 \(B\)。其行线性无关，否则一个次数小于 \(p\) 的非零多项式在 \(M\) 处的值被 \(w^t\) 消去，这个值由不可约性应可逆。因而
\[
 0\ne\det B,\qquad \deg\det B\le pd+p(p-1)/2 .
\]
由 \(BV=(w^t V)(1,\lambda,\ldots,\lambda^{p-1})^t\) 乘伴随矩阵，再取首坐标，因 \(V_0(0)=1\)，便有 \(\operatorname{ord}_0(w^tV)\le\operatorname{ord}_0\det B\)。取 \(d=0\) 即得满秩结论。
