# 正中心阶乘加入低次修正因子

沿用[中心阶乘](gamma_bernoulli_central_zh.md)的 \(n,P,D,\rho\)。令 \(G\in\mathbb Q[t]\) 满足 \(G(-n^2)=1\)，在 \([0,\infty)\) 非负，次数 \(d=o(n)\)。定义有理逼近
\[
 a(G)=(1-b)f_n+b f_{n/2}
 -\frac1D\int_0^\infty\frac{P(t)G(t)-D}{t+n^2}\rho(t)\,dt.
\]
若 \(B\) 为 \(G\) 的系数公分母，则
\[
 \log\big(\operatorname{den}(a(G))(\gamma-a(G))\big)
 \ge(2-\log4)n-2\log B-o(n).
\]
特别地，若 \(\limsup n^{-1}\log B<1-\log2\)，则清分母后的正误差发散。

## 大素数

对 \(n+d+1<q<2n\) 且 \(q\nmid B\)，设 \(m=(q-1)/2\)。矩中仍只有 \(t^{m-1}\) 给出一次 \(q\) 分母，因为 \(n+d<q-1\)。在前篇的原点展开中以 \(U(t)G(t)\) 代替 \(U(t)\)，仍有 \(\deg(UG)\le m-2\)，且 \((UG)(-n^2)=U(-n^2)\ne0\bmod q\)。所以每个这样的 \(q\) 在最终分母中恰出现两次。素数定理给出对数下界 \(2n-2\log B-o(n)\)。

## 正误差下界

取 \(\delta=(d+1)/n\)，在 \(I=[\delta n^2/2,\delta n^2]\) 上有
\[
 \frac{P(t)\rho(t)}{D(t+n^2)}\ge4^{-n}e^{-o(n)} .
\]
事实上 \(P(t)\ge t((n-1)!)^2,\ \rho(t)\ge w(t/4)\ge e^{-\pi n\sqrt\delta}\)。在 \(I\) 中取 \(d+1\) 个等距点，在 \(-n^2\) 插值，得 \(1\le (C/\delta)^d\max_I G\)，其中 \(C\) 为绝对常数。由 Markov 多项式导数界，
\[
 \int_I G(t)\,dt\ge\frac{|I|}{8(d+1)^2}\max_I G\ge e^{-o(n)}
\]
因为 \(d\log(n/(d+1))=o(n)\)。常数多项式直接成立。将两式相乘即得正误差下界，整个论证不限制分子大小。

## 二进部分对低次修正的稳定性

记 \(v=v_2(b-1)\)，取 \(1\le d<n\)，若
\[
 v_2(B)+\lfloor\log_2 d\rfloor+v+1<b ,
\]
则充分大时 \(v_2(a(G))=-2n-b+v\)。因此在这一范围及 \(d=o(n)\) 下，前式可加强为
\[
 \log\big(\operatorname{den}(a(G))(\gamma-a(G))\big)
 \ge 2n-2\log B-o(n).
\]

写 \(P(t)=\sum P_r t^r\)，\(P_0=0\)。对 \(1\le r\le n\) 有
\[
 v_2(P_r)\ge b-1-v_2(r).
\]
事实上 \(\sum_{j<n} j^{2k}\) 对 \(k\ge1\) 被 \(2^{b-1}\) 整除，从 \(b=1\) 逐层将两个半区间配对即可。由 Newton 恒等式 \((n-r)P_r\) 是这些幂和的整数线性组合。对 \(r<n\) 用 \(v_2(n-r)=v_2(r)\)，最高项直接成立。

令 \(V=B(G-1)/(t+n^2)\)，则 \(V\in\mathbb Z[t]\) 且 \(\deg V\le d-1\)。对 \(1\le j\le d\)，记 \(i=r+j<2n\)。若 \(v_2(i)\le\lfloor\log_2d\rfloor\)，则 \(P_r\int t^{i-1}\rho(t)dt\) 的二进赋值至少 \(-2-\lfloor\log_2d\rfloor\)。否则 \(v_2(r)=v_2(j)\le\lfloor\log_2 d\rfloor\)，且 \(v_2(i)\le b\)，故用上面的系数界得到至少 \(-3-\lfloor\log_2d\rfloor\)。因此
\[
 v_2\left(B^{-1}\int P V\rho\right)
 \ge-3-\lfloor\log_2d\rfloor-v_2(B)>-2-b+v.
\]
与原始 \(T\) 的矩比较即得。尤其对奇数公分母、\(d\le n^{1-\epsilon}\) 的情形，\(\limsup n^{-1}\log B<1\) 即足以排除这类构造。
