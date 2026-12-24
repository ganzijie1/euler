# 原节点只放开最高奇数次矩时的局部极限

令 \(p\ge5,\ q=p^h,\ m=(q-1)/2,\ D_m=\operatorname{lcm}(1,\ldots,2m)\)。沿用[原节点扰动](gamma_fredholm_fixed_zh.md)的 \(g_v\)，定义
\[
 W_v=\sum_{j=1}^m (-1)^j\binom{2m}{m-j} j\,g_v(j).
\]
则有
\[
 W_p/p^{h-1}\equiv\frac1{24}\binom{2m}{m}\pmod p,\qquad
 |W_\infty|\le\exp\left(-\left(\tfrac32\log3-\log2\right)q+O(\log q)\right).
\]
特别地 \(W_p/D_m\) 是局部单位。

## 局部的精确首项

按[加权矩的递推](gamma_fredholm_local_zh.md)，
\[
 W_p=-\binom{2m}m M_{h,1}/q,\quad
 M_{h,1}/p^{2h-1}\equiv
 \frac2p\sum_{j=1}^{(p-1)/2} j^2\log_p j\bmod p .
\]
第一式用 \(\sum_{-m\le j\le m}A_q(j)j^2=0\)。中央二项式的模 \(p\) 值为 \((-1)^m\)。

下面把右边算成 \(-1/24\)。对单位整数 \(j\) 记 \(f(j)=j\log_p j/p\bmod p\)。有
\(f(j+p)=f(j)+1\)，\(f(-j)=-f(j)\)，\(f(2j)=2f(j)+jf(2)\)。
记 \(d=(p-1)/2\) 及 \(E=\sum_{j=1}^{p-1} j f(j)\)。把 \(2j\) 约到 \(1,\dots,p-1\) 后重排，有
\[
 E=4E-2\sum_{j>d}^{p-1}j\bmod p
\]
因为平方和为零。于是 \(E=1/12\bmod p\)。又由 \(j,p-j\) 配对，
\(E=2\sum_{j\le d}jf(j)-\sum_{j\le d}j\)，其中最后的和为 \(-1/8\)。得到所述首项。

## 实误差

对任意函数 \(g\) 用 \(j=m-(m-j)\) 分解二项式加权和。对这里的奇函数，原式为双边和的一半，而双边和是两个 \(2m-1\) 阶差分的线性组合，系数绝对值为 \(m\)。由[原节点的积分估计](gamma_fredholm_fixed_zh.md)得到
\[
 |W_\infty|\le 2m\,\mathrm B(q-m,2m-2).
\]
用 Stirling 公式即得结论。

## 自由度的准确位置

修正 \(T_v(1,q)\) 为 \(T_v(1,q)+n_h W_v/D_m\)。若 \(0\le n_h<p^{3h+3}\)，则清分母后修正的实误差与原误差之比至多为
\(\exp(-(1-\log2)q+o(q))\)。给定任何 \(\xi\in\mathbb Z_p\)，都能在上述范围内选 \(n_h\) 使局部修正模 \(p^{3h+3}\) 等于 \(\xi\)，从而保留层间差模 \(p^{3h}\) 的值。

上述修正消去所有次数低于 \(2m-1\) 的多项式，也消去全部偶次幂。它在 \(2m-1\) 次幂上的双边和为 \((-1)^m(2m)!\ne0\)。因此在原中心差分精确求导的 \(0,\ldots,2m\) 次矩中，只有 \(2m-1\) 次受到影响。由奇次幂上的 Vandermonde 矩阵可逆，保留其他各矩时，奇对称扰动空间恰为一维。这说明实端非常精确的逼近、整数指数、相同节点与几乎全部多项式矩同时成立时，局部极限仍未确定。保留最后一项矩会固定原始系数，尚缺将此精确性转化为算术比较的方法。
