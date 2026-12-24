# 四个整数矩的二次精度判据

在[四列矩阵](gamma_bessel_adjacent_zh.md)中，把列向量记为 \(B_n,A_n,A'_n,C_n\)，对应 \(B,A_1,A_z,C\)（本节下标指四个矩，区别于早先的二阶子式）。写 \(C_n^*=C_n+4H_nB_n\)。定义
\[
 X_n=\left(2K_0(2)/I-4H_n\right)B_n-A_n/I,\qquad I=I_0(2).
\]
对 \(v\in\mathbb R^4\) 写 \(\|v\|_{\mathbb Z}=\min_{k\in\mathbb Z^4}\|v-k\|_\infty\)。则对固定正整数 \(b\)，
\[
 \begin{aligned}
 2b\gamma\in\mathbb Z&\ \Longrightarrow\
 \|bX_n\|_{\mathbb Z}\ll_b n\log(2n)/P_n,\\
 2b\gamma\notin\mathbb Z&\ \Longrightarrow\
 \limsup n^2\|bX_n\|_{\mathbb Z}\ge 1/4,
 \qquad P_n=((2n)!/n!)^2.
 \end{aligned}
\]

## 四个误差同时衰减

前两项的误差由[正极点公式](gamma_bessel_basis_zh.md)给出。对 \(F=z^i\Phi_n,\ 0\le i\le3\)，延长留数和后须减掉无穷远 \(z^{-1}\) 系数的贡献。它恰与高次矩修正抵消，因为
\[
 \mathcal D^{-1}F(z)=\sum_{l\ge1}
 \frac{F(z+l-1)}{\prod_{j=1}^l(z+j-2)^2}.
\]
取 \([z^{-1}]\) 时平移不变，故右边贡献就是各 \(F(z)\prod_{j=1}^l(z-j)^{-2}\) 的无穷远系数之和。于是同一正极点估计给出
\[
 A_n=IC_n+2HB_n+O(n\log(2n)/P_n),\qquad
 X_n=-2\gamma B_n-C_n^*+O(n\log(2n)/P_n).
\]
注意 \(C_n^*\) 整，且 \(B_n\) 是本原整数向量，因为四列整矩阵行列式为 \(-1\)。

## 三个下标上的八个关系

记 \(T(x)\) 为从 \(n\) 到 \(n+1\) 的四矩转移，\(x=n+1\)。[有理函数证书](verify_gamma_bessel_moment.py)给出八行十二列的整系数多项式矩阵 \(L(x)\)，满足
\[
 L(x)(1,T(x)^{\mathsf T},(T(x+1)T(x))^{\mathsf T})^{\mathsf T}=0 .
\]
这里 1 表示四阶单位矩阵。各元素次数至多二，每行二次项系数绝对值之和至多 4，在 \(x=2\) 秩为八，故充分大时核恰由四矩转移给出。

若 \(\limsup n^2\|yB_n\|_{\mathbb Z}<1/4\)，将 \(yB_n\) 逐坐标舍入为 \(k_n\)。三组相邻整数向量代入八行关系，误差最终小于 1，故 \(k_{n+1}=T(n+1)k_n\)。于是
\[
 k_n=aB_n+d A_n+e A'_n+f C_n
\]
的系数为固定有理数。在前两个矩上取与 \(B_n\) 的行列式，再除以 \([B,C]\asymp P_n^2\)。左侧由 \(k_n-yB_n\) 有界而趋零，故 \(dI-eJ+f=0\)。由[三个数的线性无关](gamma_bessel_basis_zh.md)，只有 \(a\) 可非零。首矩趋于无穷迫使 \(a=y\)，由本原性 \(y\in\mathbb Z\)。取 \(y=2b\gamma\) 即得判据。
## 固定下标的整数检验

令 \(k_n\) 是 \(bX_n\) 的逐分量最近整数。检验
\[
 B_n\wedge k_n=-b B_n\wedge C_n^*.
\]
这里可以用 \(C_n\) 替换右侧的 \(C_n^*\)，平移项被外积消掉。由于 \(B_n\) 本原，等式等价于 \(k_n+bC_n^*=mB_n\)，其中 \(m\in\mathbb Z\)。记
\(\eta_n=b\|A_n-IC_n-2HB_n\|_\infty/I\)，则
\[
 \|2b\gamma\|\|B_n\|_\infty<1/2-\eta_n
 \ \Longrightarrow\ \text{等式成立}
 \ \Longrightarrow\
 \|2b\gamma\|\|B_n\|_\infty\le1/2+\eta_n.
\]
而 \(\|B_n\|_\infty\sim I_0(1)n^3P_n\)，由最高矩以及 \(k=n-i\) 的阶乘估计得到。因此对固定 \(b\)，只要等式在无穷多个下标成立就有 \(2b\gamma\in\mathbb Z\)，反向则最终处处成立。单个有限下标可以给出逼近区间。若 \(\gamma=u/v\) 且 \(v\nmid 2b\)，等式成立还要求
\(v\ge\|B_n\|_\infty/(1/2+\eta_n)\)。

