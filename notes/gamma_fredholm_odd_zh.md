# 对称插值的误差与 Gamma 单项式的代价

对素数 \(p\ge5\)，取 \(1\le m\le(p-1)/2\)，记 \(a_j=2j-1,\ x_j=a_j/p,\ P=\prod_j a_j\)。设
\[
 L_j=\prod_{i\ne j}\frac{a_i^2}{a_i^2-a_j^2}
 =\frac{(-1)^{j-1}P^2}{4^{m-1}a_j(m-j)!(m+j-1)!},
 \quad
 Y=\prod_{j=1}^m
 \left(\frac{\Gamma(1-x_j)}{\Gamma(1+x_j)}\right)^{pL_j/(2a_j)} .
\]

## 误差和符号

写 \(E=\log Y-\gamma\)。则
\[
 (-1)^{m-1} E =
 \sum_{n\ge1}\int_0^1\prod_{j=1}^m\frac{t^2x_j^2}{n^2-t^2x_j^2}\,dt>0.
\]
因为 \(\log(\Gamma(1-x)/\Gamma(1+x))/(2x)\) 减去 \(\gamma\) 后为
\(\sum_{n\ge1}\int_0^1 t^2x^2/(n^2-t^2x^2)\,dt\)。在 \(x_j^2\) 插值到零，对每个简单分式用部分分式恒等式即得。

令 \(Q=\prod a_j^2/(p^2-a_j^2)\)。有
\[
 e^{-O(1)}p^{-2}Q\le |E|\le \zeta(2m)Q.
\]
上界逐项比较。下界取 \(n=1,\ 1-p^{-2}\le t\le1\)，被积函数的对数导数为 \(O(p^2)\)，由 \(1-x_j^2\ge1/p\) 即得。当 \(p=2m+1\) 时 \(Q=\binom{2m}m/16^m\)，故 \(\log|E|=-p\log 2+O(\log p)\)。

## 投影的长度

沿用[奇权重投影](gamma_fredholm_weight_zh.md)及其全部条件。由于所有 \(a_j\) 模 \(p\) 互不相差正负号，投影坐标绝对值为 \(p|L_j|/a_j\)。所以任意允许的表达式的指数绝对值和至少为 \(pL_1\)。给定表达式的指数绝对值和为 \(p\sum |L_j|/a_j\)，介于 \(pL_1\) 和 \(pL_1\pi^2/8\) 之间。这里
\[
 L_1=4m\binom{2m}m^2/16^m\to4/\pi,\qquad
 |L_j|\le L_1/a_j.
\]
这给出了指数绝对值和为 \(O(p)\) 的指数精度近似。

## 同时清除有理指数的分母

记 \(D\) 为全部 \(pL_j/(2a_j)\) 的最小公分母。则
\[
 \log D=(4\log2+2+o(1))m.
\]
二进分母在 \(j=1\) 时已达 \(4m+O(\log m)\) 阶，各项都至多为此量级，直接用阶乘赋值。奇数部分恰为 \(1,3,\ldots,2m-1\) 的最小公倍数。

为证明后一断言，取奇素数幂 \(q\le2m-1\)。每一阶的赋值贡献（略去外因子 \(p\)）为
\[
 2\lfloor(m+(q-1)/2)/q\rfloor
 -2{\bf1}_{q\mid a_j}
 -\lfloor(m-j)/q\rfloor-\lfloor(m+j-1)/q\rfloor.
\]
若 \(q\mid a_j\) 则为 \(-1\)，否则非负，因为最后两项的整部之和至多为 \(\lfloor(2m-1)/q\rfloor\)。令 \(a_j\) 等于相应素数不超过 \(2m-1\) 的最大幂，即同时取得各阶下界。再用素数定理。

当 \(p=2m+1\) 时 \(D|E|\) 增大。换取 \(m=\lfloor p/16\rfloor\)，由 \(x_j<1/8\) 和 Stirling 公式，
\[
 \log Q\le m(-2\log8-2-\log(1-1/64))+O(\log p),
 \qquad D|E|\le e^{-m}
\]
对充分大的 \(p\) 成立。于是
\[
 0<|D\gamma-\log(Y^D)|\le e^{-m}.
\]
此时 \(Y^D\) 是整数指数的 Gamma 单项式。关键缺口是 \(\log(Y^D)\) 没有整数性。上述奇权重投影甚至说明在所引假设下它不能是非零有理数，因为其指数具有非零奇权重。
