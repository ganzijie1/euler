# 半阶以上素数的第二层分母

令 \(p\ge5,\ p\le N-1<2(p-1)\)，记 \(R=N-p\)，沿用[幂矩](gamma_cm_gregorybands_zh.md)和 \(B(z)=z/(-\log(1-z))\)。假设 \(M_1=0\)，则
\[
 pS\equiv -\frac{M_p}{p!}
 -\sum_{\substack{0\le i\le R\\i\ne1}}
 \frac{[z^i]C(1-z)B(z)^2}{i-1}\pmod p .
\]
第一项在 \(\sum a c_a\log a=0\) 时模 \(p\) 为零。因为
\[
 M_p/p=\sum_a c_a(a^p-a)/p,
\]
对 \(p\nmid a\) 用费马商的乘法可加性，对 \(p\mid a\) 其贡献为 \(-c_a a/p\bmod p\)。后者也为零，因为 \(a\le N<2p\) 且加权对数条件强制 \(c_p=0\)。前者用各素数的加权赋值和为零即可。

## 推导

除 \(q_p/p\) 外，仅 \(q_{p-1+i}\) 可能贡献，且由[首层展开](gamma_cm_gregorybands_zh.md)，
\(p q_{p-1+i}\equiv-[z^i]C(1-z)B^2\)。另由 \(w=-\log(1-z)\) 的换元，
\[
 q_p=[w^p]\left(\frac{w}{1-e^{-w}}\right)^p \sum c_a e^{-aw}.
\]
次数 2 到 \(p-1\) 的指数项贡献均为零模 \(p\)，因为前因子到 \(p-2\) 阶可直接用 Frobenius。一次项为零。常数项用
\[
 f(a)=[z^p](1-z)^{a-1}B(z)=(-1)^p\int_0^1\binom{a-1+t}p\,dt
\]
得到 \(f(p)=-f(0)\)。由 \((1-z)^p-1\) 展开，\(f(p)-f(0)\equiv -1-p[z^{p-1}]B/(1-z)=0\bmod p\)，因 \(p[z^{p-1}]B\equiv-1\)。故 \(f(0)\equiv0\)。只剩最高次项，得公式。

[核验脚本](verify_gamma_cm_gregorysecond.py)使用等价形式。设 \(E_j\) 为 \(1,1/2,\dots,1/(R-1)\) 的初等对称函数，则
\[
 pS\equiv -M_p/p!+
 L\sum_{0\le i\le R,\,i\ne1} B_i
 -\sum_{r=2}^R \frac{(-1)^r M_r E_{r-1}}{r(r-1)}\pmod p .
\]
这是将 \(C(1-z)=\sum c_a e^{-aw}/(1-z)\) 代入，对常数项用 \((1/w)'=-1/((1-z)w^2)\)，高次项用 \((w^{r-1})'=(r-1)w^{r-2}/(1-z)\) 后逐项求和。最后用 \([z^{R-1}]e^{uw}/(1-z)=\prod_{j=1}^{R-1}(1+u/j)\)。共核对 7660 组。

