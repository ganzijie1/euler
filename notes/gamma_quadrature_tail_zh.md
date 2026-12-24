# 有限截断后遗漏的积分

沿用[双向矩的 Mellin 变换](gamma_quadrature_mellin_zh.md)。令 \(L=(\log2)^2\)，并记
\[
 R(x)=\frac{x}{1+x}-\sum_r\beta_r\frac{rx}{1+rx},\qquad
 B(x)=\log(1+x)-\sum_r\beta_r\log(1+rx).
\]
有 \(B'=R/x\)，\(B(0)=B(+\infty)=0\)，在正无穷 \(B,R=O_n(x^{-n-1})\)。记 \(M(g;s)=\int_0^\infty x^{s-1}g(x)\,dx\)。则
\[
 M(R;s)=-(1-\widehat\beta(s))\pi/\sin(\pi s)=-Ls+O(s^3),
 \quad M(B;s)=-M(R;s)/s=L+O(s^2).
\]
两式先在 \(-1<\Re s<0\) 推导，再延拓至零点。

## 有限和

设 \(V_m(x)=\sum_{k=1}^m R(x/k)/k\)。虽有 \(V_m(x)\to V(x)\)，在零点却有
\[
 M(V_m;0)=0,\qquad M'(V_m;0)=-LH_m .
\]
故不能逐项积分后直接取极限。把遗漏的尾和用连续积分修正，令
\[
 W_m(x)=V_m(x)+\int_m^\infty R(x/t)\frac{dt}t=V_m(x)+B(x/m).
\]
这时 \(M(W_m;0)=L,\ M'(W_m;0)=-L(H_m-\log m)\)。在每个有限层，若把 \(\gamma=a/b\) 代入检验，得到的数为
\[
 \int_0^\infty W_m(x)(a+b\log x)\frac{dx}x=L(a-bH_m+b\log m).
\]
对 \(m>1,b\ne0\)，括号由 Hermite–Lindemann 定理必非零。其极限仍可能是零。

## 修正后的收敛

用 \(g_x(t)=R(x/t)/t\)，在 \(k-1\) 与 \(k\) 间比较端点值和积分，得到
\[
 |V(x)-W_m(x)|\le\int_m^\infty |R(x/t)+(x/t)R'(x/t)|\frac{dt}{t^2}.
\]
换元 \(y=x/t\) 后有
\[
 \int_0^\infty |V-W_m|(1+|\log x|)\frac{dx}x
 \ll_n (1+\log m)/m .
\]
常数由 \(R+yR'\) 的带权绝对积分控制。这验证了修正项足以恢复极限，也说明有限层的非零值没有给出一致正下界。
