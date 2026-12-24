# 线性下标的倍增配对插值

固定 \(n=2^\ell,\ \ell\ge1,\ 0\le m\le n\)，令 \(x_j=(n/(n+j))^2\)，下标 \(0\le j\le m\)。取有理权重
\[
 \sum_j w_j=\ell,\qquad
 \sum_j w_j x_j^r=-\frac{1}{1-4^{-r}},\quad 1\le r\le m.
\]
令 \(h_k=H_k-1/(2k)\)，
\[
 A=h_n+\sum_{j=0}^m w_j(h_{n+j}-h_{2(n+j)}).
\]
则 \(A<\gamma\)。当 \(m=\lfloor\alpha n\rfloor,\ 0<\alpha\le1\)，有 \(-\log(\gamma-A)\asymp_\alpha n\)。

## 恒正余项

对函数 \(f\) 定义
\[
 L(f)=\ell f(0)+\sum_{r\ge0}\big(f(0)-f(4^{-r})\big).
\]
仅用零点附近光滑的函数。令 \(I\) 为上述 \(x_j\) 上的次数至多 \(m\) 插值，故 \(L(If)=\sum w_j f(x_j)\)。设 \(u=t^2/n^2>0,\ F(x)=x/(1+ux),\ G(x)=F(x)-F(x/4)\)。由望远镜求和 \(L(G)=-F(1)\)。Binet 公式及 \(\log n=\ell\log 2\) 给出
\[
 \gamma-A=n^{-2}\int_0^\infty [F(1)+L(IG)]\,\frac{2t\,dt}{e^{2\pi t}-1}.
\]

写 \(P(x)=\prod_j(1-x/x_j)\)，
\(B(u)=u^m\prod_j x_j/(1+ux_j)\)，其中乘积中每个因子为 \(x_j/(1+ux_j)\)。直接清分母得
\[
 F(x)-IF(x)=-\frac{B(u)P(x)}{1+ux}.
\]
于是设 \(b=B(u/4)/(4B(u))=\prod_j(1+ux_j)/(4+ux_j)\)，此处也对整个分式取乘积。令
\(q(x)=(1+ux)^{-1}-b(1+ux/4)^{-1}\)，则
\[
 F(1)+L(IG)=B(u)L(Pq).
\]
在 \(x=1\) 时 \(P(x)=0\)，在 \(x=4^{-r},\ r\ge1\) 时因 \(x_j\ge1/4\) 有 \(0\le P(x)\le1\)。同时 \(0<b<1\)，且
\[
 q(0)-q(x)=\frac{ux}{1+ux}-b\frac{ux}{4+ux}\ge0.
\]
故 \(q(0)-P(x)q(x)\ge0\)，整个余项至少为 \((\ell+1)B(u)(1-b)>0\)。

## 大小

由 \(1-P(x)\le4(m+1)x\) 对 \(0\le x\le1/4\) 成立，得到 \(L(Pq)\ll \ell+1+\log(2+m+u)\)，只需对各项使用常数界与 \(O((m+1+u)4^{-r})\) 的较小者。取 \(B(u)\le u^m\)，由 [Binet 矩](gamma_cm_interpolate_zh.md) 和 Stirling 公式得
\[
 \gamma-A\le\exp\big(-(2\alpha(1+\log(\pi/\alpha))+o(1))n\big).
\]
下界限制到 \(n<t<n+1\)，此时 \(1-b\) 一致远离零，\(B(u)\ge e^{-O(n)}\)，得到结论。

