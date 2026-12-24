# 两变量有理函数的常数像判据

置 \(Y=\operatorname{Ein}(1),\ X=e,\ W=eY,\ G=e(Y-\gamma)\)。在[正侧、零绕数分解](gamma_ein_winding_zh.md)中，\(X,W\) 的像是 \(u,\gamma u+G\)，其中 \(u=e^z\)。该映射延伸至 \(\mathbb Q(X,W)\)，因为在 \(z=1\) 代入原值，而 \(X,W\) 代数独立。

则常数像的原像为
\[
 \{A\in\mathbb Q(X,W):\Phi_0(A)\text{ 为常数}\}=
 \begin{cases}
 \mathbb Q,&1,\gamma,G\text{ 线性无关于 }\mathbb Q,\\
 \mathbb Q((W-s)/(X-r)),&G=s-r\gamma,\ r,s\in\mathbb Q,\\
 \mathbb Q(W-\gamma X),&\gamma\in\mathbb Q .
 \end{cases}
\]
这里允许任意次数与任意分母。

设 \(A=P/Q\) 为既约的非恒定有理函数，像为常数 \(c=A(e,eY)\)。由代数独立性，\(c\) 超越。于是平面曲线 \(P-cQ=0\) 有直线分量 \(w=\gamma u+G\)。这一步对多项式情形可直接比较最高次项，但有理函数还需处理过同一点的直线族。

## 平行和共点

取 \(c\) 在 \(\mathbb C/\overline{\mathbb Q}\) 下的所有域自同构共轭。它们给出无穷多条不同的直线。任何对应不同常数的两条射影直线，其交点都落在 \(P,Q\) 按同一次数齐次化后的公共零点集内。这个集合有限，因为二者互素，且至少一个齐次化后不含无穷远直线。可先选一条线，从其有限个交点中选出一个有无穷多条线经过的点。任何不通过此点的线将与这无穷多条线交于无穷多个不同点，矛盾。即使常数重复，每个常数的直线分量个数也是有限的。因此所有共轭线通过唯一一点。此点在 \(\mathbb C/\mathbb Q\) 的全部自同构下固定，故为有理射影点。

若此点在无穷远，则斜率 \(\gamma\) 有理。若为有限点 \((r,s)\)，则 \(G=s-r\gamma\)，故
\[
 \gamma=(W-s)/(X-r).
\]
代入分解，这一分式的像为常数 \(\gamma\)。有限共点对应上式第二种情形，未能无条件排除。
若平行，\(\gamma\in\mathbb Q\)，则 \(G\) 超越，代换 \(W=\gamma X+G\) 后常值性即说明只依赖 \(G\)。若有限共点，\(\gamma\) 必超越，因为若是代数数将与 \(X,W\) 代数独立矛盾。代换 \(W=s+\gamma(X-r)\) 后常值性就说明只依赖 \(\gamma\)。这也证明三种情形互斥。

## 多项式情形

有限共点时任意多项式的常数像都可在 \(u=r\) 求值，得到有理数。因此
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 \{A\in\mathbb Q[X,W]:\Phi_0(A)\text{ 为常数}\}=\mathbb Q.
\]
若 \(\gamma\) 有理，该常数像子环恰为 \(\mathbb Q[W-\gamma X]\)。
## 有限共点时加入二阶矩

本节两变量分类也见[原有的常值域笔记](gamma_ein_fixedfield_zh.md)。补充其有限共点情形，设 \(G=s-r\gamma\)，\(r,s\in\mathbb Q\)。令
\[
 Z=e P_2(1),\quad h=\gamma^2/2+\pi^2/12
\]
如[多阶对数矩](gamma_ein_moment_winding_zh.md)。在 \(\mathbb Q[X,W,Z]\) 中，零绕数常值多项式环为
\[
 \begin{cases}
 \mathbb Q[Z-aX-bW],&h=a+b\gamma,\quad a,b\in\mathbb Q,\\
 \mathbb Q,&h\notin\mathbb Q+\mathbb Q\gamma.
 \end{cases}
\]

证明时用 \(\gamma=(W-s)/(X-r)\) 作变量，故 \(\gamma,X,Z\) 代数独立。令
\(A(u,z)=P(u,s+\gamma(u-r),z)\)。
若 \(P\) 非恒定且有常数像，则 \(A\) 沿经过 \((X,Z)\) 斜率为 \(h\) 的直线恒定。\(A_z(X,Z)\ne0\)，否则由一阶条件 \(A_u(X,Z)=0\)，两个偏导都恒零，代 \(u=r\) 就只能得到有理常数。故 \(h\in\mathbb Q(\gamma,X,Z)\)。看 \(A\) 的最高次齐次项得 \(h\) 在 \(\mathbb Q(\gamma)\) 上代数，从而 \(h\in\mathbb Q(\gamma)\)。

令 \(U=Z-h(X-r)\)，它对 \(\mathbb Q(\gamma)\) 超越。代入交点有 \(P(X,W,Z)=P(r,s,U)\)，故 \(P(r,s,z)\) 非恒定。在交点取直线导数，得到多项式恒等式
\[
 P_X(r,s,z)+\gamma P_W(r,s,z)+hP_Z(r,s,z)=0.
\]
最后一个偏导非零，故 \(h=a+b\gamma\)。又 \(U=Z-a(X-r)-b(W-s)\)，即得所列多项式环。原来的有理函数不变量 \(\gamma\) 仍存在。
