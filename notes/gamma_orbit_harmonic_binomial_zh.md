# 二项式基中负一次项的公分母

沿用[标量逼近](gamma_orbit_harmonic_translate_zh.md)的 \(m,k_i,p_i\)，记
\[
 f(T)=(1-\sum k_i)\widehat h(T)+\sum k_i\widehat h(T/p_i),
 \quad \ell(Q)=[T^{-1}]Q(T)f(T).
\]
设 \(M_n\) 是 \(\ell(\binom{T}{j}),0\le j\le n\) 的最小正公分母。则
\[
 \log M_n=n\log n+O(n\log(2p_r)+\log(2n))
 \qquad(n\ge 2).
\]
因此 \(n\) 取前篇的 \(N\) 时，主项为 \(n\log n\)。这衡量的是整个整数值多项式空间的清分母代价，选取特殊子空间仍可能便宜得多。

## 局部计算

设 \(a_1=1-\sum k_i,\ a_{p_i}=k_i\)。由 Bernoulli 展开，应用 \(\ell\) 到 \((1+x)^T\) 给出
\[
 \sum_{j\ge0}\ell\left(\binom Tj\right)x^j
 =\sum_q a_q\left(\frac{q(1+x)^q}{(1+x)^q-1}-\frac q2\right)
 -\frac1{\log(1+x)} .
\]
令 \(p>p_r\) 为奇素数。右边求和部分是 \(p\) 整 Laurent 级数，因为每个 \(q\) 都是单位。设 \(A(x)=\log(1+x)/x\)。对 \(i\ge1\) 有
\[
 v_p([x^i]A)=-v_p(i+1)\ge-i/(p-1),
\]
等号仅在 \(i=p-1\) 成立。这由 \(p^b-1\ge b(p-1)\) 得到。把 \(A^{-1}\) 展开成 \(1-A\) 的几何级数，在次数 \(l(p-1)\) 处只有连续取 \(l\) 次 \(p-1\) 次项达到最小赋值 \(-l\)。故
\[
 v_p(M_n)=\left\lfloor\frac{n+1}{p-1}\right\rfloor\qquad(p>p_r).
\]
对较小素数，\(((1+x)^q-1)/(qx)\) 的 \(i\) 次系数是 \(\binom{q-1}i/(i+1)\)，满足同样的赋值下界。取逆再乘整系数多项式后仍满足此界，常数项的 \(q/2\) 也在允许范围内。因此所有素数都有相同的上界。

## 汇总

利用 \(\sum_{p\le y}\log p/(p-1)=\log y+O(1)\) 和 \(\sum_{p\le y}\log p=O(y)\)，对 \(p\le n+2\) 求和，舍去 \(p\le p_r\) 至多损失 \(O(n\log(2p_r))\)。两条素数估计也可由 Chebyshev 界及对 \(\log(\lfloor y\rfloor!)\) 逐素数计数得到。

任意在所有整数上取整数值的有理多项式均可用前向差分写成二项式基的整组合。因此整格换基无法改变这个公分母。这里没有对满足额外 Padé 消失条件的解格给出同样的下界。
