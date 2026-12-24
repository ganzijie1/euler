# 两尺度直接截断的分母下界

取 \(x=2^k\)，令
\[
 f_N(y)=\sum_{j=0}^N y^{2j}/(j!)^2,\quad
 g_N(y)=\sum_{j=0}^N H_j y^{2j}/(j!)^2,\quad r_N=g_N/f_N.
\]
设 \(a/q=(k+1)r_N(x)-kr_N(2x)\) 为既约分数。对任何固定 \(C\ge3\)，当 \(k\to\infty\)，在所有 \(N\ge3x\) 上一致有
\[
 \log q\ \ge\ (1/4-o(1))\min(N,Cx)\log x,
 \qquad q(a/q-\gamma)\longrightarrow+\infty .
\]

## 实误差的方向

置 \(r(y)=g(y^2)/f(y^2)\)，\(u(y)=r(y)-r_N(y)>0\)。则
\[
 u(y)=\frac1{I_0(2y)}
 \sum_{j>N}\frac{y^{2j}}{(j!)^2}(H_j-r_N(y)).
\]
由 \(r_N(2x)\le H_N\)，有
\((H_j-r_N(2x))/(H_j-r_N(x))\ge1/((N+1)H_{N+1})\)。
因此
\[
 \frac{u(2x)}{u(x)}\ge\frac{4^{N+1}e^{-4x}}{(N+1)H_{N+1}}\to\infty .
\]
故 \(a/q\) 大于[多尺度截断值](gamma_bessel_series_zh.md) \(S_k\)，即 \(a/q-\gamma\ge (1+o(1))\pi(k+1)e^{-4x}\)。并且 \(|a/q|=O(k^2)\)，因为 \(0\le r_N(y)\le r(y)\)。

## 只需八维

记 \(D=w\,d/dw\,/2\)，
\[
 U_s=(f(s^2w^2),Df(s^2w^2))^\mathsf T,\qquad
 V_s=(g(s^2w^2),Dg(s^2w^2))^\mathsf T.
\]
取八维列
\[
 Y=(U_1\otimes U_2,\ (k+1)V_1\otimes U_2-k U_1\otimes V_2)^\mathsf T
\]
表示上下两个四维块。因为 \(DU_s=M_s U_s,\ DV_s=M_sV_s+N U_s\)，其中 \(M_s=\left(\begin{smallmatrix}0&1\\s^2w^2&0\end{smallmatrix}\right)\)，\(N_{22}=1\) 且其余为零，故在 \(w\,d/dw\) 下系统矩阵为次数二的整系数矩阵，系数 \(O(k+1)\)，常数矩阵幂零。八个函数在 \(\mathbb C(w)\) 上线性无关。事实上由[多尺度函数独立性](gamma_bessel_multiscale_zh.md)，可把 \(f_s,Df_s,g_s\) 视为独立变量。用 Wronskian 消去 \(Dg_s\) 后，第二块的各项含 \(g_1\) 的系数就是第一块相应项乘 \((k+1)/f_1\)。故第二块的组合系数都必须为零，继而第一块同样为零。
## 两个绝对值

置 \(M=\min(N,\lfloor Cx\rfloor),\ m=\lfloor M/4\rfloor,\ L=\lfloor(8-\delta)m\rfloor\)，其中 \(0<\delta<1/20\) 固定。按[阶乘辅助行的证明](gamma_bessel_factorial_zh.md)构造
\(p=\sum_{j=0}^m b_j w^j/j!\)，其中 \(b_j\) 为高度 \(\exp(O_\delta(m))\) 的整数行，\(pY\) 在原点至少消失 \(L\) 阶。依赖 \(k\) 的系数只使抽屉原理中的初始界多一个 \(O(k+1)\) 因子，仍被该估计吸收。

对 \(\partial=w\,d/dw\) 和相应系统矩阵 \(\mathcal M\)，取 \(p_{j+1}=\partial p_j+p_j\mathcal M\)。同一消失阶证明给出 \(m!p_j(x)\) 在 \(0\le j\le\delta m+O(1)\) 时张成八维，且
\[
 |m!p_j(x)|\le e^{O_{\delta,C}(m)}x^{m+2j}(k+1)^j,\qquad
 v_2(m!p_j(x)Y(x))\ge kL-O_C(m).
\]
第一式来自每次递推至多付出 \(O_C(x^2(k+1))\)，第二式由整系数和原点消失阶得出。

取整数行 \(B\)，使
\(BY=q((k+1)g(w^2)f(4w^2)-kf(w^2)g(4w^2))-af(w^2)f(4w^2)\)。
该行含非零系数 \(q\)，在 \(w=x\) 处若换成截断级数，值为零。每个尾项在 2 进端的赋值至少为 \((2k-2)j-\log_2 j,\ j>N\)，因此 \(v_2(BY(x))\ge kL-O_C(m)\)。选七个辅助行与 \(B\) 组成非零整数行列式 \(J\)。用 \(Y(x)\) 代换第一标准列，其首坐标是 2 进单位，得到
\[
 \log |J|\ge L\log x-O_C(m),\qquad
 \log |J|\le\log q+7(m+2\delta m)\log x+o_{\delta,C}(m\log x).
\]
故 \(\log q\ge (1-15\delta-o(1))m\log x\)。令 \(\delta\downarrow0\) 即可。
## 两个截断点分别选择

设 \(N/x\to c>1,\ M/x\to d>2\)，并令 \(a/q=(k+1)r_N(x)-kr_M(2x)\)。若 \(c,d\) 都是代数数，则
\[
 \frac1x\log|a/q-\gamma|\to
 -\min\{4,\ 2(c\log c-c+1),\ 2(d\log(d/2)-d+2)\}.
\]
同时 \(\log q\ge(1/4-o(1))\min(N,M)\log x\)。因而 \(q|a/q-\gamma|\to\infty\)。

分母证明只需取两尾中较短者，\(m\asymp x\) 可满足原估计。实误差由完整级数的误差及两个截断尾组成。对尾和取首项下界，括号至少为 \(1/(N+1)\)。上界用阶乘平方的相邻权重比最终小于固定的 \(r<1\)，括号至多为 \(H_j\)。用 Stirling 公式和 \(I_0(2x)=\exp(2x+o(x))\) 即得上述两个尾部指数。

三者不会出现并列。由[Baker 的线性形式定理](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-iii/C3A7D8C6F454E237D6A3FBAD8DBD006D)，非零的代数系数代数数对数线性形式超越，所以任何尾部指数都不等于 4。若两尾部指数相同，则
\(c\log c-d\log(d/2)=c-d+1\)，故两边只能为零。代入 \(d=c+1\)，左边作为 \(c\) 的函数在 1 为零，导数为 \(\log(2c/(c+1))>0\)，矛盾。
