# 用变号乘子同时清除矩的分母

沿用[正定矩阵对](gamma_positive_laguerre_zh.md)的矩，记 \(\mathcal P(x^k)=p_k,\ \mathcal Q(x^k)=Q_k\)，按线性延拓。取
\[
 l=\lfloor n^{3/4}\rfloor,\quad d=\lceil 5n/\log n\rceil,\quad
 j=n-1-l-\lceil d/2\rceil,\qquad Y=x^{2l}(j!L_j)^2 .
\]
对所有充分大的 \(n\)，存在整数多项式 \(U\)，次数至多 \(d\)，系数绝对值不超过 \(n\)，使得
\[
 A=\mathcal P(YU)\in\mathbb Z,\quad B=\mathcal Q(YU)\in\mathbb Z_{>0},
 \qquad \log(A/B-\gamma)=-(8+o(1))\sqrt n .
\]
还可额外指定正整数 \(M\)，当 \(\log M\le 0.4n\) 时同时要求 \(M\mid A,B\)。

## 算术条件

由[显式求和](gamma_positive_primes_zh.md)，\(D=\operatorname{lcm}(1,\dots,2n)^2\) 清除全部 \(p_k,\ k\le2n-2\) 的分母。让 \(V\) 的系数在 \(0,\ldots,n\) 变化，记录
\[
 (D\mathcal P(YV)\bmod DM,\quad\mathcal Q(YV)\bmod M).
\]
由素数定理，可能记录数至多 \(DM^2\le\exp((4.8+o(1))n)\)，而输入数是 \(\exp((5+o(1))n)\)。取相同记录的两个不同输入之差，调整符号使最高次系数为正即得 \(U\)。

## 实误差的符号与速度

记 \(r=\deg U,\ c=[x^r]U\)。当 \(x\ge2n\)，
\[
 |U(x)-cx^r|\le nx^r/(x-1),\quad
 \tfrac13 cx^r\le U(x)\le 2cx^r .
\]
置 \(m=2l+r,\ a=4-\epsilon,\ b=4-\epsilon/2\)，其中 \(0<\epsilon<1\)。除去公共因子 \((j!)^2\)，由[右端点矩方法](gamma_gompertz_hankel_zh.md)，分母在 \(x\ge bn\) 的部分至少为常数倍的 \(c(bn)^m\)。对 \(x\le an\)，用 \(|U(x)|\le n(r+1)(an)^r\) 和 \(x^2 K_0(2\sqrt x)=O(1)\)，得分母与误差积分在这一段的绝对值均至多
\[
 e^{O(\sqrt n+\log n)}(an)^m .
\]
紧支撑项用 \(|L_j(x)|\le e^{2\sqrt n}\) 得到相同上界。相对于上述分母下界，这些项为 \(e^{-\Omega_\epsilon(n^{3/4})}\)。

在 \(x>(4+\epsilon)n\) 处，比较 \(x^m\) 与 \(x^{2\lfloor m/2\rfloor}+x^{2\lceil m/2\rceil}\)，两者对应的平方多项式次数均小于 \(n\)。右尾估计给出这段分母占比指数小。这里两平方若次数相差一，则较高次的全积分至多是较低次的 \(O(n^2)e^{O(\sqrt n)}\) 倍，由乘 \(x\) 范数界和 \(100n\) 外尾估计可得。也可直接用 Laguerre 递推控制 \(m+2\lfloor\epsilon n/16\rfloor\) 次矩，因 \(m=o(n)\) 而得到相同结论。

中段上两密度的比为 \(2K_0(2\sqrt x)/I_0(2\sqrt x)\)，严格递减。夹逼后令 \(\epsilon\downarrow0\) 即得结论。

## 还缺多少

原始分母有 \(\log B=(2+o(1))n\log n\)，由上面下界、乘 \(x\) 的范数估计和 Stirling 公式得到。指定的整除量只有指数级。要利用这些逼近证明无理性，仍需控制约分后分母或找到更强的整数线性形式。

## 有限算例

[核验脚本](verify_gamma_positive_signed.py)用格基约化找小系数乘子，整除性用整数精确核验，正误差用 150 位小数作数值检查。小下标单独选取 \(j,l,d\)，用 \(n=j+l+1+\lceil d/2\rceil,\ M=2^{\lfloor n/2\rfloor}\)，不要求满足渐近取参公式。

| \(n\) | 最大系数绝对值 | \(B\) 的二进制位数 | \(M\) 的位数 | 最大公因数的位数 |
|---|---|---|---|---|
|25|18|205|13|13|
|42|33|423|22|24|
|62|47|701|32|32|
|86|75|874|44|44|

数据只描述脚本选到的四个向量，不能推断全部向量的约分程度。
