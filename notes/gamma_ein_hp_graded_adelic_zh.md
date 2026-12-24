# 实数逼近与阶乘模同余的联合限制

设 \(F=n!\)，\(c\in[0,1]\) 为有理数，\(\log\operatorname{den}(c)=o(n\log n)\)，\(Z_c=e(\operatorname{Ein}(1)-c)\)。对既约分数 \(a/b\) 令
\[
 C_n=\gcd(F^2,a-bu_n),
\]
其中 \(u_n\) 由[嵌套格](gamma_hp_convex_zh.md)给出，等价于[素数处的同时逼近](gamma_hp_adelic_zh.md)中的截断乘积。若 \(b=F^{\beta+o(1)}\) 且 \(|Z_c-a/b|\le F^{-w+o(1)}\)，\(w>0\) 固定，则
\[
 \frac{\log C_n}{\log F}\le\min(2,\beta+1-\min(w/2,1))+o(1).
\]
特别是 \(\beta=1,w=2\) 时上界为 \(1+o(1)\)。

取子列使 \(D=bF^2/C_n=F^{d+o(1)}\)，令 \(E=aF^2/C_n\)。由上述格表示，取整数 \(x,y\) 使
\[
 (D,E)=x(q_n,s_n)+yn^2(q_{n-1},s_{n-1}).
\]
逆矩阵行列式的绝对值为 \(F^2\)，原矩阵元素为 \(F^{1+o(1)}\) 以内，且 \(E=O(D)\)，故 \(X=\max(|x|,|y|)\le F^{d-1+o(1)}\)，特别 \(d\ge1\)。取 \(z=-xU_n-yV_n\)，其分母为 \(F^{o(1)}\) 以内。由留数公式
\[
 W=z-xT_n-y(n^2T_{n-1}-1)=(E-DZ_c)/e,\qquad |W|\le F^{d-w+o(1)}.
\]

固定 \(0<\alpha,\sigma<1,\ \alpha+\sigma<1\)。采用[两个次数](gamma_ein_hp_graded_window_zh.md)与[两端约束](gamma_ein_hp_two_ends_zh.md)，分别取 \(m=\lfloor\alpha n\rfloor,M=\lfloor\sigma n\rfloor\)。当 \(M<m\) 时按无穷远消去法，当 \(M\ge m\) 时只用零点法，估计实数端时仍可将末列减去前两列与 \(A(1)\) 的乘积，因为附加量仅为 \(m!F^{o(1)}\)。行列式的目标行可取任意非零有理关系，清分母额外成本为 \(F^{o(1)}\)。令齐次次数趋于无穷，得
\[
 2\alpha+\sigma\le\max(d-1+\alpha+\sigma,d-w+2\alpha).
\]
因此 \(d\ge\min(1+\alpha,w+\sigma)\)。当 \(0<w<2\) 时令 \(\alpha\to w/2,\ \sigma\to1-w/2\)。当 \(w\ge2\) 时令 \(\alpha\to1,\ \sigma\to0\)。均从开三角形内部取极限，得到所述结论。

若假设 \(c=\gamma\) 为有理数，则 \(Z_c=eE_1(1)\)。取 \(a/b=s_n/q_n\) 并约分时，实数误差为 \(\exp(-4\sqrt n+O(\log n))\)，对应 \(w\to0\)。此处需要严格超出首阶估计的精度，本文的上界没有排除这一情形。
