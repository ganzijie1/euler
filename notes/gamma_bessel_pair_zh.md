# 用两个方向消去未知的三项修正

记 \(I=I_0(2), J=I_1(2), E=K_0(2)/I,\ N=n+\tfrac12\)。定义
\[
 X_n=D_n(2E-4H_n),\qquad
 Y_n=U_n(2E-1/(IJ)-4H_n).
\]
这里 \(D_n,U_n\) 为[同余整数列](gamma_bessel_basis_zh.md)。对正整数 \(b\)，下列条件等价。

1. \(2b\gamma\) 是整数。
2. 存在两组三个实系数，分别组成
\(P(N)=p_1/N+p_3/N^3+p_5/N^5\) 和 \(Q(N)=q_1/N+q_3/N^3+q_5/N^5\)，使
\[
 \limsup n^6\max\big(\|b X_n-P(N)\|,\|b Y_n-Q(N)\|\big)<1/69120 .
\]

## 剥离主项

置 \(R=H/I,\ t=J/I,\ z=1/I\)。由五阶基的定义，\(W_n-4H_nD_n\) 与 \(Z_n-4H_nU_n\) 均为整数。故模整数有
\[
 X_n\equiv-2\gamma D_n+e_n,\qquad
 Y_n\equiv-2\gamma U_n+e'_n,
\quad
 e'_n=(2R-1/(IJ))U_n-Z_n .
\]
由[快速直线](gamma_bessel_line_zh.md)，设 \(S_n\) 为快速解按末项系数归一的值，则
\[
 e'_n=-u_n/(IJ)+2v_n/I-t e_n-S_n .
\]
直接代入 \(W=2RD-e,\ U=u-tD,\ V=v-zD\) 即可核对。因此 \(e,e'\) 都有要求的三项展开，余项 \(O(n^{-7})\)。第一条推出第二条。

## 两个方向的共同限制

[三系数分离](gamma_bessel_separate_zh.md)给出 \(u,v,e\) 的前三个系数矩阵可逆。故可以把任意 \(P,Q\) 分别替换为这三个齐次解的实线性组合，只改变 \(O(n^{-7})\)。这三个解均趋零。若第二条成立，使用[齐次解的舍入限制](gamma_bessel_separate_zh.md)，然后除以 \(D_n\) 取极限，得到
\[
 2b\gamma,\quad 2b\gamma\,t\quad \in\quad
 L=\mathbb Q+\mathbb Q t+\mathbb Q z .
\]
由[代数独立性](gamma_bessel_algebraic_zh.md)，\(t,z\) 代数独立。因此 \(y,yt\in L\) 蕴含 \(y\in\mathbb Q\)，只需将 \(y\) 在 \(1,t,z\) 上展开，比对 \(t^2,tz\) 的系数即可。

在第一个方向上，最近整数对应的齐次有理解为 \(\alpha D+\beta U+\delta V\)。其主系数是有理数 \(-2b\gamma\)，故 \(\beta=\delta=0\)。因为 \(D_n\equiv1\bmod m\) 对 \(m\mid n\) 成立，\(\alpha D_n\) 最终总为整数迫使 \(\alpha\) 为整数。故 \(2b\gamma\in\mathbb Z\)。

判据允许完全未知的修正系数。它还未说明对每个 \(b\) 至少有一个方向必然违反第二条。
