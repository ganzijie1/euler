# 移动差商根的约分量与真实分母

沿用[移动根公式](gamma_loewner_shift_zh.md)。令
\[
 c_j=\binom rj\binom{2r-1-j}{r-1},\quad
 S(X)=\sum_{j=0}^r c_j\binom Xj,\qquad
 D(X)=\sum_{j=0}^r(r-j)c_j\binom Xj.
\]
对所有非负整数 \(M\)，有
\[
 \gcd(S(M),D(M))\mid {\rm lcm}(1,\ldots,2r)^6 .
\]
因此当 \(M/r^3=3\log r+O(1)\)，有
\[
 \log\operatorname{den} T_r(M)=2r\log r+r\log\log r+O(r).
\]

## 插值行列式

令 \(U,V\) 分别在 \(i=0,\ldots,2r-1\) 处插值 \(H_i S(i), H_i D(i)\)。由前篇的高阶差分消失，两式次数至多 \(r\)。而 \(D\) 次数小于 \(r\)，且
\[
 \Delta^r V(0)=\sum_{j<r}(-1)^{r-1-j}c_j=1,
\]
因为 \(\sum(-1)^j c_j=0\) 可由提取 \((1+z)^{2r-1}(1-1/(1+z))^r\) 的 \(z^{r-1}\) 系数得到。比较首项和零点，有
\[
 F(X)=S(X)V(X)-D(X)U(X)=\binom{2r}{r}\binom X{2r}.
\]
令 \(L={\rm lcm}(1,\ldots,2r)\)。由差分展开，\(S,D,LU,LV\) 的二项式基系数均为整数。

## 逐素数估计

固定素数 \(p\)，置 \(l=v_p(L)\)，\(t=\min(v_p(S(M)),v_p(D(M)))\)。对任意次数至多 \(2r\) 的整值多项式 \(W\)，
\[
 v_p(W'(i))\ge-l,\qquad
 v_p(W(M)-W(i))\ge v_p(M-i)-l .
\]
由二项式加法和 \(\binom{M-i}j=(M-i)\binom{M-i-1}{j-1}/j\) 直接得到。

选节点 \(0\le i<2r\) 使 \(h=v_p(M-i)\) 最大，允许无穷大。由 \(v_p(F(M))\ge t-l\) 且 \(v_p(F(M))\le h+l\) 知 \(h\ge t-2l\)。后一个界由 \(\binom M{2r}\) 的连乘式可见，每个 \(p^a\le2r\) 的倍数个数比阶乘分母多至多一个，超过 \(2r\) 的幂次每次只有一个可能的倍数。另有 \(v_p\binom{2r}r\le l\)。

于是 \(S(i),D(i)\) 赋值至少 \(t-3l\)，由插值关系 \(U(i),V(i)\) 赋值至少 \(t-4l\)。对 \(SV-DU\) 求导，四项赋值均至少 \(t-5l\)。另一方面
\[
 |F'(i)|=\frac{\binom{2r}r}{2r\binom{2r-1}i},
\]
其赋值至多 \(l\)。因此 \(t\le6l\)。特别地，超过 \(2r\) 的素数完全不能约去。

## 真实高度

在所述 \(M\) 范围内，由 \(W_{r-l}/W_r\) 的比值公式，
\(D(M)=\binom Mr\,(r^3/(M-r+1))(1+O(1/\log r))\)。
所以 \(\log D(M)=2r\log r+r\log\log r+O(r)\)。最大公因数的对数为 \(O(r)\)，加减 \(2H_r+H_{r-1}\) 也至多改变分母对数 \(O(r)\)，得到结论。

[精确检验](../check_gamma_loewner_height.py)对前 60 阶逐项核验插值次数、首项、行列式和最大公因数整除关系。

## 相邻参数的分母

实际上 \(D(M)\) 与 \(D(M+1)\) 的最大公因数也至多为 \(r^3L^6\)。令 \(K(z)=\sum_j(r-j)^2c_j\binom zj\)。利用
\[
 [r^2-(r-j)^2] c_j=(r-j+1)^2 c_{j-1}
\]
并以 \(\binom zj\) 为权重求和，得到 \(r^2S(z)-K(z)=\sum_j(r-j)^2c_j\binom z{j+1}\)。再对 \(z\) 作一次后向差分，得到 \(K(z)=r^2(S(z)-S(z-1))\)。另一方面，\(K(z)=(r-z)D(z)+zD(z-1)\)，且 \(D(z)=(r-z)S(z)+zS(z-1)\)。代入得
\[
 r^3 S(z-1)=z(z-r)D(z-1)-z(z-2r)D(z).
\]
取 \(z=M+1\)，公共因子整除 \(r^3S(M)\)，由前文立得所述界。原来按帕斯卡公式直接移位的版本指标错位，修正后的两式已在前 60 阶核验。

于是对于 \(M/r^3=3\log r+O(1)\)，任何两个非零整数 \(a,b\) 若满足 \(\log|ab|=O(r)\)，都有
\[
 \log\operatorname{den}\big(aT_r(M)+bT_r(M+1)\big)
 =4r\log r+2r\log\log r+O(r).
\]
因为两约分分母的最大公因数仍然至多 \(\exp(O(r))\)，相加时其余互素部分无法再约掉。特别地，即使相减消去调和数及主项，分母的对数主项也会加倍。

## 短窗口中的多项组合

对任意整数 \(M\ge 2r\)，令 \(z=M+1,\ u=z-r\)。由 \(D(z)=(r-z)S(z)+zS(z-1)\) 及前面的相邻关系，
\[
 z(z-2r)\binom{S(z)}{-D(z)}
 =\begin{pmatrix} zu-r^2&z\\r^3&zu\end{pmatrix}
 \binom{S(M)}{-D(M)} .
\]
每个矩阵的元素都是正整数。迭代 \(h\) 步后，第二行第一列是介于 1 和 \(\exp(O(h\log(M+h)))\) 的整数。因此
\[
 \log\gcd(D(M),D(M+h))\ll r+h\log(M+h).
\]
取 \(M/r^3=3\log r+O(1)\)，固定个数 \(s\) 的互异偏移 \(0\le h_i\le r/\log r\) 及非零整数权重 \(\log|a_i|=O(r)\)。则
\[
 \log\operatorname{den}\sum_{i=1}^s a_i T_r(M+h_i)
 =2sr\log r+sr\log\log r+O_s(r).
\]
证明中逐个素数考察。若最大分母赋值只在一项出现，该赋值完全保留。若最大值重复，全部分母赋值之和至多两倍的两两最小赋值之和。因此合并分数的对数损失至多为所有两两最大公因数的对数和的两倍。
