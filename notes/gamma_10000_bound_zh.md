# 欧拉常数有理分母的有限排除

若 \(\gamma=p/q\)，其中 \(p,q\) 互素且 \(q>0\)，则 \(q>10^{10000}\)。这里用两套可复算的整数区间证书。此结论只排除有限范围，未作纪录或首创性判断。

## 共同的最后一步

两次计算均先严格确定整数 \(l,u,F\) 使 \(l/F\le\gamma\le u/F\)，再找整数 \(a,b,c,d\)，其中 \(b,d>0\)。直接用大整数核对
\[
 aF<bl,\qquad du<cF,\qquad bc-ad=1,\qquad b+d>10^{10000}.
\]
于是 \(p/q\) 若在区间内，\(bp-aq,cq-dp\) 均为正整数。由
\[
 q=d(bp-aq)+b(cq-dp)
\]
得所述结论。无需信任连分数搜索过程中选取的方向。

## 泊松平均

[复算程序](verify_gamma_poisson_bound.py)只需 Python 标准库。置 \(x=2^{16}\)，令
\[
 P(x)=e^{-x}\sum_{j\ge0} H_j x^j/j!
 =\int_0^x(1-e^{-t})\,dt/t.
\]
等式可由 \(H_j=\int_0^1(1-v^j)/(1-v)\,dv\) 求和得到。由 [DLMF 6.2.4](https://dlmf.nist.gov/6.2.E4)，或由分部积分及 \(\int_0^\infty e^{-t}\log t\,dt=-\gamma\)，
\[
 \gamma=P(x)-\log x-\int_x^\infty e^{-t}\,dt/t .
\]
末项在 0 与 \(e^{-x}/x\) 之间，小于 \(2^{-71000}\)，因为 \(e^4>32\)。

令
\[
 U_j=\sum_{k\ge j}\frac{x^{k-j}j!}{k!},\qquad
 V_j=\sum_{k\ge j}(H_k-H_j)\frac{x^{k-j}j!}{k!}.
\]
在 \(j=3x\)，相邻幂级数权重比小于 \(1/3\)，由几何级数及其导数得 \(1\le U_j\le2,\ 0\le V_j\le2\)。按
\[
 U_{j-1}=1+(x/j)U_j,\qquad
 V_{j-1}=(x/j)(V_j+U_j/j)
\]
向后递推，\(P(x)=V_0/U_0\)。每步在 \(F=2^{71000}\) 的网格上向两侧取整。对数利用
\(\log 2=2(\operatorname{arctanh}(1/5)+\operatorname{arctanh}(1/7))\)。
对 \(v=5,7\)，从 \(m=\lfloor71001/4\rfloor+1\) 项截断，剩余的 \(\sum_{j\ge m}v^{-2j}/(2j+1)\le v^{-2m}/(1-v^{-2})<1/F\)。程序用反向递推包住两侧。运行结果为 \(u-l<2^7\)，\(b+d\) 的二进制长度为 33220。

## 修正贝塞尔函数

[另一复算程序](verify_gamma_bessel_bound.py)使用 [Brent 与 Johansson 论文公式 (1)](https://arxiv.org/pdf/1312.0039#page=1)。取 \(n=2^{14},\ a_j=n^{2j}/(j!)^2,\ b_j=H_ja_j\)，则
\[
 \gamma=\frac{\sum b_j-K_0(2n)}{\sum a_j}-\log n .
\]
由 [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9) 的积分表示 \(K_0(2n)=\int_0^\infty e^{-2n\cosh t}\,dt\) 及 \(\cosh t\ge1+t^2/2\)，有 \(0<K_0(2n)\le e^{-2n}\sqrt{\pi}/(2\sqrt n)<2^{-2n}\)。用 \(F=2^{73000}\) 分别向下、向上计算到 \(4n\) 项，之后两列相邻比均小于 \(1/2\)，故两条尾和各小于对应的最后一项。用 \(\log 2=2\operatorname{arctanh}(1/3)\)，每项向下取整最多损失一格，截断于 \(F/3^{2j+1}<1\) 时尾和在乘 2 前不足两格。最终 \(u-l<2^{20}\)。连分数搜索达到第 19365 步，\(b+d\) 的二进制长度为 33223。

运行两个程序需启用 Python 的断言。它们各自输出四个整数的十六进制字符串的 SHA-256 摘要，便于比对。两次所得右端点相同，左端点不同。证明使用程序内部的精确交叉乘积，哈希不参与证明。

