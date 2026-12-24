# 分母与阶乘的公因子

沿用[方向参数](gamma_hp_direction_zh.md)。研究草稿，需独立复核。令 \(F=n!\)，对任意非零整方向 \(\xi\) 满足 \(|\xi|_\infty\le F^{o(1)}\)，下面推导
\[
 \gcd(\xi Z(1),F^2)=F^{o(1)}.
\]

固定 \(r\ge3,\ q=r+1,\ D=q+r,\ m=\lfloor n/2\rfloor,\ m_0=\lfloor n/q\rfloor\)，令
\[
 L=\lfloor m_0+rm/q-\delta n\rfloor,\qquad 0<\delta<1/(3q^2).
\]
于是 \(L>m\)。暂把 \(\xi=(u,v)\) 视作变量。对 \(H=A+B\xi Z\)，取参数齐次次数 \(r,r-1\)，分别取 \(z\) 次数上限 \(m_0,m\)。要求 \(z^L\mid H\)，方程个数至多 \(qL\)，未知数 \(q(m_0+1)+r(m+1)\)。由同一阶乘卷积与抽屉原理，可取非零解，在 \(i!z^i\) 基下系数为 \(e^{O(n)}\) 以内的整数。

\(A\) 不为零，否则 \(B\) 被 \(z^L\) 整除。且 \(H(\beta)=A(\beta)\ne0\)，因为 \(\beta=(-\theta Q,Q)\)，消失将使 \(A\) 被本原线性式 \(\xi Z\) 整除，而后者的 \(z\) 次数为 \(n\)。

行递推为 \((\mathcal L A,\mathcal L B)\)，两块相互独立。由[方向参数的基本矩阵](gamma_hp_direction_zh.md)删去 \(C\) 块，取 \(H,B\) 两组配对，第一组 \(q\) 列的 Vandermonde 行列式仍非零。设轨道秩为 \(d\)，同文的满阶子式论证说明前 \(d\) 行每个非零满阶子式都被 \(z^{qL}\) 整除。若 \(d<D\)，按列的次数上限有
\[
 qL\le qm_0+rm-m_0+D(D-1)/2,
\]
这与 \(q\delta<1/q\) 矛盾。

因此前 \(D\) 行的行列式非零，且在 1 处的阶至多 \(q\delta n+O_r(1)\)。递推到 \(J=q\delta n+O_r(1)\) 就能在 1 处张成全空间。代入给定整方向，存在某行满足 \(A_j(1,\xi)\ne0\)。因两块独立，第一块只用到初始次数 \(m_0\)，故
\[
 |A_j(1,\xi)|\le m_0!e^{O(n)}n^{2J}|\xi|_\infty^r
 \le F^{1/q+2q\delta+o(1)}.
\]
同时 \(A_j+B_j\xi Z\) 的取值乘 \(D_1=\operatorname{lcm}(1,\ldots,n+m+1)^2\) 后被 \(L!\) 整除。于是
\[
 \gcd(\xi Z(1),L!)\mid D_1 A_j(1,\xi).
\]
因 \(2L\ge n\)，有 \(F\mid (L!)^2\binom{2L}{L}\)。逐素数比较即得
\[
 \gcd(\xi Z(1),F^2)\le 4^{2L}\gcd(\xi Z(1),L!)^4 .
\]
依次令 \(\delta\downarrow0,\ r\to\infty\) 即得结论。特别地，对满足条件的方向序列，\(\xi Z(1)\) 最终非零。

## 分母在实数处的大小

把 \(m_0\) 改为 \(n-1\)，保留 \(m=\lfloor n/2\rfloor\)。上述满秩证明仍成立，只需把缺列损失换为 \(\min(m_0,m)\)。取一条投影行满足 \(A_j+B_j\xi Z\) 在 1 处非零。乘 \(D_1\) 后其绝对值至少为 \(L!\)。由于 \(A_j\) 至多 \(F^{1+2q\delta+o(1)}\)，而 \(L!/D_1=F^{1+r/(2q)-\delta+o(1)}\)，取 \(\delta\) 充分小可吸收第一项。由 \(|B_j|\le F^{1/2+2q\delta+o(1)}\) 得
\[
 |\xi Z(1)|\ge F^{1-1/(2q)-(1+2q)\delta-o(1)} .
\]
令 \(\delta\downarrow0,\ r\to\infty\) 得 \(|\xi Z(1)|=F^{1+o(1)}\)。

[两套递推检验](verify_gamma_hp_affine.py)包括三组不等次数样本和四组仿射样本。全部通过了配对递推与整除性检验，取值秩依次为 \(7,9,11,11,21,26,44\)，都等于对应的行空间维数。有限计算未覆盖渐近论证。
