# 最小分母乘积的实端误差

取[有理矩阵](gamma_auxiliary_matrix_zh.md)中的 \(N=2n,j=n\)，令
\[
 D=(2n)!/n!,\quad A(X)=\sum_{k=0}^n\binom nk\frac{(2n-k)!}{(2n)!}X^k,
 \quad B(X)=A(-X).
\]
把 \(A=\prod(1+a_iX)\)，记
\(Q(T)=\prod_i\Gamma(1+a_iT)/\Gamma(1-a_iT)\)。
由 \(A/B=e^X+O(X^{2n+1})\)，多项式 \(AB-A'B+AB'\) 至少有 \(2n\) 阶零点。其最高项立即给出
\[
 1-(\log(A/B))'=\frac{(-1)^n X^{2n}}{D^2 A(X)B(X)}.
\]
取 \(0\le T\le1\)，\(A(T)\ge1\)，\(B(T)\ge1-T/2\)，后者来自交错级数。Weierstrass 乘积逐项求导给出
\[
 (-1)^nD^2\left(\gamma+\frac{Q'(T)}{Q(T)}\right)
 =\sum_{r\ge1}\frac{T^{2n}}{r^{2n+1}A(T/r)B(T/r)}.
\]
因 \(A(X)\to e^{X/2}\) 在有界复圆盘上一致收敛，\(T=1\) 时右侧趋向 1。积分后有
\[
 (-1)^n (2n+1)D^2(\log Q(1)+\gamma)\to1 .
\]
特别地 \(D^2(\log Q(1)+\gamma)\) 绝对值趋于零且始终非零。

## 直接有理求和的限制

若存在固定正整数 \(b\)，使无穷多个 \(n\) 满足 \(bD^2\log Q(1)\in\mathbb Z\)，则 \(\gamma\) 无理。这一整性没有得到证明。即使改用对数导数，也不能直接将上式中的有理函数写成有理函数的一阶差分。

事实上在 \(T=1\) 时，右边求和项作为 \(r\) 的函数在 \(r=0\) 有留数 \((-1)^nD^2\)。它在其他整数点无极点，由 \(A(\pm1/r)>0\) 即得。任何有理函数的差分 \(R(r+1)-R(r)\) 在所有整数点的留数之和必为零。由此可见用有理差分计算整个右侧会受到限制。

## 精确去掉首项与相邻分母检验

记 \(D_n=(2n)!/n!\)，\(R_n=(4n+2)^2=D_{n+1}^2/D_n^2\)。把每个 Gamma 参数加一，得到
\[
 Y_n=D_n^2\log\prod_i\frac{\Gamma(2+a_i)}{\Gamma(2-a_i)}.
\]
Gamma 递推乘上 \(A(1)/B(1)\)，恰好去掉误差和式的 \(r=1\) 项。因此
\[
 0<(-1)^n(Y_n-D_n^2(1-\gamma))
 \le \frac{2}{2n+1}\sum_{r\ge2}r^{-2n-1}
 \le\frac{(1+1/n)4^{-n}}{2n+1}.
\]
记 \(\|y\|\) 为到最近整数距离。有二分结论
\[
 \gamma\in\mathbb Q\ \Longrightarrow\ \lim R_n\|Y_n\|=0,\qquad
 \gamma\notin\mathbb Q\ \Longrightarrow\ \limsup R_n\|Y_n\|\ge1.
\]
前半由每个固定整数最终整除 \(D_n\) 得到。后半若极限上界严格小于 1，取最近整数 \(k_n\)，则
\[
 |k_{n+1}-R_nk_n|
 \le\|Y_{n+1}\|+R_n\|Y_n\|+|Y_{n+1}-R_nY_n|<1
\]
最终成立。由此 \(k_n/D_n^2\) 最终为固定有理数，但其极限是 \(1-\gamma\)。故只需在无穷多层取得 \(R_n\|Y_n\|>1/2\) 即可证明无理性。这里仍需对变动的 Gamma 参数取得下界。
