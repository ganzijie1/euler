# 大圆盘亚纯函数域上的微分 Galois 群

沿用[有限扩张](gamma_quantum_finite_cover_zh.md)的 \(L_b\)，只考虑 \(b>1\)。写 \(R_*=p^{(p-1)/p^2}\)，\(X=\Phi_{p,a}\)。以下推导
\[
 \operatorname{trdeg}_{L_b} L_b(X)=
 \begin{cases}
 3&b>R_*,\\
 2&1<b\le R_*,\ a\ne a_p,\\
 0&1<b\le R_*,\ a=a_p.
 \end{cases}
\]

## 单个 Bessel 方程

对正整数 \(h\)，取 \(I_h=I(\pi_pt^h)\)，\(D=t\,d/dt\)。证明 \(q=DI_h/I_h\) 不在 \(L_b\) 内。由阶乘赋值，
\[
 [t^m]\log I_h\in\pi_p^2\mathcal O_{\mathbb C_p},\qquad
 v_p([t^{2hp^k}]\log I_h)=2/(p-1).
\]
事实上 \(I_h-1\) 的系数均被 \(\pi_p^2\) 整除，且对数展开中第 \(j\ge2\) 项除以 \(\pi_p^2\) 后赋值至少 \(2(j-1)/(p-1)-v_p(j)>0\)。因此 \(q\) 收敛半径恰为 1，且对固定 \(e\ge1\)，其第 \(ep^k\) 项系数趋于零。

若 \(q\in L_b\)，则单位圆周上必有有限个极点，由 \(Dq+q^2=4h^2\pi_p^2t^{2h}\) 知它们都是简单极点，且极点 \(\lambda\) 的留数为 \(\lambda\)。扣掉所有 \(\lambda/(t-\lambda)\) 后半径大于 1。取各极点剩余类乘法阶的公倍数 \(e\)，则 \(\lambda^{-ep^k}\to1\)。从而 \(q\) 的第 \(ep^k\) 项系数趋于极点个数的相反数，与趋零矛盾。

在 \(L_b\) 上可将基本矩阵放入 \(\mathbb C_p((t))(\log t)\)，其中 \(\log t\) 为形式对数。由 Laurent 级数中没有 \(1/t\) 的原函数，常数域仍为 \(\mathbb C_p\)。形式对数平移给出非平凡幺幂群，其唯一固定线由正则解给出。若单个微分 Galois 群为真子群，则该线不变，导致 \(q\in L_b\)，故群为 \(\mathrm{SL}_2\)。

## 联合群

对 \(h=1,p\)，取基本矩阵 \(Y_1,Y_p\) 使 \(X=Y_1 C_a Y_p^{-1}\)，其中
\[
 C_a=\begin{pmatrix}1&0\\(1-1/p)a&1/p\end{pmatrix}.
\]
若 \(b>R_*\)，联合群若非直积，由[李代数论证](gamma_quantum_tensor_radius_zh.md)存在非零代数水平同态。其原点 Puiseux 展开为 \(cS+dB\)，记号同[有限扩张](gamma_quantum_finite_cover_zh.md)。若 \(c=0\)，与秩一解的超越性冲突。若 \(c\ne0\)，除以 \(c\) 后恰为某个斜率的矩阵，亦与有限扩张结论冲突。因此群为直积，矩阵轨道维数为 3。

若 \(1<b\le R_*\)，标准矩阵 \(S\) 在 \(L_b\) 上，群包含于 \(g_1=C_{a_p}g_p C_{a_p}^{-1}\) 的图中。由单因子满射，群恰为该图。于是 \(X\) 的轨道维数为 \(C_{a_p}^{-1}C_a\) 的共轭类维数。相等斜率给出单位矩阵，维数 0。不同斜率给出非平凡幺幂矩阵，中心化子维数为 1，共轭类维数为 2。微分 Galois 对应将这些轨道维数转为表中的超越次数。
