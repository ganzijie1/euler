# 保留分圆对数的局部取样与连续性

取奇素数 \(p\)。对 \(x=k/n\in(0,1]\)，\(p\nmid n\)，定义
\[
 D_p(k/n)=\log_p n-\sum_{\zeta^n=1,\ \zeta\ne1}\zeta^{-k}\log_p(1-\zeta).
\]
这是[分圆坐标](gamma_toeplitz_affine_tensor_zh.md)的直接替换。用单位根分组及 \(\prod_{\xi^m=\zeta}(1-\xi)=1-\zeta\) 可知定义与分母选择无关。令 \(x'\in(0,1]\) 唯一满足 \(p x'-x\in\{0,\ldots,p-1\}\) 且 \(p\nmid\operatorname{den}(x')\)。则
\[
 D_p(x)-p^{-1}D_p(x')=T(x),\qquad
 T(m)=-\sum_{1\le a<m,\ p\nmid a}\frac1a\quad (m\ge1)
\]
其中 \(T\) 在 \(\mathbb Z_p\) 上连续。确实，任意连续 \(p^j\) 个整数中各单位倒数之和模 \(p^j\) 为零，保证了连续延拓。

## 计算

令 \(P=p^h\equiv1\bmod n\)。对非平凡 \(n\) 次单位根，置
\[
 L(z)=\frac1p\log_p\frac{1-z^p}{(1-z)^p}.
\]
则
\[
 (1-\zeta)L(\zeta)\equiv\sum_{a=1,\ p\nmid a}^P\zeta^a/a\pmod P.
\]
在形式幂级数中 \(L(z)=\sum_{p\nmid a} z^a/a\)，其系数模 \(P\) 周期为 \(P\)。又对数内部为 \(1+pR(z)\)，其中 \(R\) 为分母是 \(1-z\) 的幂的整系数有理函数。对数级数模 \(P\) 后只剩有限项，故形式幂级数同余可清分母并在 \(\zeta\) 处代入。

令 \(\Phi(k)=D_p(k/n)-p^{-1}D_p(k'/n)\)，\(pk'\equiv k\bmod n\)。在第二项对单位根作 \(p\) 次幂换元，则取差得
\[
 \Phi(k+1)-\Phi(k)\equiv
 n\sum_{\substack{1\le a\le P,\ p\nmid a\\ a\equiv k+1\bmod n}}\frac1a\pmod P.
\]
这里用到单位倒数总和模 \(P\) 为零。由 \(\Phi(n)=0\)，\(\Phi(k)\) 是对应剩余类 \(k+1,\ldots,n\) 的和乘 \(-n\)。写 \(a=ny-lP\)，\(1\le y<P,\ 0\le l<n\)。所取剩余类等价于 \(0\le l<n-k\)，即 \(y<P(n-k)/n\)。对于 \(k<n\)，这等价于
\(1\le y<(P(n-k)+k)/n\)，故 \(\Phi(k)\equiv T(k/n)\pmod P\)。令 \(h\) 沿允许的倍数趋向无穷即得。

## 连续性的障碍

若 \(D_p\) 可连续延拓到 \(\mathbb Z_p\)，则 \(D_p(x')=p(D_p(x)-T(x))\) 也可连续延拓。对每个 \(j=0,\ldots,p-1\)，令 \(x=py-j\)，取 \(j/p<y\le(j+1)/p\) 且分母与 \(p\) 互素的有理数。这些 \(y\) 在 \(\mathbb Z_p\) 中稠密。若 \(D_p\) 的延拓为 \(F\)，则
\[
 F(y)=p(F(py-j)-T(py-j))
\]
对所有 \(y\in\mathbb Z_p\) 与所有 \(j\) 成立。所有 \(D_p(x)\) 属于 \(p\mathbb Z_p\)，因为各非平凡单位根的阶数与 \(p\) 互素，故 \(1-\zeta\) 是非分歧扩张中的单位，其对数被 \(p\) 整除，求和又在 Galois 作用下不变。所以 \(F\) 的值均被 \(p\) 整除。然而比较 \(j=0,1\) 即得
\[
 F(py)-F(py-1)=T(py)-T(py-1)=-1/(py-1),
\]
右端为单位，矛盾。这里用的是两个实区间分别在局部稠密，单凭 \(x\mapsto x'\) 在各剩余类上连续还不足以传递极限。
