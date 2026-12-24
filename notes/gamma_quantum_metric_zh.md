# 与实数误差等价的有理二次型

沿用[归一化基](gamma_quantum_balancedbasis_zh.md)的记号。记 \(D=J+h,\ c=1+(h/D)^2,\ s=J^2/D\)。对于三个实系数 \(a_i\)，一致有
\[
 \left\|\sum_{i=0}^2 a_i r_i\right\|_\infty
 \asymp\max\left\{J^{-1/4}|a_0+s a_2|,
 J^{1/4}|a_1+c a_2|,|a_2|\right\}.
\]
因此在[三维同余检验](gamma_quantum_shear_zh.md)中，用右边的范数取代最大范数，归一化损失仅为绝对常数。若要求纯有理二次型，可把最大值换为平方和的平方根，并在平方后的系数中用 \(\lfloor\sqrt J\rfloor\) 代替 \(\sqrt J\)。

## 两列的共同微分关系

定义
\[
 y_m(x)=L_m(-x)\quad\text{或}\quad
 y_m(x)=-\int_1^\infty e^{-xt}(1-1/t)^m\frac{dt}t .
\]
两种取法在 \(m\ge1\) 时都有
\[
 \theta^2 y_m=x(m-\theta)y_m,\qquad
 \theta y_m=m(y_m-y_{m-1}).
\]
第一种由系数直接验证，第二种对积分分部积分。特别地 \(\theta y_m=x\int_1^\infty e^{-xt}(1-1/t)^m dt\)，分部积分时对 \((1-1/t)^m\) 求导即得第二式。令
\[
 b_m=\binom Jm\binom h{J-m},\qquad
 y=\sum_{m=J-h}^J b_m y_m,\qquad R=\sum_{m=J-h}^J b_m(m-s)y_m .
\]
这样 \(y=q\) 或 \(y=e^{-x}(p-Fq)/x\)，其中 \(F=xe^x E_1(x)\)。由
\(m(h-J+m)-(J-m)^2=D(m-s)\)
和相邻权重之比，
\[
 DR=\sum_m b_m m(h-J+m)(y_m-y_{m-1})
    =(h-J+s)\theta y+\theta R .
\]
故
\[
 R=(h/D)^2\theta y+\theta R/D,\qquad
 R=x^{-1}\theta^2 y+\theta y-sy .
\]

## 余项大小

记两种情形的尺度为 \(P_\pm=B e^{\pm2\sqrt s}J^{-1/4}\)。在 \(x=1\) 有 \(|\theta^i y|\ll J^{i/2}P_\pm\) 对 \(0\le i\le4\) 成立。负号由[前文积分界](gamma_quantum_balancedbasis_zh.md)直接延至四次，正号把系数估计乘 \(j^4\)，由 \(j^4\le4(j(j-1))^2\) 对 \(j\ge2\) 成立即得。上面第二式先给出 \(\theta^2 R=O(J^2 P_\pm)\)，再对第一式求一次导数得 \(\theta R=O(J P_\pm)\)。代回并在 1 处取值得
\[
 (\theta+1)^2 y-sy-c(\theta+1)y=O(P_\pm).
\]
这正是前两列相应的组合，因为 \((\theta-x)^i(xe^x y)=xe^x(\theta+1)^i y\)。

所以 \(r_2-sr_0-cr_1\) 的前两项为 \(O(J^{-1/4})\)，第三项为 \(O(1)\)。将基改为
\[
 J^{1/4}r_0,\quad J^{-1/4}r_1,\quad r_2-sr_0-cr_1
\]
得到元素一致有界且行列式绝对值为 1 的矩阵，其逆也一致有界。这证明开头的范数比较。
