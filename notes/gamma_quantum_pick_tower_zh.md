# 固定素数处的逐层次数

令 \(p\ge5,\ k\ge1,\ d=p^k\)，
\[
 \lambda_k=\frac2{p-1}+\frac{p-2}{(p-1)p^k},
 \qquad v_p(\tau)=\lambda_k,\quad K_k=\operatorname{Frac}\mathbb C_p\langle w/\tau\rangle.
\]
沿用[闭盘比较](gamma_quantum_pick_joint_zh.md)的 \(X=Z(U),\ H=D\log X\)，其中 \(U=w\exp(-q^2w/(1+(q-1)w)),\ q\in\mathbb Z_p\)。在原点的形式 Laurent 级数域中有
\[
 [K_k(X):K_k]=[K_k(H):K_k]=p^k,\qquad K_k(X)=K_k(H).
\]
全部共轭由 \(X_\zeta=Z(\zeta U),\ H_\zeta=D\log X_\zeta,\ \zeta^{p^k}=1\) 给出。这里不要求较高层为正规扩张。

## 最小赋值

写 \(g=2S/I\)，令 \(v\) 表示 Gauss 赋值。则
\[
 v(g(\tau x))=1-k+1/(p-1)
\]
且仅 \(x^{p^k}\) 一项达到最小值。事实上若 \(p^j\le n<p^{j+1}\)，则 \(S(\tau x)\) 第 \(n\) 项的赋值至少为
\[
 2/(p-1)-j+\frac{p-2}{p-1}p^{j-k},
\]
且 \(n=p^j\) 时取等号，同一段其余项严格更高。该下界从 \(j\) 到 \(j+1\) 的差为 \(-1+(p-2)p^{j-k}\)，故唯一最低段为 \(j=k\)。又 \(I(\tau x)-1\) 赋值严格正，结论得证。

## 从输出坐标看连通性

写 \(E(x)=\exp(dg(\tau x))\)。上式给出 \(v(E-1)=1+1/(p-1)\)。在 \(F=\operatorname{Frac}\mathbb C_p\langle x\rangle\) 内，\(E\) 不是 \(p\) 次幂。若 \(y^p=E\)，由 Gauss 赋值有 \(v(y)=0,\ \bar y=1\)，二项式展开迫使 \(v(y-1)=1/(p-1)\)。取 \(\pi^{p-1}=-p,\ V=(y-1)/\pi\)，约化得到
\[
 \bar V^p-\bar V=\alpha x^{p^k},\quad \alpha\in\overline{\mathbb F}_p^\times .
\]
右侧逐次扣除 \(f^p-f\) 可化成 \(\alpha^{1/p^k}x\)，故无有理解。这里 \(F\) 的 Gauss 剩余域为 \(\overline{\mathbb F}_p(x)\)，因为分子分母各自按最大范数缩放后约化为多项式。

于是 \(Y^d-E(x)\) 在 \(F\) 上不可约。确实它的分裂域由一个根生成，伽罗瓦群嵌入 \(\mu_d\)，若阶数小于 \(d\)，该根的 \(d/p\) 次幂将给出 \(E\) 的 \(p\) 次根。因此
\[
 \mathcal A=\mathbb C_p\langle x,Y\rangle/(Y^d-E(x))
\]
是整环，关于 \(x\) 的闭盘代数自由，基为 \(1,\ldots,Y^{d-1}\)。

## 换到输入坐标

令 \(z=U(w)/\tau\)。这在 \(w/\tau\) 闭盘是自同构，因为线性项为 1，其余项范数严格小于 1。现在用 \(x=zY\) 作换元，有
\[
 \mathcal A\simeq \mathbb C_p\langle z,Y\rangle/(Y^d-E(zY)).
\]
两边的 \(Y\) 及 \(Y^{-1}=Y^{d-1}E^{-1}\) 都幂有界，故互逆代入合法。右边定义式是 \(Y^d-1\) 加范数小于 1 的项，按[前文的压缩除法](gamma_quantum_pick_joint_zh.md)化为首一 \(d\) 次多项式乘单位。因商环是整环，该多项式在 \(K_k\) 上不可约。

原点处 \(Y=X_\zeta/U\) 是其根，由 \(W(X_\zeta)=\zeta U\) 取 \(d\) 次幂即可。只需在足够小的原点邻域内代入预备分解，因 \(Y(0)=\zeta\) 使得缩小后范数为 1。常数项两两相异，得到全部 \(d\) 个嵌入。微分延拓唯一，故 \(H\in K_k(X)\)，又 \(H_\zeta=1+(2\zeta-q^2)w+O(w^2)\)，所以它生成同一个域。

由于 \(\lambda_k\downarrow2/(p-1)\)，相对于半径 \(p^{-2/(p-1)}\) 的开盘中亚纯函数域，\(X,H\) 各自超越。确实任何有限次多项式关系在所有较小闭盘上都仍成立，违反逐层次数下界。

## 开盘上的三维轨道

写 \(K_\infty\) 为上述开盘的亚纯函数域。则
\[
 \operatorname{trdeg}_{K_\infty} K_\infty(X,H,DH)=3.
\]
若有多项式关系，可设系数在原点没有极点。限制到每个较小闭盘后，对所有 \(\zeta\in\mu_{p^\infty}\) 有同一个关系，代入 \(X_\zeta,H_\zeta,DH_\zeta\) 仍成立。写
\[
 x=Z(T),\quad h=H_0(w)I(x)^2,\qquad
 h_1=(DH_0)I(x)^2+2H_0(w) I(x) h\, x I'(x).
\]
这里 \(H_0=D\log U\)。代入 \(T=\zeta U(w)\) 时这三式恰为上述三坐标。对给定的 \(w\) 次数，关系左端是 \(\zeta\) 的多项式，因无穷多根而恒为零。故将 \(T\) 看成独立变量时关系仍成立，理由是每个 \(\zeta^j\) 的系数都含公因子 \(U(w)^j\)，在形式级数环中可约去。

在 \((x,I(x),xI'(x))\) 与 \((x,h,h_1)\) 之间只有有限代数扩张。又 \(T\mapsto x\) 可逆，故这将给出 \(x,I(x),xI'(x)\) 在 \(K_\infty\) 上的关系。这三个形式级数的系数有理，在 \(\mathbb C\) 上的代数独立性见[贝塞尔发散展开](gamma_bessel_algebraic_zh.md)，将该文变量平方后即得。对固定的有限个单项式，其系数矩阵在有理数上有满秩有限子式，因此扩域到 \(K_\infty\) 后仍然独立。矛盾。

由射影微分恒等式，\(D^2 H\) 在上述三变量生成的域中。因此所考察的微分域的超越次数恰为 3。
