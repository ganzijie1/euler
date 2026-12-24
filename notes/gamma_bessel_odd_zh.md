# 只含贝塞尔值的三项修正

采用[三次衰减](gamma_bessel_cubic_zh.md)的记号，置
\[
 E=\frac{K_0(2)}{I_0(2)},\quad
 d=\frac{K_0(1)}{I_0(1)}-E,\quad
 I=I_0(2),\quad a=I_0(1),\quad u=\frac{I_1(1)}{2a},
 \quad N=n+\tfrac12 .
\]
由贝塞尔恒等式 \(d=\log 2+h-H/I\)。令
\[
 c_1=2a^2d^2,\quad
 c_3=\frac{(4u^2+4u-1)a^4d^2-(4u+2)a^2d+1}{8a^2},
\]
\[
 c_5=\frac{-(8u^2+14u-5)a^4d^2+(8u+7)a^2d-2}{128a^2}.
\]
定义
\[
 T_n=2D_n(E-2H_n)-I(c_1/N+c_3/N^3+c_5/N^5).
\]
则对任意固定正整数 \(b\)，若 \(2b\gamma\in\mathbb Z\)，则 \(\|bT_n\|=O_b(n^{-7})\)。若 \(2b\gamma\notin\mathbb Z\)，则
\[
 \limsup n^6\|bT_n\|\ge1/69120 .
\]
这是由[素数 41 分块](gamma_bessel_41_zh.md)及以下展开得到的严格区分。仍需证明每个 \(b\) 都落入第二种情形。

## 展开公式

用[贝塞尔基](gamma_bessel_basis_zh.md)的记号，令 \(R=H/I\)。因 \([A_1,C]=B_n+4H_nD_n\)，有
\[
 e_n=2RD_n-[A_1,C]=[C+2RB,E_1].
\]
设 \(k=n-i,\ r=n+1+j\)，并置
\[
 L_i=2(H_k-H_{n+k}-H_i+R),\qquad
 M_j=2(H_{r-1}-H_{r+n}-H_j+R).
\]
把正极点处的留数先对 \(l-r\) 求和，得到
\[
 e_n=I\sum_{i=0}^n\sum_{j\ge0}p_k q_r
 \big((r+k)L_iM_j+L_i-M_j\big).
\]
这是因为两行的对应项为 \(p_k(L_i,1-kL_i)\) 和 \(Iq_r(M_j,1+rM_j)\)。

## 形式展开及误差

令 \(t=1/N,\ w_i=4^{-i}/(i!)^2\)，记
\[
 P_i(t)=\prod_{l=0}^{i-1}
 \left(\frac{1-(l+1/2)t}{1-(l+1)t/2}\right)^2 .
\]
由阶乘比 \(p_kq_r=t^2w_i w_jP_i(t)P_j(-t)/4\)。定义至五次的形式展开
\[
 F_i(t)=-2(d+H_i-h)
 +2\log\frac{1-it}{1-(i+1/2)t/2}
 +2\sum_{\ell=2,4} b_\ell
 \left[\left(\frac t{1-it}\right)^\ell-
       \left(\frac t{2-(i+1/2)t}\right)^\ell\right],
\]
其中 \(b_2=1/24,\ b_4=-7/960\)。由调和数的中心 Euler–Maclaurin 展开
\(H_m=\log(m+1/2)+\gamma+\sum_{\ell=2,4}b_\ell(m+1/2)^{-\ell}+O(m^{-6})\)，得 \(L_i,M_j\) 分别由 \(F_i(t),F_j(-t)\) 逼近。

取 \(i,j\le\log N\)。每个 \(P_i\) 在 \(|t|\le 1/(8(i+1)^2)\) 上有绝对常数上界，因为取对数后绝对值有界。\(F_i\) 在相同圆盘内为 \(O(1+\log(i+1))\)。故截到五次的误差由 \(t^6\) 乘以 \(i,j\) 的某个固定多项式控制。乘上 \(w_i w_j\) 可求和。其余下标下，原式用 \(p_kq_r\le 1/(4N^2(i!j!)^2)\) 及调和数的对数界，展开项用固定多项式乘阶乘倒数，尾和均小于任意固定负幂。这证明了下面外乘 \(t\) 后的 \(O(t^7)\) 误差。

定义系数逐项求和的多项式
\[
 A(t)=\sum_i w_iP_i(t)F_i(t),\qquad
 B(t)=\sum_i w_iP_i(t)(iF_i(t)+1)
 \pmod {t^6}.
\]
代入双重和得到
\[
 e_n=\frac{It}2\left[A(t)A(-t)
 +\frac t2\{A(t)B(-t)-B(t)A(-t)\}\right]+O(t^7).
\]
括号是偶函数。用[三次衰减](gamma_bessel_cubic_zh.md)中的矩递推以及
\(\sum i^2w_iP(i)=\sum w_iP(i+1)/4\)，由[符号展开](verify_gamma_bessel_odd.py)得到 \(e_n=I(c_1t+c_3t^3+c_5t^5)+O(t^7)\)。所以
\[
 T_n=B_n-2\gamma D_n+O(n^{-7}),
\]
其中 \(B_n\) 为原始整数分子。由到整数距离的 Lipschitz 性即得结论。
