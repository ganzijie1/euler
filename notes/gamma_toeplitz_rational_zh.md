# 分子为奇数的有理尺度公式

令 \(q,b\) 为互素正整数，\(q\) 为奇数。采用[两种取样](gamma_toeplitz_reciprocal_zh.md)中的 \(T_q\)。定义
\[
 H(y)=\sum_{j=1}^{q-1}(-1)^j y^{[bj]_q},\quad
 K(y)=\frac{y^q(1-y^b)-(1+y^b)H(y)}{1-y^q}
       =\sum_{i=1}^{b}k_i y^i .
\]
其中方括号表示最小非负剩余。则
\[
 b\beta_{q/b}=T_q(2b)+2q\sum_{i=1}^b k_i
 \left(\log\frac{\Gamma(i/(2b))}{\Gamma((b+i)/(2b))}
       -\frac12\log\frac{2b}{q}\right).
\]

## 分解

在模 \(1-y^q\) 下，\((1+y^b)H(y)=1-y^b\)，由交错项相消可知。故 \(K\) 为整系数多项式，常数项为零且最高项恰为 \(y^b\)。模 \(1+y^b\) 有 \(K(y)=2y^q/(1-y^q)\)，其中分母可逆，因 \(q\) 奇且与 \(b\) 互素。结合常数项为零，知 \(K\) 只依赖于 \(q\bmod 2b\)。

令 \(y=e^{-t/q}\)。则
\[
 \frac{\tanh(bt/(2q))}{e^t-1}
 =\frac{H(y)}{1-y^q}+\frac{K(y)}{1+y^b}.
\]
与[阈值](gamma_toeplitz_zh.md)的 Mellin 计算相同，令 \(Z(s)\) 为两项的 Mellin 变换除以 \(\Gamma(s)\)，则 \(Z(0)=b/(2q)\) 及 \(\beta_{q/b}=(2q/b)Z'(0)\)。第一项的贡献为 \(\sum_{j=1}^{q-1}(-1)^j\log\Gamma(\{bj/q\})\)，按 \(j=2k,q-2k\) 配对即 \(T_q(2b)/(2q)\)。第二项每个单项式对应
\[
 (q/(2b))^s\left(\zeta(s,i/(2b))-\zeta(s,(i+b)/(2b))\right).
\]
在零点求导得到上式。

## 固定剩余类时

上述公式将偶数伸缩的大项精确写为 \(q\log q\) 与 \(q\) 的倍数。若取固定整数 \(d>1\) 且 \(d\equiv1\bmod 2b\)，则 \(q,dq,d^2q\) 三层上这些倍数的系数完全一致。记 \(Ef(q)=f(dq)\)，有精确等式
\[
 (E-d)^2T_q(2b)=b(E-d)^2\beta_{q/b}.
\]
于是三层取样可严格消除全部固定分母的 Gamma 项，极限为 \(b(d-1)^2\gamma\)。
