# 稀疏值域的最小放大率

固定 \(h\)，在[分段加权](gamma_jacobi_bandangle_zh.md)中记 \(H=G/G_{22}\)，取输出映射 \(F=(S,A)\)，原像空间 \(V\) 及其分段加权欧氏范数。记 \(T_N\) 为所有满足以下条件的线性映射 \(D:V\to V\) 的算子范数下确界：

* \(FD=JF\)，其中 \(J\in\mathrm{SL}_2(\mathbb Z)\)；
* 输出单项式支撑在 \(h+1,\ldots,8h+2\) 之内。

将上界截断处换成 \(8h+2\) 是因为[两坐标构造](gamma_jacobi_bandindex_zh.md)保证这样的原像存在。则
\[
 N^{-O_h(1)}\,\frac{R_N}{\rho}\ \le T_N/2^{\lfloor cN\rfloor}\le\
 N^{O_h(1)}\,\frac{R_N}{\rho},\qquad
 R_N=\lambda_2(G)/\sqrt{G_{22}} .
\]
注意这里分段加权会放大高阶坐标，故下文需单独处理固定支撑的高阶尾项。

## 对偶基

记输出向量 \(y\) 的长度为 \(\|y\|_H\)。行 \(u=(u_1,u_2)\) 在对偶度量中的长度为
\[
 \|u\|_{H^{-1}}=\|(-u_2,u_1)\|_H/\rho .
\]
因此任意行列式一的两行，较长一行的对偶长度至少为 \(R_N/\rho\)，且由二维约化基可以达到。在 \(V\) 上，\(uF\) 的范数恰为此对偶长度除以 \(\sqrt{G_{22}}\)。由[支撑下界](gamma_jacobi_sparsenorm_zh.md)，固定支撑输出的两个坐标均受范数乘 \(N^{O_h(1)}\) 控制。结合 \(\sqrt{G_{22}}\asymp_h N\) 即得下界。

## 固定支撑的高阶部分

固定支撑的两个坐标原像由[面积证明](gamma_jacobi_bandarea_zh.md)中的逆变换有 \(N^{O_h(1)}\) 的原始范数。用它们定义固定的右逆 \(U\)，取 \(D=UJF\)，分段范数下增加至多 \(2^{\lfloor cN\rfloor}\)。

下界也能获得同一个因子。写 \(P(x)=\sum_{n=h}^{8h+1}c_n x^n\)，由逆变换和二项式卷积，
\[
 (-1)^k\frac{w_k}{\binom Nk}=\sum_n c_n
 \frac{\binom{N+1}{n+k+1}}{\binom Nn\binom Nk}.
\]
在 \(\eta<t<1\) 取 \(k=\lfloor tN\rfloor\)。第 \(n\) 个系数乘 \(N^n\) 趋向 \(n!(1-t)^n/t^{n+1}\)。选 \(7h+2\) 个不同的固定 \(t\)，极限矩阵为可逆 Vandermonde 矩阵乘可逆对角矩阵。故 \(\max|c_n|\) 至多为输出分段范数乘 \(N^{O_h(1)}2^{-\lfloor cN\rfloor}\)。这同时约束两个输出坐标，代回对偶基下界即得。若改用原始范数，各处的 \(2^{\lfloor cN\rfloor}\) 同时去掉。
