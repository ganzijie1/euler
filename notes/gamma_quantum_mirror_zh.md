# 贝塞尔比值的逆函数与所有地方的收敛半径

记
\[
 I(z)=\sum_{n\ge0}\frac{z^n}{n!^2},\quad
 S(z)=\sum_{n\ge1}\frac{H_n z^n}{n!^2},\quad
 g(z)=2S(z)/I(z),\qquad W(z)=z e^{-g(z)}.
\]
令 Z 为 W 在零点的复合逆。系数全为有理数，Z 的复收敛半径为 \(e^{-2\gamma}\)。在每个素数 p 处，Z 与 W 有相同收敛半径
\[
 R_p=\begin{cases}
 p^{-2/(p-1)}&p=2,3,\\
 p^{-(3+1/(p-1))/p}&p\ge5.
 \end{cases}
\]

## 正实轴

由[贝塞尔解](gamma_quantum_line_zh.md)的 Wronskian 或直接求导，
\[
 \theta g=1-I^{-2},\quad \theta W=W I^{-2},\qquad
 w Z'(w)=Z(w)I(Z(w))^2,\qquad\theta=z\,d/dz.
\]
故 Z 的每个正次系数为正，逐阶比较即可。正实轴上
\[
 W(z)=e^{-2\gamma}\exp(-2K_0(2\sqrt z)/I(z)).
\]
它严格递增至 \(e^{-2\gamma}\)，有限正点处导数非零。Z 在该端点发散，且由正系数的 Pringsheim 定理知无更小的收敛半径。由 [Bessel 大变量展开](https://dlmf.nist.gov/10.40) 还有
\[
 \sqrt{Z(w)}=\tfrac14\log\frac{2\pi}{1-e^{2\gamma}w}+o(1)
 \qquad (w\uparrow e^{-2\gamma}).
\]

## 素数至少为五

写 \(\lambda=(3+1/(p-1))/p,\ g_n=[z^n]g\)。有
\[
 v_p(g_n)+\lambda n\ge 1/(p-1)
\]
且仅 n=p 取等号。事实上对 S，令 \(h=\lfloor\log_p n\rfloor\)，有
\[
 2v_p(n!)+h+1/(p-1)
 \le 2n/(p-1)+h-1/(p-1).
\]
当 \(h\ge1\) 时，\((h-1/(p-1))/p^h\) 在 h=1 后严格递减。h=0 时直接估计。n=p 时 \(v_p(H_p)=-1\)。除以 I 不改变结论，因为 I 的每个正阶系数加相应权后赋值严格为正。

展开指数，每个由 l 个因子产生的项，计入 \(1/l!\) 的代价后，加权赋值至少为 \(s_p(l)/(p-1)\)，其中 \(s_p\) 为 p 进数位和。故 W 在所列圆盘内收敛，且当 \(n=p^k,\ k\ge1\) 时，
\[
 v_p([z^{n+1}]W)+\lambda n=1/(p-1).
\]
唯一达到下界的是 \(g_p^{n/p}(-1)^{n/p}/(n/p)!\)。对逆函数，Lagrange 公式为
\[
 [w^{n+1}]Z=\frac{[z^n]\exp((n+1)g(z))}{n+1}.
\]
每个 l 阶项多出 \((n+1)^{l-1}\)，不降低赋值，且 n 为 p 的正次幂时不改变赋值。因此半径相同。
## p 为 2 或 3 时的整性

令 \(b=2/(p-1),\ c=p^b,\ A(z)=I(cz),\ a_n=c^n/n!\,^2\)，则 \(v_p(a_n)=b s_p(n)\)。有
\[
 a_{pn}/a_n=\left(\prod_{1\le j\le pn,\ p\nmid j}j\right)^{-2}
 \equiv1\bmod p^{1+v_p(n)} .
\]
后一式按完整单位剩余系分段，取逆将单位配对后平方即可。

写 \(U=1-A^{-2}=\sum u_n z^n=\theta g(cz)\)。则 \(u_{pn}\equiv u_n\bmod p^{1+v_p(n)}\)。事实上展开为 \(A-1\) 的各次幂。对 n 的有序分拆 \(n=\sum n_i\)，令 \(h=\min_i v_p(n_i),\ t=v_p(n)\)。从最低非零位加到 t 位，至少进位 \(t-h\) 次，因此
\[
 v_p(\prod a_{n_i})\ge b+2(t-h).
\]
把每个 \(n_i\) 乘 p 后，乘积之差至少再获得 \(1+h\) 阶。对 pn 的分拆中含非 p 倍数部分的，直接用 \(h=0\) 得到足够赋值。故同余成立。

于是 \(g(cz^p)-pg(cz)\in pz\mathbb Z_p[[z]]\)。令 \(F=\exp(\pm g(cz))\)，则
\(F(z^p)/F(z)^p\in1+pz\mathbb Z_p[[z]]\)，推出 F 为整。确实由低阶至高阶归纳，在 n 次项处，已知的低阶部分满足模 p 的 Frobenius 恒等式，故 \(p[z^n]F\) 被 p 整除。这样 \(W(cz)/c\) 及其逆 \(Z(cz)/c\) 都为整。

## 单位圆是精确边界

模 p 有
\[
 (A-1)/p^b\equiv L(z)=\sum_{i\ge0}z^{p^i}.
\]
这是因为只有数位和一的下标保留，而单位阶乘平方模 p 为 1。故 \((A^{\pm2}-1)/(2p^b)\equiv\pm L(z)\bmod p\)，其中 \(b>v_p(2)\)。

若 \(V=W(cz)/c\) 的半径大于 1，则模每个固定 p 的幂均为多项式。等式
\((\theta V-V)/(2p^b)=V(A^{-2}-1)/(2p^b)\)
模 p 将推出 L 有理。这不可能，因为 \(L-L^p=z\) 迫使任何有理函数解没有有限极点，同时其次数又不可能满足等式。

若 \(V=Z(cz)/c\) 的半径大于 1，同样用 \(\theta V=V A(V)^2\)，得到 \(L(\bar V)\) 为有理函数。故方程 \(Y-Y^p=\bar V\) 有有理函数解。右端是非零多项式，解必须是多项式，故右端次数被 p 整除。然而 \(\theta\bar V=\bar V\)，所以所有非零项的次数均为 1 模 p，矛盾。证毕。

