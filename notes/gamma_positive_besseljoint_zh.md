# Bessel 商与指数原函数的共同独立性

记
\[
 G_b(t)=\sum_{j\ge1}\frac{H_j (bt)^{2j}}{(j!)^2},\qquad R_b=G_b/I_b .
\]
这里 \(H_j\) 为调和数。可在[多尺度结论](gamma_positive_besselmany_zh.md)的联合独立族中再加入所有 \(G_b(1)\)。这同时接合了[第二列解](gamma_bessel_multiscale_zh.md)与指数权重原函数。

## 证明

用 \(R_b'=(1-I_b^{-2})/t\)。若添加的原函数 R 与 A,H 一起有依赖，则基础域里有有理式的导数等于它们导数的非平凡常数线性组合。固定 b，按 \(I_b\) 展开取 \(-2\) 次项，设系数为 S。写 \(Z_b=V_b/I_b\)，须有
\[
 S'-2Z_bS/t=-d_b/t ,
\]
其中 \(d_b\) 为 \(R_b\) 的系数。右边来自这一项的负幂，其他原函数的导数均无此负幂。在其他 Bessel 尺度和指数生成的底域上，S 作为 \(Z_b\) 的有理式不能有有限极点，仍由 Riccati 无代数解得到。若 S 非零且次数为 l，则左边 \(l+1\) 次系数为首系数乘 \(-(l+2)/t\)，矛盾。故所有 \(d_b=0\)。其余独立性已证。

取值时用 \(G_b\) 及 \(\theta G_b\) 替换 R，\(\theta=t\,d/dt\)。由
\[
 \theta^2 G_b=4b^2t^2G_b+2V_b,\qquad
 I_b\theta G_b-G_b V_b=I_b^2-1
\]
可见方程组线性且新增导数坐标并不提升超越次数。G 的指数生成系数有公分母界，故同一取值定理适用。

## 一组抵消所有常数项的实数

对正有理数 r 定义
\[
 X_r=\frac{K_0(2r)}{I_0(2r)}-E_1(r),\qquad
 Y_r=\int_1^\infty e^{-(r+1/r)x} I_0(2x)\frac{dx}x-E_1(r)
 \quad(r\ge1).
\]
其中 X 可取全部正有理数，Y 限制 \(r\ge1\)。则所有 X,Y 在
\(\overline{\mathbb Q}(e,I_b(1),V_b(1),A_m(1): b>0,\ m\ne0\text{ 有理})\)
上联合代数独立。因为
\[
 X_r=R_r(1)+A_{-r}(1),\qquad
 Y_r=A_{-r}(1)-H_{1,-r-1/r}(1).
\]
相同下标的[无穷区间积分](gamma_positive_besseltail_zh.md)共同含有 \(-\gamma-\log r\)。上述结论对消去它以后的量有效。

进一步，对任意一组正有理数 r 取
\[
 Z_r=\int_1^\infty e^{-(1+r^2)x} I_0(2rx)\frac{dx}x-\frac{K_0(2r)}{I_0(2r)}
 \quad(0<r\le1).
\]
此时 \(Z_r=\log r-H_{r,-1-r^2}(1)-R_r(1)\)。若 r 为同一个有理数的各个整数次幂，加入公共对数只会使超越次数损失至多一。
