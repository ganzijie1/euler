# 保留全体平移 Jacobi 误差符号的常数变形

给定任意有限初段和 \(0<\epsilon<1\)。对每个充分小的实数 \(s\)，有一列有理数 \(H'_j\)，在给定初段上与 \(H_j\) 一致，且 \(L_j^4 H'_j\) 为整数，这里 \(L_j=\operatorname{lcm}(1,\ldots,j)\)，\(L_0=1\)。将
\[
 \gamma-H_j+\log(j+1)
 \quad\text{换成}\quad
 \gamma+s-H'_j+\log(j+1)
\]
以后，[所有平移 Jacobi 积分](gamma_prevost_jacobi_zh.md)的符号不变，绝对值比在 \(1\pm\epsilon\) 范围内。因此这些误差条件与四重分母界允许极限常数取附近任意有理值。实际调和数满足更强的一重分母条件与精确递推，下述变形不要求这两条。

## 具有分支割线的正交函数

取首一多项式 \(P_n\)，对 \([0,1]\) 上的权
\[
 w_n(x)=\frac{\sqrt x}{(1+\sqrt x)^{2n+4}}
\]
正交于所有次数小于 \(n\) 的多项式。用主支定义 \(F_n(z)=P_n(z)w_n(z)\)。它在负实轴以外全纯，零点附近为 \(O_n(|z|^{1/2})\)，无穷远为 \(O_n(|z|^{-3/2})\)。因 \(P_n\) 所有根在 \((0,1)\)，有
\[
 |F_n(-t+i0)|\le\frac{\sqrt t(1+t)^n}{(1+t)^{n+2}}
 =\frac{\sqrt t}{(1+t)^2}.
\]
由割线积分
\[
 F_n(x)=\int_0^\infty\frac{\rho_n(t)}{x+t}\,dt,\qquad
 \rho_n(t)=-\pi^{-1}\operatorname{Im}F_n(-t+i0),\quad
 |\rho_n(t)|\le C/(\log^2t+\pi^2).
\]
常数与 \(n\) 无关。

## 对角矩的下界

前 \(n\) 个矩为零，下一项为
\[
 d_n=\int_0^1 x^n F_n(x)dx=\int_0^1 P_n(x)^2 w_n(x)dx>0 .
\]
对反正弦测度 \(d\mu=dx/(\pi\sqrt{x(1-x)})\) 施 Jensen 不等式。每个根 \(a\in[0,1]\) 有 \(\int\log|x-a|\,d\mu=-\log4\)，由 \(x=(1+\cos\theta)/2\) 及对数正弦积分得到。又
\(\int\log(1+\sqrt x)d\mu\le\log(1+2/\pi)\)。故
\[
 d_n\gg e^{-\alpha n},\quad \alpha=\log16+2\log(1+2/\pi)<4 .
\]

## 逐个矩的有理化

写 \(F=\sum a_n F_n\)。目标为 \(H'_j=H_j+s-\int_0^1 x^jF(x)dx\)。先取足够大的 \(M\) 覆盖给定初段。用三角方程使 \(0\le j\le M\) 的修正全部为零。所需系数绝对值之和为 \(O_M(|s|)\)。以后第 \(j\) 步选取最近的 \(L_j^{-4}\) 的整数倍作 \(H'_j\)，于是
\[
 |a_j|\le 1/(2L_j^4d_j)\ll \exp((\alpha-4+o(1))j).
\]
后续步骤保持已经确定的矩。由素数定理，先取大 \(M\) 再取小 \(|s|\)，可使 \(C\sum |a_j|<\epsilon\)。故原 Stieltjes 密度加上 \(\sum a_j\rho_j\) 后仍在原来的 \(1\pm\epsilon\) 之间。绝对控制允许所有积分交换。平移 Jacobi 积分对该密度有固定符号，所以结论成立。也有 \(H'_j-\log(j+1)\to\gamma+s\)。

若需所有固定素数处 \(H'_j-H_j\to0\)，只需将步长乘
\(\prod_{p\le j^{1/3}}p^{4v_p(L_j)+\lfloor j^{1/3}\rfloor}\)，其对数为 \(o(j)\)，估计保持成立。

