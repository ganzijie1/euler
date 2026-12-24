# 相容整数矩的临界速度

取[固定矩](gamma_ein_fixed_hardy_zh.md)中的 \(F(z)=\sum f_kz^k,\ f_k=M_k/k!\)。若
\[
 \limsup_{k\to\infty}\sqrt k |f_k|<\frac1{\sqrt{2\log 2}},
\]
则 \(A\) 是有理函数，且 \(F\) 的收敛半径大于 1。特别地，若
\[
 \limsup_{k\to\infty} k^{3/2}|x_k-x|<\frac1{\sqrt{8\log 2}},
\]
则具有相同结论。第二式由相邻差推出第一式。

## 消掉积分的导数权

设 \(u(z)=1/(e^z-1)\)，\(D(z)=2\sinh(z/2)/z\)，后者在零点取 1。令 \(Q_i(x)\) 为 \(D(z)z^{-i}\) 在无穷远关于 \(x=u(z)\) 的多项式部分，仍是 \(i\) 次首一。由[外圆积分](gamma_ein_fixed_radius_zh.md)，固定 \(1<R_0<R<\pi\)，有
\[
 Q_i(u(z))=D(z)z^{-i}+e_i(z),
 \qquad e_i(0)=0,\quad
 |[z^k] e_i(z)|\le C R^{-i} R_0^{-k}.
\]
事实上误差在 \(|z|\le R_0\) 解析，用对应于 \(R\) 的曲线表示误差，估计外圆后取 Taylor 系数。

记 \(B_{ij}=\mathcal L(Q_iQ_j)\)，其中 \(\mathcal L(X^m)=[T^{m+1}]A\)。在原点取留数得
\[
 B_{ij}=-\operatorname{Res}_{z=0} F(z) u'(z) Q_i(u(z))Q_j(u(z)).
\]
因 \(-u'D^2=z^{-2}\)，主项为 \(f_{i+j+1}\)。两项误差相乘后无留数，单误差项给出
\[
 B_{ij}= f_{i+j+1}
 +O\left(\frac{R^{-i}}{\sqrt{1+j}}+
         \frac{R^{-j}}{\sqrt{1+i}}\right).
\]
这是因为 \(1/D\) 在 \(|z|<2\pi\) 解析，几何衰减系数与 \(O(1/\sqrt{1+k})\) 卷积后仍保持这一阶。
## 平均平方与整数行列式

在 \(0\le i,j<n\) 上，误差矩阵的 Frobenius 范数平方为 \(O(\log(n+1))\)。若 \(\limsup\sqrt k|f_k|<c<1/\sqrt{2\log 2}\)，则主项矩阵的平方范数至多
\[
 O(1)+c^2\sum_{0\le i,j<n}\frac1{i+j+1}
 =(2c^2\log 2+o(1))n .
\]
故整个矩阵的奇异值平方的均值最终小于某个固定的 \(\delta<1\)。取几何平均，行列式绝对值至多 \(\delta^{n/2}\)。因首一换基不改整数行列式，最终行列式全零。再用[前文的递推论证](gamma_ein_fixed_radius_zh.md)，\(A\) 为有理函数。\(F\) 在单位圆不可能有极点，因为径向增长至多 \(O((1-r)^{-1/2})\)，其中 \(r\) 是离零点的距离。故收敛半径大于 1。
## 对截断误差直接换基

实际上若 \(\limsup k^{3/2}|x_k-x|<1/\sqrt{2\log 2}\)，仍有相同结论。取 \(0<\rho<1\)，以上证明中只改动第一组基。把其 \(D(z)\) 换为 \(D(z)/(1+\rho z)\)，用 \(1<R_0<R<1/\rho\) 且 \(R<\pi\) 的圆。由于首项仍为 1，行列式仍为同一整数。主项 \(f_n\) 变为
\[
 h_n=[z^n]F(z)/(1+\rho z).
\]
给 \(a_n=x_n-x\) 定义 \(x_0=0\)。有
\[
 (-1)^{n-1}h_n=
 n a_n-(1-\rho)\sum_{k=1}^{n-1}\rho^{k-1}(n-k)a_{n-k}
 -\sum_{k=1}^n \rho^{k-1}a_{n-k}.
\]
最后一项为 \(O_\rho(n^{-3/2})\)。直接三角不等式会损失因子 2。改为对整块平方和估计。

对 \(b_n=n a_n,\ n\ge1\)，其余下标补零。卷积算子
\[
 (Tb)_n=b_n-(1-\rho)\sum_{k\ge1}\rho^{k-1}b_{n-k}
\]
在二范数上的范数为 \(2/(1+\rho)\)，因为单位圆上乘子为 \((1-z)/(1-\rho z)\)。令 \(\omega_n=\max(0,N-|n-N|)\)，即第 \(n=i+j+1\) 条反对角线长度。则
\[
 \|\sqrt\omega\,Tb-T(\sqrt\omega b)\|_2=O_\rho(\sqrt{\log N}).
\]
事实上先将 \(b\) 截到 \(1,\ldots,2N\)，不改变左侧。各平移的权重差 \(|\sqrt{\omega_n}-\sqrt{\omega_{n-k}}|\le\sqrt k\)，且 \(\|b\|_2=O(\sqrt{\log N})\)，对 \(k\) 以几何权求和即可。
于是对 \(c>\limsup n^{3/2}|a_n|\)，主项矩阵平方范数至多
\((8c^2\log2/(1+\rho)^2+o(1))N\)。取 \(c<1/\sqrt{2\log2}\)，再取 \(\rho\) 足够接近 1。由上一节的误差估计和整数行列式论证即得结论。


