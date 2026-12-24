# 在同一座 Kummer 塔中分离实极限与算术平移

设 \(u=20/27,\ t=-\log u,\ a_n=u^{1/2^n}>0\)，\(S_m(x)=\sum_{k=1}^m x^k/k\)。作以下两个选择
\[
 d=2^n,\quad x=a_{4n},\quad
 W_n=\frac{1-a_{4n}}{1-a_{3n}},\qquad
 A_n=S_d(x^d),\quad B_n=S_{d^2}(x)-S_d(x).
\]
则在同一实分支
\[
 \log W_n+A_n=\gamma+\frac1{2d}+O(d^{-2}),
 \qquad \log W_n+B_n=-\frac1{2d}+O(d^{-2}).
\]
两者用的是同一个 \(W_n\)，可以在所有层、所有伽罗瓦元上使用逐项相同的相容根。两种代数修正又都属于 \(\mathbb Q(x)\)，同为次数 \(d^2\) 的多项式在 \(x\) 的取值，系数分母均整除 \(\operatorname{lcm}(1,\ldots,d^2)\)。

事实上 \(W_n=d^{-1}(1+O(d^{-3}))\)。对 \(b\ge0\)，有
\(0\le H_m-S_m(e^{-b})\le mb\)。
故两种代数修正分别为 \(H_d+O(d^{-2})\)、\(H_{d^2}-H_d+O(d^{-2})\)，由调和数渐近得到结论。

## 精确的层间关系

令 \(K_n=\mathbb Q(a_n)\)。5 处 Eisenstein 判据给 \([K_n:\mathbb Q]=2^n\)。写 \(U_n=1-a_n\)，则
\[
 N_{K_{n+1}/K_n}U_{n+1}=U_n,\qquad
 \operatorname{Tr}_{K_{n+1}/K_n}S_m(a_{n+1})=S_{\lfloor m/2\rfloor}(a_n).
\]
第一式来自 \(1-X^2=(1-X)(1+X)\)，第二式来自正负两根相加。
这里 \(W_n=U_{4n}/U_{3n}\) 由同一范数相容族给出，\(W_n\) 自身不宣称范数相容。
