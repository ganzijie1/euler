# 对角线 m=n−1 上的二阶递推与共同零点

令 \(r_j(x)=[z^j]((1+z)/(1-z))^x\)，取 \(a_j=r_j(2j-2)\)。当 \(m=n-1,\ n=kp+j,\ 0\le j<p\) 时，[大素数首项](gamma_pollaczek_prime_zh.md)中的 \(r_j(2m)\equiv a_j\pmod p\)，因为 \(j!\) 可逆。

## 二维留数

置 \(K=(1+z)^2/(z(1-z)^2), W=1/(z+1),V=1/(z-1)\)。用 \(\mathcal R_j(g)=[z^{-1}]K^j g\)，令 \(v_j=(\mathcal R_j(W),\mathcal R_j(V))^t\)。有 \(v_1=(1,-1)^t\)，且
\[
 a_j=\mathcal R_j(1/(Kz^2))=\frac{2}{2j-1}L_j v_j,\quad L_j=(2j-1,1).
\]
对 \(j\ge2\)，令 \(d_j=(j-1)(2j-1)\)，则
\[
 d_j v_{j-1}=M_jv_j,\quad
 M_j=\begin{pmatrix}
 -(8j-5)(2j-1)&-j(10j-7)\\
 -(5j-3)(2j-1)&-2j(3j-2)
 \end{pmatrix}.
\]
证明用 \(\nabla f=f'+j(K'/K)f\)，因全导数的留数为零，\(\mathcal R_j(\nabla f)=0\)。直接通分可得
\[
 \binom{W/K}{V/K}-\frac{M_j}{d_j}\binom WV
 =\nabla\binom{
 -z/(j-1)-2(4j-3)/d_j+4(3j-2)W/d_j-2W^2/(j-1)}
 {-z/(j-1)-2/(2j-1)+2W/(2j-1)},
\]
\[
 \frac1{Kz^2}-2W-\frac{2V}{2j-1}
 =\nabla\left(\frac{2j+1}{j(2j-1)}-\frac{4W}{2j-1}\right).
\]
由于 \(\det M_j=-j(j-1)(2j-1)^2\)，对于 \(1\le j\le(p-1)/2\)，向量 \(v_j\bmod p\) 始终非零。

## 两个截断阶共同损失的素数

记
\[
 D_h(x)=\det\binom{L_x M_{x+1}\cdots M_{x+h}}{L_{x+h}}.
\]
若 \(1\le j<j+h\le(p-1)/2\) 且 \(a_j,a_{j+h}\) 都为零模 \(p\)，两行同时消去 \(v_{j+h}\)，故 \(p\mid D_h(n)\)。

对每个整数 \(n\ge2,h\ge1\)，均有 \(D_h(n)\ne0\)。事实上，正行向量乘 \(-M_t\) 后第二分量与第一分量之比介于两个行比值之间。对 \(t\ge3\)，两行比值均大于 \(1/2\)，而 \(L_{n+h}\) 的比值小于 \(1/2\)。逐项估计可得
\[
 \log |D_h(n)|\ll(h+1)\log(n+h).
\]
故在 \(p>P\) 中，两阶共同损失的素数总权重 \(\sum(\log p)/p\ll (h+1)\log(n+h)/P\)。此处只计两阶余数同时落在上述区间的素数。

[核验脚本](verify_gamma_pollaczek_diagonal.py)逐式检查有理函数恒等式，并将递推与原始生成函数的系数递推比较。奇素数 \(p<1000\) 的 37979 组全部吻合，除 \(j=1\) 外出现 111 个零点。
