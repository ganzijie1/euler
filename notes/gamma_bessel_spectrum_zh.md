# 贝塞尔列和指数积分的常数像

取实代数数域 \(k=\overline{\mathbb Q}\cap\mathbb R\)。记 \(P=(I,J)^\mathsf T,\ Q=(g(1),\theta g(1)-I/2)^\mathsf T\)，\(Y=\operatorname{Ein}(1)\)，\(Z=Q-\gamma P=(K_0(2),-K_1(2))^\mathsf T\)，\(U=Y-\gamma=E_1(1)\)。令
\[
 \mathcal A=k[e^{\pm1},P_1,P_2,Q_1,Q_2,Y].
\]
沿用[绕数构造](gamma_ein_winding_zh.md)中 [Fischler–Rivoal](https://arxiv.org/pdf/2610.16603) 的正侧分解及绕数版本 \(\Phi_j\)。假设 \(\gamma\in k\)。则
\[
 \{a\in\mathcal A:\Phi_0(a)\text{ 为常数}\}
 =k[e^2 Z_1,e^2 Z_2,e U].
\]
这三个生成元代数独立。若再要求对全部整数绕数常值，则只剩 \(k\)。

## 联合取值

\(\mathcal A\) 的唯一生成关系为 \(\det[P,Q]=-1/2\)。事实上按[多尺度函数证明](gamma_bessel_multiscale_zh.md)，贝塞尔两解给出 \(\mathrm{SL}_2\)，并与对数的加法群独立。[指数积分系统](gamma_ein_value_orbit_zh.md)的微分 Galois 群可解，已含该对数。半单的 \(\mathfrak{sl}_2\) 与可解代数没有非零共同商，因此合并后可固定对数，对贝塞尔解作任意行列式为一的变换，同时独立选择指数缩放和指数积分平移。用[取值轨道](gamma_bessel_value_ring_zh.md)即得。用 \(Z,U\) 替换 \(Q,Y\) 保持生成关系。

## 正侧分量

设 \(t=\exp(z-1)\)，分解的取值处为 \(t=1\)。对贝塞尔两解，衰减解 \(K_0(2x)\) 有频率 \(-2\)，增长解可用 \(I_0(2x)-c K_0(2x)\)，其中 \(c=\pm i/\pi\) 取决于上下侧。因为 \(K_0(2x e^{\pm i\pi})=K_0(2x)\mp i\pi I_0(2x)\)，旋转后的 \(K_0\) 在相应的一侧有单频率 \(+2\) 的宽扇形展开。对 \(x\,d/dx\,/2\) 求导不改变频率。函数列 \(Q(x)-\gamma P(x)=Z(x)+\log x\,P(x)\) 中对数项在 1 处为零。由分解唯一性
\[
 \Phi_0(P)=t^2(P-cZ)+ct^{-2}Z,\quad
 \Phi_0(Z)=t^{-2}Z,\quad
 \Phi_0(e)=et,\quad\Phi_0(U)=t^{-1}U.
\]
对 \(\Phi_0(a)\) 在 \(t=1\) 求导。若为常数像，因 \(a\) 的系数是实代数数，实部和虚部分别为零。由唯一生成关系，下面两导子在坐标环中消去 \(a\)
\[
 e\partial_e+2P\cdot\partial_P-2Z\cdot\partial_Z-U\partial_U,\qquad
 Z\cdot\partial_P .
\]
第二个导子对应 \(P\mapsto P+sZ\)，在 \(Z_i\ne0\) 的两个开片上固定 \(Z\) 的纤维均为一条平移直线。故不变量只依赖 \(Z,e,U\)，分母同时可取 \(Z_1,Z_2\) 的幂，约分后均可去掉。第一个导子的零权部分便恰好是所列三元多项式环。

## 绕数

记 \(T=2\pi i j\)。延拓后 \(Z(x)\) 的衰减解变为 \(Z(x)-TP(x)\)，\(\log x\) 增加 \(T\)。故
\[
 \Phi_j(e^2 Z)=e^2 Z+e^2 T(t^4-1)(P-cZ+cTP),
 \qquad
 \Phi_j(eU)=eU+Te(t-1).
\]
若三生成元的多项式对所有 \(j\) 均为常数像，则它在 \(t=1\) 的值说明所得表达式与 \(T\) 无关。给前两个生成元赋权 2，最后一个赋权 1。假定多项式最高权 \(r>0\)，在这一层取前两个变量总次数最大的 \(d\)。则 \(T^r\) 的系数中，最高 \(t\) 次数为 \(4d+r-2d\)，只来自这个双次数。该系数是前两变量的非零齐次多项式在 \(I,J\) 处的值乘非零常数。由代数独立性不为零，矛盾。

这表明零绕数下的常值性质不能从定义上推广到所有绕数。假定 \(\gamma\) 代数时，这两个计算彼此相容。
