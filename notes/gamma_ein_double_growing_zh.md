# 增长阶数下保留固定比例的原点消失阶

令 \(0<\beta<1\)，\(s\ge1\) 固定，取
\[
 \kappa>0,\qquad R>0,\qquad
 \beta+\kappa\log(2\cosh(R/2))<1.
\]
置 \(j=\lfloor\kappa\log L\rfloor,\ a=\lfloor j/2\rfloor,\ y=e^w\)，并定义
\[
 Z_l=y^{a-l}(y-1)^l,\qquad G_l=f(Z_l)\qquad(l=j,j+1).
\]
每个参数组都给出趋于 \(\gamma\) 的组合
\[
 (j+1)G_j-jG_{j+1}-aw
\]
因为 \(Z_j^{j+1}/Z_{j+1}^j=y^a\)。极限是固定 \(L\) 后令实数 \(w\) 趋于正无穷。

考虑
\[
 A=\sum_{k=0}^s w^k B_k,\qquad B_k=P_k(y,1/y,G_j,G_{j+1}).
\]
假设 \(P_k\) 有整数系数，总次数及系数绝对值之和的对数均不超过 \(L^\beta\)，且 \(\operatorname{ord}_0 A\ge L\)。令 \(M=\min_k\operatorname{ord}_0 B_k\)。定义
\[
 c=\log\coth\left(\frac{\pi^2\lceil s/2\rceil}{2R}\right),\qquad
 b=\frac{1+\beta}{\kappa}-\log(2\sinh(R/2)).
\]
则 \(b>0\)，且
\[
 M\ge\left(\frac{c}{b+c}-o(1)\right)L .
\]

## 证明

先设 \(M<L\)。在 \(|\Re w|\le R\) 中，由
\(Z_l=e^{(a-l/2)w}(2\sinh(w/2))^l\) 可知
\(|Z_l|\le e^R(2\cosh(R/2))^l\)。由参数要求，全部 \(B_k\) 的对数模至多 \(o(L)\)。

同[重复零点](gamma_ein_double_repeat_zh.md)的证明，把 \(B_k\) 除以 \((2\sinh(w/2))^M\)。在两条边上分母绝对值至少为 \((2\sinh(R/2))^M\)。用条带映射、最近的 \(s+1\) 个周期点及插值，得到任一非零的首项系数 \(b_k=[w^M]B_k\) 满足
\[
 \log |b_k|\le -M\log(2\sinh(R/2))-(L-M)c+o(L).
\]
此处 \(R,s\) 均固定。为在无穷条带上使用有界形式，可把相应函数除以 \((2R+w)^s\)，其在插值点处只造成固定损失。

另一方面 \(b_k=[x^M]B_k,\ x=y-1\)。指数积分的各求和指标之和至多为 \(N=\lfloor M/j\rfloor\)。故分母整除 \((N!)^2\)。若 \(N\le L^\beta\)，其对数为 \(o(L)\)。若 \(N>L^\beta\)，将[分段分母估计](gamma_ein_double_repeat_zh.md)中的 \(N\) 改成这里的值，得到
\[
 -\log|b_k|\le N(\log N+\beta\log L)+O(N)
 \le M(1+\beta)/\kappa+o(L).
\]
于是 \((L-M)c\le M b+o(L)\)，结论成立。

当 \(s\) 固定且 \(R\) 固定时，这一估计给出了正比例。若让 \(s\) 增长，\(c\) 会随 \(s/R\) 指数下降。
