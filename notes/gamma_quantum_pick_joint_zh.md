# 函数与对数导数同时比较时的刚性

取 \(p\ge7,\ q\in\mathbb Z_p\)，写
\[
 X=Y_q(w)=Z(w e^{-q^2w/(1+(q-1)w)}),\qquad H=D\log X,\quad D=w\,d/dw.
\]
令 \(\pi^{p-1}=-p,\ \tau^p=p^3\pi\)。则 \(v_p(\tau)=(3p-2)/(p(p-1))=\lambda\)。若 \(\widetilde X=w+O(w^2),\ \widetilde H=D\log\widetilde X\)，并且在 \(w=\tau z\) 下两差
\[
 \widetilde X-X,\quad \widetilde H-H
\]
都在闭单位盘收敛，则 \(\widetilde X=X\)。以下允许任意复完备 \(p\) 进系数域 \(\mathbb C_p\) 中的系数。

## 有限特征的次数下界

令 \(K=\operatorname{Frac}(\mathbb C_p\langle z\rangle)\) 为闭盘 Tate 代数的分式域。\(X(\tau z)\) 不满足任何 \(K\) 上次数小于 \(p\) 的非零多项式。

设 \(m_n=[w^{n+1}]Z\)。由[临界半径](gamma_quantum_mirror_zh.md)中的加权估计，\(v_p(m_n)+n\lambda\ge1/(p-1)\) 对 \(n>0\) 成立，等号仅在 \(n=p^j,\ j\ge1\) 处。内层指数变换除一次项外的相应加权赋值严格高于 \(1/(p-1)\)，因为第 \(n+1\) 次项的赋值至少为 \(-v_p(n!)\)，其中 \(n=1\) 时用 \(\lambda>1/(p-1)\)，\(n\ge2\) 时用数位和公式。

于是 \(V=(X(\tau z)/(\tau z)-1)/\pi\) 的系数均整。对 \(n=p^j,\ l=n/p\)，Lagrange 公式中仅有 \(g_p^l(n+1)^{l-1}/l!\) 达到最低赋值，\(g_p=[w^p]2S/I\) 满足 \(p^3g_p\equiv2\bmod p\)。又 \(\pi^{l-1}/l!\equiv1\) 模极大理想，因为剔去 \(p\) 倍数后的各块阶乘模 \(p\) 等于 \(-1\)。从而
\[
 \bar V=2\sum_{j\ge1}z^{p^j},\qquad
 (\bar V+2z)^p-(\bar V+2z)=-2z.
\]
该 Artin–Schreier 方程没有 \(\overline{\mathbb F}_p(z)\) 有理解，因为有理解不能有有限极点且多项式的正次数不合。分裂域由任一根生成，伽罗瓦群为 \(\mathbb F_p\) 加法群的子群，故次数恰为 \(p\)。若 \(V\) 满足更低次的 \(K\) 上关系，清分母后将所有 Tate 系数按最大 Gauss 范数归一化并约化，会给出非零低次关系，矛盾。\(X\) 与 \(V\) 只差一次可逆仿射变换，故结论成立。

## 两差同时收敛

以下省略代入 \(w=\tau z\) 的记号。设 \(B=\widetilde X-X,\ E=\widetilde H-H\) 属于 \(K\)，则
\[
 DB=BH+(X+B)E.
\]
若 \(B\ne0\)，有 \(H=\alpha+\beta X,\ \alpha,\beta\in K\)。因 \(D X=XH\)，微分 \(DH,D^2H\) 分别是 \(X\) 的至多二次、三次多项式。写
\[
 \mathcal B(H)=\tfrac34(DH/H)^2-\tfrac12D^2H/H,\qquad
 H_0=(1-w)(1-(q-1)^2w)/(1+(q-1)w)^2.
\]
由[射影微分恒等式](gamma_quantum_projective_zh.md)，
\[
 \tfrac34(DH)^2-\tfrac12 H D^2H+XH^4-\mathcal B(H_0)H^2=0.
\]
若 \(\beta\ne0\)，左端是首项 \(\beta^4X^5\) 的五次多项式，与次数下界矛盾。若 \(\beta=0\)，由 \(H\in K,\ H(0)=1\) 得 \(X\in K\)，同样矛盾。故 \(B=0\)，进而 \(E=0\)。

该证明实际上只要求两差都在闭盘的亚纯函数域中。它阻止[单一观测的拼接](gamma_quantum_pick_gluing_zh.md)同时保留两项。要用于无理性，仍需由实端关系产生一个不同的比较对象并证明这两个局部条件。

## 次数恰为 p，且共轭可以写出

记 \(U=w\exp(-q^2 w/(1+(q-1)w))\)。对 \(\zeta^p=1\) 取 \(X_\zeta=Z(\zeta U)\)，\(V_\zeta=(X_\zeta/w-1)/\pi\)。则 \(X_\zeta\) 是 \(X\) 的全部 \(K\) 共轭，\(K(X)/K\) 为循环扩张。

考虑下式，它在两个变量的闭单位盘均收敛
\[
 F(z,T)=\frac{\log(1+\pi T)-g(\tau z(1+\pi T))
                   +q^2\tau z/(1+(q-1)\tau z)}{\pi}.
\]
按加权估计，\(g\) 中只有第 \(p\) 项保留。对数中仅 1 与 \(p\) 次项保留，故约化为
\[
 \bar F=T-T^p-2z^p.
\]
将 \(F\) 乘以负号，按 \(T\) 的 Weierstrass 预备定理可分解成单位乘首一 \(p\) 次多项式。具体地先写 \(-F=P+E\)，其中 \(P=T^p-T+2z^p\)，\(\|E\|<1\)。按 \(P\) 做首一长除，得到范数不增的商、余数算子（由多项式稠密性延拓）。令 \(Q\) 为商算子，则 \(h\mapsto1-Q(hE)\) 为压缩，唯一不动点 \(h\) 满足 \(\|h-1\|<1\)，且 \(Q(-hF)=1\)。这就得到所需多项式 \(-hF\)。

每个 \(V_\zeta\) 系数均整，代入 \(F\) 合法，因 \(\log\zeta=0\) 有 \(F(z,V_\zeta)=0\)。其常数项 \((\zeta-1)/\pi\) 两两不同，约化后仍不同。这些 \(p\) 个根与上文次数下界给出不可约性。最后，若 \(V_\zeta-V\) 的约化为常数 \(i\in\mathbb F_p\)，可在 \(\mathbb C_p\langle z\rangle[T]/(-hF)\) 内从 \(T+i\) 提升根。该环在首一余式基底的最大范数下完备，乘法范数次乘，导数约化为 \(-1\)。Newton 迭代给出唯一同余的根。将 \(T\) 代成 \(V\)，在有界形式幂级数环中由同一唯一性可知此根为 \(V_\zeta\)。故所有根均在 \(K(V)\)，伽罗瓦群经约化的平移参数与 \(\mathbb F_p\) 同构。

特别地 \(H_\zeta=D\log X_\zeta\) 是 \(H\) 的共轭，因为代数扩张上导数延拓唯一。\(H_\zeta=H_0 I(X_\zeta)^2=1+(2\zeta-q^2)w+O(w^2)\)，故它们两两不同。于是 \(K(H)=K(X)\)，而且 \(1,X,H\) 在 \(K\) 上线性无关。后一个断言也可直接由上面的五次关系得到。
