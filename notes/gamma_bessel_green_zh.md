# 贝塞尔比值的正算子表示

定义
\[
 I(z)=\sum_{j\ge0}\frac{z^j}{(j!)^2},\quad
 H(z)=\sum_{j\ge1}\frac{H_j z^j}{(j!)^2},\quad R(z)=H(z)/I(z).
\]
由[百万位证书](gamma_million_bound_zh.md)中的贝塞尔恒等式，
\(R(x^2)=\gamma+\log x+K_0(2x)/I_0(2x)\) 对正实 \(x\) 成立。

在 \(L^2(0,1)\) 中令
\[
 h(t)=-\tfrac12\log t,\qquad
 (Tf)(t)=\int_0^1-\log(\max(t,u)) f(u)\,du .
\]
\(T\) 对称且核平方可积，\(\langle f,Tf\rangle=\int_0^1|\int_0^v f|^2\,dv/v\) 严格正定。则对于 \(z>0\)
\[
 R(z)=2z\langle h,(1+zT)^{-1}h\rangle .
\]
事实上令 \(g(t)=H(zt)+(h(t)-R(z))I(zt)\)。直接求导得 \((tg')'=zg\)，\(g(1)=0,\ \lim_{t\to0} tg'=-1/2\)。积分得 \(g=h-zTg\)，在零点比较常数即得公式。

## 两侧有理估计

对非零有限维子空间 \(U\)，记
\[
 L_U(z)=2z\max_{f\in U}(2\langle h,f\rangle-\langle f,(1+zT)f\rangle).
\]
配方得 \(R-L_U=2z\min_{f\in U}\langle g-f,(1+zT)(g-f)\rangle\)。若 \(f_U\) 实现最大值，则
\[
 0\le R-L_U\le 2z\|h-(1+zT)f_U\|^2 .
\]
对 \(U=\operatorname{span}\{t^j,t^j\log t:0\le j<n\}\)，所有矩阵元在有理 \(z\) 处均为有理数。可用
\[
 T(t^r)=\frac{1-t^{r+1}}{(r+1)^2}
\]
及其对 \(r\) 的导数直接计算，严格下界来自 \(g\) 中 \(\log t\) 的系数不是多项式。

## 消去对数

取 \(x=2^k\)，\(z=x^2\)，则
\[
 (k+1)R(z)-kR(4z)=\gamma+(k+1)E(x)-kE(2x),\qquad E(x)=K_0(2x)/I_0(2x).
\]
由正积分和幂级数，\(E(x)>E(2x)>0\)。因此若 \(U\) 的第一个残差上界小于 \(E(x)/(k+1)\)，使用 \((k+1)L_U(z)-k L_U(4z)\) 仍严格大于 \(\gamma\)。其余尚需控制的量是第二个残差和最终有理分母。
## 无穷远的精确值

对任意互异实数 \(s_1,\ldots,s_m>1/2\)，取 \(U=\operatorname{span}(s_i t^{s_i-1})\)。则
\[
 L_U(z)=\tfrac12 r^\top(C+G/z)^{-1}r,\quad
 C_{ij}=1/(s_i+s_j),\quad G_{ij}=s_i s_j/(s_i+s_j-1),\quad r_i=1/s_i .
\]
由原函数积分公式直接得到。令 \(v=C^{-1}r\)，有
\[
 \frac1x-\sum_i\frac{v_i}{x+s_i}
 =\frac1x\prod_i\frac{s_i-x}{s_i+x}.
\]
两端极点及零点确定此式，零点处的留数给出常数。比较常数项即得
\[
 L_U(+\infty)=\sum_i 1/s_i,\qquad
 0<L_U(+\infty)-L_U(z)\le\frac{v^\top Gv}{2z}.
\]
第二式由将极限最优向量代入有限参数的变分式得到。若某个 \(s\) 重复 \(d\) 次，把对应向量换为 \(t^{s-1}(\log t)^j,\ 0\le j<d\)，仍取相同的重复和。因为对邻近互异参数先作差商换基，极限后 Gram 矩阵仍可逆。特别地前面的双重节点空间极限为 \(2H_n\)。
## 单重和双重节点的首项

令 \(s_i=1,\ldots,n\)，每个节点重复 \(d=1\) 或 2 次，\(m=n(n+1)\)。则
\[
 L_U(z)=dH_n-\frac{C_d(n)}z+O_n(z^{-2}),\qquad
 C_1(n)=m,\quad C_2(n)=m^2+2m.
\]
而且 \(0<dH_n-L_U(z)\le C_d(n)/z\) 对所有正 \(z\) 成立。

为证此式，记 \(f=\sum v_i s_i t^{s_i-1}\)，重复时取差商极限。由上节
\[
 \int_0^1 f(t)t^x\,dt=W(x)-(-1)^{dn},\qquad
 W(x)=\prod_{i=1}^n\left(\frac{i-x}{i+x}\right)^d.
\]
在无穷远比较首项得 \(f(1)=-(-1)^{dn}dm\)。在 \(-1\) 处比较主部可得 \(f\) 的零次项。单重时是 \(m\)，双重时是
\[
 2m^2(1-H_{n+1}-H_{n-1})-m^2\log t .
\]
计算 \(\int f^2\) 时，把一个 \(f\) 展开，在 \(x=0,\ldots,n-1\) 处取另一个的 Mellin 值与导数。每个正整数点 \(x<n\) 的 \(W\) 值都为零，双重时导数也为零。常数 \(-(-1)^{dn}\) 的总贡献为 \(dm\)。在 \(x=0\) 另加 \(W(0)=1,\ W'(0)=-2dH_n\) 的贡献，即得 \(\|f\|^2=2C_d(n)\)。最后展开有限矩阵逆得到首项。
