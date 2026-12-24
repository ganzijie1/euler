# 有限移位的一阶比较量与对数多项式

令 \(G(s)=\Gamma(1+s)\)，定义
\[
 Q_{jk}(t)=\frac{t^j}{j!}[z^k]\frac{t^z}{U_j(z)},\qquad
 U_j(z)=\prod_{i=1}^j(1+z/i).
\]
它们是 \(t,\log t\) 的有理系数多项式。考虑 \(W\) 为 1 和所有 \(Q_{jk}-Q_{0k}\) 的实张成，\(1\le j\le N,\ 0\le k\le m\)。记
\[
 d_{N,m}=\inf_{P\in W}\int_0^\infty |\log t-P(t)|e^{-t}\,dt.
\]
对于充分大的 \(N\) 及 \(m\ge1\)，有绝对常数 \(C,c>0\) 使
\[
 e^{-CNm}\le d_{N,m}\le e^{-cN\sqrt m}.
\]
由于 \(\int e^{-t}Q_{jk}(t)\,dt=[z^k]G(z)\)，\(P\) 在 1 上的系数就是其积分。任取有理系数组合即可得到 \(-\gamma\) 的有理逼近。这个存在性估计还不控制该系数的既约分母。

## 对偶问题

由 \(L^1\) 对偶和 Hahn–Banach 定理，距离等于满足 \(|h|\le1,\ h\perp W\) 的实函数的 \(|\int h(t)\log t\,e^{-t}dt|\) 的上确界。设
\[
 R(s)=G(s)^{-1}\int_0^\infty t^s h(t)e^{-t}\,dt .
\]
则正交条件等价于 \(R(0)=0\) 且 \(R(j+z)=R(z)+O(z^{m+1})\)，因为 \(G(0)=1\)。目标为 \(|R'(0)|\)。[正密度构造](gamma_laplace_positive_zh.md)减去原密度再除以 \(e^{-t}\)，立即给出下界。

## 向右延拓

在 \(\Re s\ge0\) 上由 Gamma 乘积，
\[
 |R(s)|\le \exp(\pi|\Im s|/2).
\]
事实上在该半平面 \(G(\Re s)/|G(s)|\) 至多等于 \((\sinh(\pi|\Im s|)/(\pi|\Im s|))^{1/2}\)。因此 \(V(s)=R(s+1)-R(s)\) 有同样上界乘 2，且在 \(j=1,\ldots,N-1\) 至少消失 \(m+1\) 阶。

以下先设 \(m\) 大于一个绝对常数。取 \(H=\lfloor\epsilon N\sqrt m\rfloor\ge2N\)，\(\epsilon>0\) 充分小，令 \(D=100H\)，\(I=[N/3,2N/3]\cap\mathbb Z\)。在右半圆盘 \(|s|\le D\) 内对
\[
 V(s)\prod_{j\in I}\left(\frac{s+j}{s-j}\right)^m
 \exp\left(-\frac{10m s}{D^2}\sum_{j\in I}j\right)
\]
应用最大模原理。直边上的乘因子模为 1，圆弧上由
\[
 \log|(s+j)/(s-j)|\le 2j\Re s/|s-j|^2
\]
可知乘因子模不超过 1。因此对 \(x=\Re s\ge0,\ |s|\le2H\)，利用
\(\log|(s+j)/(s-j)|\ge 2jx/|s+j|^2\)，有
\[
 \log|V(s)|\le O(1)+50\pi H-c_0mN^2 x/(|s|+N)^2
\]
其中 \(c_0>0\) 绝对。对 \(N/2-1\le x\le H+1,\ |\Im s|\le1\) 及 \(x=H-1/2,\ |\Im s|\le H\)，负项至少有常数倍 \(mN^2/H\) 的绝对值。选小 \(\epsilon\) 后这两处均有 \(|V|\le e^{-c_1 H}\)。

由 Cauchy 估计沿实轴逐次相加，\(R'(H)=R'(\lceil N/2\rceil)+O(H e^{-c_1H})=R'(0)+O(H e^{-c_1H})\)。将
\[
 \pi^2 R(s)/\sin^2(\pi s)
\]
沿以 \(H\) 为中心、水平半宽 \(1/2\)、垂直半高 \(H\) 的矩形积分。唯一留数为 \(R'(H)\)。两条竖边合并为 \(V\) 的积分，水平边由正弦平方分母给出 \(O(e^{-3\pi H/2})\)，故上界成立。

对有界 \(m\ge1\) 只需 \(m=1\)。令 \(d\mu=(1+h)e^{-t}dt\)，其 \(M/G=1+R\) 在全部节点的一阶展开为 \(1+R'(0)z\)。应用[正测度上界](gamma_laplace_positive_zh.md)得到所需 \(e^{-cN}\)。

