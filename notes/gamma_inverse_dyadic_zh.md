# 单个二次幂伸缩下，有理性会强制多大的分母

用[连续尺度的记号](gamma_inverse_logblock_zh.md)，取 \(L=2^k\ge d^\alpha\)，固定 \(\alpha>0\)，\(b\ne0\)。设 \(\gamma\) 有理，则对单个 \(D=\operatorname{den}Y_L\) 有
\[
 \log (|b| D)\ge(\theta-o(1))d\log L,\qquad
 \theta=\frac{\log(3+2\sqrt2)-1}{2\log(3+2\sqrt2)} .
\]
这里 \(\theta\) 约为 \(0.216\)。若有无穷多个阶数使左边低于 \((\theta-\delta)d\log L\)，其中 \(\delta>0\) 固定，即可证明无理性。

## 对数积分

令 \(\rho=3+2\sqrt2\)，取正整数 \(n\)。有
\[
 I_n=\int_0^1\frac{x^n(1-x)^n}{(1+x)^{n+1}}dx
 =u_n\log2+v_n,\quad
 u_n\in\mathbb Z,\quad \operatorname{den} v_n\mid \operatorname{lcm}(1,\ldots,n).
\]
事实上用 \(y=1+x\) 展开 \((y-1)^n(2-y)^n/y^{n+1}\)，负幂积分中出现的 \(2^{-j}\) 由分子 \(y^{n-j}\) 次项的因子 \(2^j\) 抵消。对数系数绝对值至多为 \(\rho^n\)，因为多项式 \((y+1)^n(2+y)^n\) 的 \(y^n\) 系数可用 \(y=\sqrt2\) 估计。又 \(x(1-x)/(1+x)\) 最大值为 \(\rho^{-1}\)，在 \(\sqrt2-1\) 取得。取最大点附近长 \(1/n\) 的区间可得
\[
 c\,\rho^{-n}/n\le I_n\le\rho^{-n}
\]
其中 \(c>0\) 固定。

## 代入一个尺度

记 \(E_L=b(\gamma+k\log2)-Y_L\)，有 \(|E_L|\le\epsilon=(C_0\log d/L)^d\)。取
\[
 n=\left\lfloor\frac{-\log\epsilon-3\log(-\log\epsilon)}{2\log\rho}\right\rfloor .
\]
则 \(\rho^n\epsilon<I_n/2\) 对充分大的 \(d\) 成立。由
\[
 u_n(Y_L-b\gamma)+bk v_n=bk I_n-u_n E_L,
\]
左端非零，绝对值不超过 \(2|b|k\rho^{-n}\)。若 \(\gamma\) 的分母为 \(q\)，左端分母整除 \(qD\operatorname{lcm}(1,\ldots,n)\)，由素数定理取对数得上述结论。

## 原始平移网格的检验

采用[平移差分](gamma_inverse_shift_zh.md)，\(a=d^3,\ b=(d!)^2\)。对任何整数 \(L\ge1\)，此族实际有
\[
 \log\operatorname{den}Y_L\sim La^2.
\]
对固定 \(j\ge1\) 取
\[
 L(a+d)^2/(j+1)<p<La^2/j .
\]
充分大时，\(p\) 超过所有单下标 \(L(a+i)\)，所有双下标在 \(jp\) 与 \((j+1)p\) 之间。故 \(pY_L\equiv-bH_j\not\equiv0\bmod p\)。先对有限个区间用素数定理，再令区间个数任意大，上界来自 \(2\operatorname{lcm}(1,\ldots,L(a+d)^2)\)。因此任取这些伸缩不会让原始网格达到所需阈值。


