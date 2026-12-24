# 整函数的增长与欧拉常数项同时消除

[整数点公式](gamma_charlier_entire_zh.md)已用[独立数值计算](verify_gamma_charlier_entire.py)核对 \(0\le n\le20\)。直接令
\[
 W(z)=V(z)/\Gamma(1+z)=\frac{\sin\pi z}{\pi z}F_0(z).
\]
则 \(W\) 为指数型整函数，且
\[
 W(n)=n^n/n!,\qquad W'(n)/W(n)=1+A_n-H_n \quad(n\ge1).
\]
在离非负整数至少 \(1/4\) 的圆周上，由单和式、\(|\binom z\ell|\le 2^{\lceil|z|\rceil+\ell}\) 得指数界，再用最大模原理延至内部。此处一阶导数的 \(\gamma\) 系数已消失。

更一般地，在有限乘积
\[
 G(z)=\prod_i V(a_i z+b_i)^{e_i}
       \prod_j\Gamma(c_j z+d_j)^{f_j}
\]
中取整数参数，且 \(a_i,c_j>0\)。允许负整数幂。对充分大整数 \(n\)，令 \(L=\sum a_i e_i+\sum c_j f_j\)。则
\[
 \log |G(n)|=Ln\log n+O(n),\qquad
 G'(n)/G(n)=r_n-L\gamma,\quad r_n\in\mathbb Q.
\]
第一式由 Stirling 公式得到，第二式用对数导数。因此要求整数点数值及其倒数都至多以指数速度增长时，自然出现 \(L=0\)。此限制适用于上面的乘积类，尚未涉及加法抵消。
