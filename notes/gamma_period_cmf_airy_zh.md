# 三阶有理逼近误差在临界带的 Airy 极限

在[首根反演](gamma_period_cmf_edge_zh.md)的记号下令 \(z=1\)，取 \(r>1\) 为 \(2r(r-1)^2=n\) 的根，定义
\[
 s_*=r^2,\quad H(s)=s+n/(\sqrt s-1),\quad
 d_*=H(s_*)=3r^2-2r,\quad
 \lambda^3=\tfrac12(s\partial_s)^2H(s_*) .
\]
于是 \(\lambda^3\sim 3r^2/4\)。在实参数 \(x=(d-d_*)/\lambda\) 的任意固定有界区间内，一致地有
\[
 F_{n,d}(1)=
 \frac{-2 e^{s_*}s_*^{-d}(1-1/r)^{2n}J(1/r)}{\lambda}
 \{\operatorname{Ai}(x)+o(1)\}.
\]
下述推导待复核。这里可按竖直积分定义 \(\operatorname{Ai}(x)=\int_{1-i\infty}^{1+i\infty}\exp(v^3/3-xv)\,dv/(2\pi i)\)。

## 证明

写 \(P(s)=s-d\log s+2n\log(1-s^{-1/2})\)，其对数导数为 \(H(s)-d\)。在 \(s_*\) 上 \(s\partial_s H=0\)。令 \(s=s_*\exp(v/\lambda)\)，对有界 \(v\) 有
\[
 P(s)-P(s_*)=-xv+v^3/3+O((1+|v|)^4/\lambda).
\]
沿 \(\sigma=s_*e^{1/\lambda}\) 的竖线反演，取 \(s=\sigma(1+it)\)，则 \(v=1+\lambda\log(1+it)\)。代入 \(t=w/\lambda\)，固定 \(w\) 时 \(v\to1+iw\)，其余因子 \(J(s^{-1/2})/J(1/r)\to1\)。

前文全轴实部上界中 \(\log(1+t^2)\) 的系数恰为
\[
 \frac12\{H(\sigma)-d-(s\partial_s H)(\sigma)\}
 =-\lambda^2+O(\lambda).
\]
所以有一致可积控制，例如大 \(n\) 时可用 \(C(1+w^2/8)^{-2}\) 控制换元后归一化的被积函数。支配收敛给出公式。由于 \(U(1)>0\)，在 Airy 函数远离零的区间，逼近 \(-V(1)/U(1)\) 减去 \(\gamma\) 的符号与 \(\operatorname{Ai}(x)\) 一致。

## 数值核对

用[区间符号程序](../check_gamma_period_cmf_edge.py)的 signs，取 \(n=k^3,\ k=6,10,16,20,24\)，每组按 \(x=-4.7,-3,-1,0\) 将 \(d_*+\lambda x\) 取最近整数。在这二十个位置上，\(F(1)\) 经区间算术验证的符号均依次为负、正、负、负，与数值计算的 \(-\operatorname{Ai}((d-d_*)/\lambda)\) 一致。这里只检验符号。

## 约分后的误差

若 \(x\) 保持在 Airy 函数非零的紧集上，按首项和 Stirling 公式，
\[
 \log |d!F_{n,d}(1)|=(3\log3-6+o(1))r^2.
\]
其中 \(J(1/r)\) 只产生对数级误差，这可由积分中取 \(0<v<1/n\) 的下界及全区间的上界得到。另一方面 \(U\) 的相邻权重比为 \((n-i)^2/((i+1)^2(d+i+1))\)，在 \(i\sim tr^2\) 处趋于 \(4/(t^2(t+3))\)。最大项在 \(i\sim r^2\)，用阶乘公式取对数得
\[
 \log (d!U(1))/r^2\to\int_0^1\log(4/(t^2(t+3)))dt=3+3\log(3/4).
\]
故
\[
 \log|{-V(1)}/{U(1)}-\gamma|=(3\log4-9+o(1))r^2.
\]
在[既约高度推导](gamma_cmf_three_full_zh.md)成立的前提下，取其中 \(m=n+d\) 并将求和下标反转，则既约分母 \(q\) 满足 \(\log q\sim n\log n\)。因此 \(q|{-V(1)}/{U(1)}-\gamma|\) 在这一范围趋于无穷。这里未包含 \(x\) 向 Airy 零点逼近的情形。
