# 指数积分的跳跃和固定直线

沿用[指数积分联络](gamma_affine_regular_zh.md)。在正实轴上取
\[
 E_1(x)=\int_x^\infty e^{-t}dt/t,\quad
 F_\infty=\begin{pmatrix}e^{-x}&0\\E_1(x)&1\end{pmatrix},
 \quad F_0=\begin{pmatrix}e^{-x}&0\\{\rm Ein}(x)-\log x&1\end{pmatrix}.
\]
写 \(T(c)=\left(\begin{smallmatrix}1&0\\c&1\end{smallmatrix}\right)\)。有
\(F_0=F_\infty T(\gamma)\)。这里区分扇形解之间的跳跃和选定零点解在无穷远的连接系数。关于 E 算子的术语及 Gamma 函数导数，参看 [Fischler–Rivoal](https://jep.centre-mersenne.org/item/10.5802/jep.28.pdf)。

## 跳跃

指数因子去掉后
\[
 e^x E_1(x)=\int_0^\infty \frac{e^{-xt}}{1+t}\,dt
 \sim\sum_{n\ge0}(-1)^n n! x^{-n-1}.
\]
在负实方向取从原点向左的两条路径，在 \(t=-1\) 处分别从上方和下方绕开。上路径减下路径是正向小圈，积分差为 \(2\pi i e^x\)，故乘回指数后跳跃为 \(2\pi i\)。绕 \(x=0\) 正向一圈则因 \(-\log x\) 跳跃 \(-2\pi i\)。两者对应 \(T(\pm2\pi i)\)。

对任意 \(c\)，\(T(c)\) 都与这些矩阵交换。因此仅要求一个候选连接矩阵与跳跃相容，即使同时检查全部有限张量幂、对偶和直和，也不能确定 \(c\)。这里保留的只是这种交换等式。无穷远快速衰减与零点常数项的同时归一化确实唯一确定 \(c=\gamma\)。
## 扇形的快衰减方向

在 \(F_0\) 的坐标中，正实轴上的快衰减直线由
\[
 (1,-\gamma)^\top
\]
生成。指数部分的缩放作用为
\[
 T(-\gamma)\begin{pmatrix}a&0\\0&1\end{pmatrix}T(\gamma)
 =\begin{pmatrix}a&0\\(1-a)\gamma&1\end{pmatrix}.
\]
因此 \(\gamma\) 为有理数等价于某个有理 \(a\ne0,1\) 的这个矩阵所有项均为有理数。对任意实 \(c\) 换入同一公式，所得矩阵与 \(T(\pm2\pi i)\) 的共轭关系相同。它们生成的代数群均为全部下三角仿射群，因为非零平移的各整数倍在加法群中 Zariski 稠密。

若把 \(x\) 换成 \(nx\)，并始终以 \(-\log x\) 归一化零点，得 \(c_n=\gamma+\log n\)。整数权重满足 \(\sum w_n\log n=0\) 时 \(\sum w_n c_n=S\gamma\)。缩放公式 \(c_{mn}=c_n+\log m\) 也允许 \(c_n=c+\log n\) 的任何共同平移。要从[固定直线判据](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)得到数值结论，尚需把实际快衰减方向与该判据所需的算术比较联系起来。


