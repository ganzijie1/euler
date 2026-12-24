# 改变 Frobenius 斜率后的典型赋值与正态极限

设 \(p\ge5\)，从 \(0\le n<p^{k+1}\) 中等概率取一个整数。记
\[
 c_n=[t^{2n}]I(\pi_p t)I(\pi_pt^p),\qquad
 \sigma_p^2=\frac{13(p+1)}{12(p-1)}.
\]
则
\[
 \frac{v_p(c_n)-3k/2}{\sigma_p\sqrt{k}}\Longrightarrow\mathcal N(0,1).
\]

## 进位的影响

写 \(n=pm+r\)。由[卷积恒等式](gamma_quantum_convcarry_zh.md)和[赋值紧性](gamma_quantum_convlevel_zh.md)，
\[
 v_p(c_n)=\frac{2s_p(m)}{p-1}+v_p\binom{2m}m+O_{\rm prob}(1).
\]
此处 \(s_p\) 为数位和，概率有界项包含 \(2r/(p-1)\) 和 \(v_p(U_m)\)。二项式系数的赋值是 \(m+m\) 在 \(p\) 进加法中的进位次数，可直接由阶乘赋值公式验证。

设 \(D_i\) 为 \(m\) 从低到高的 \(k\) 个独立均匀数位，\(C_i\) 为处理第 \(i\) 位之后的进位，\(C_0=0\)。置
\[
 Z_i=2D_i/(p-1)-1,\quad B_i=2C_i-1.
\]
则 \(Z_i\ne0\) 时 \(B_i=\operatorname{sgn}Z_i\)，零时 \(B_i=B_{i-1}\)。在已知先前数位的条件下，
\[
 \mathbb E B_i=B_{i-1}/p,\quad
 \mathbb E Z_i^2=\frac{p+1}{3(p-1)},\quad
 \mathbb E Z_iB_i=\mathbb E|Z_i|=\frac{p+1}{2p}.
\]
记 \(Y_i=Z_i+\frac{p}{2(p-1)}(B_i-B_{i-1}/p)\)。条件均值为零，条件二阶矩为
\[
 \frac{p+1}{3(p-1)}
 +\frac{p^2(1-p^{-2})}{4(p-1)^2}
 +\frac{p+1}{2(p-1)}
 =\sigma_p^2.
\]
而 \(\sum_i Y_i-\sum_i(Z_i+B_i/2)=(B_k-B_0)/(2(p-1))\) 一致有界。因 \(Y_i\) 一致有界，对每个固定 \(u\)，条件特征函数
\[
 \mathbb E(e^{iuY_i/(\sigma_p\sqrt k)}\mid D_1,\ldots,D_{i-1})
 =1-u^2/(2k)+O_{p,u}(k^{-3/2}).
\]
逐项迭代总误差 \(O_{p,u}(k^{-1/2})\)，极限为 \(e^{-u^2/2}\)，得证。

## 对欧拉常数比较条件的影响

沿用[量子联络](gamma_quantum_line_zh.md)，真正的过收敛项系数赋值至少为 \(\alpha n-O(1)\)，其中 \(\alpha>0\)。当 \(a\ne a_p\) 时，改变斜率所得的 \((2,1)\) 项系数是该项加上 \((1-1/p)(a-a_p)c_n\)。因此仍有相同正态极限。特别地，对任意非零固定有理斜率，几乎所有素数都满足这个正态极限。

这说明即使斜率选错，在密度一意义下系数仍趋于零。若实端斜率有理即可在无穷多个素数处保证某个固定 \(\epsilon>0\) 下，赋值超过 \((3/2+\epsilon)\log_p n\) 的下标有正上密度，则推出 \(\gamma\) 无理。这里 \(\epsilon\) 允许随素数变化。因为错误斜率下该比例沿整段 \(0\le n<p^{k+1}\) 趋零，由相邻端点比有界，在任意初段上同样趋零。尚缺上述从实端有理性推到较快衰减的比较。

[独立数值检查](check_gamma_quantum_convnormal.py)逐项比较了 \(p=5,7,11,13\) 各剩余类 \(1\le m\le18\) 的 Newton 恒等式及差分整除性。另用精确整数递推计算 1000 位时主项的每位方差，分别为 \(1.624640625,1.444229\ldots,1.2998825,1.263793\ldots\)，与相应极限之差均小于 0.002。
