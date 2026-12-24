# 镜像坐标逆函数的正测度

令 \(b=e^{2\gamma}\)，\(m_n=[w^{n+1}]Z(w)\)，其中 \(Z\) 是[镜像坐标](gamma_quantum_mirror_zh.md)的复合逆。则存在支撑为整个 \([0,b]\) 的概率测度 \(\mu\) 使
\[
 Z(w)=\int_0^b\frac{w}{1-wt}\,d\mu(t),\qquad m_n=\int_0^b t^n d\mu(t).
\]
所有矩 \(m_n\) 都是有理数。

事实上由[逆支的延拓](gamma_quantum_mirror_critical_zh.md)，原点逆支在切去 \([1/b,\infty)\) 的平面上单值解析。\(W\) 在有定义的实点取实值，所以非实输入的 \(Z\) 不可能为实。由 \(Z'(0)=1\) 知它保持上半平面。对 \(-Z(1/z)\) 用 [Herglotz 表示及 Stieltjes 反演](https://www.math.purdue.edu/~eremenko/Pdf/lukic.pdf#page=200)，无穷远处的 \(-1/z+O(z^{-2})\) 给出总质量 1，实轴上区间之外的解析性和实值性给出支撑包含于 \([0,b]\)。

在 \(w>1/b\) 处，上侧的 \(Z\) 可沿路径延拓跨过实轴。其虚部不可能为零，否则由局部实逆，两侧的延拓在这一点附近相同，因而沿整个开射线相同。然而在 \(1/b\) 附近由[对数展开](gamma_quantum_mirror_critical_zh.md)的简单根版本，虚部不为零。因此在 \(0<t<b\) 有严格正的实解析密度
\[
 \mu'(t)=\pi^{-1}\Im Z(1/t+i0).
\]
在 \(b\) 处的对数平方增长排除原子，在 0 处也无原子，因为 \(W(-x)\) 从 0 单调下降到 \(-\infty\)（\(x\) 增大至 \(I(-x)\) 的首个正零点），故负实轴上 \(Z\) 有界。后一点也可用 \(I(-x)=J_0(2\sqrt x)\) 及 \(W'/W=1/(zI^2)\) 直接看出。

## 行列式的指数常数

置 \(D_n=\det(m_{i+j})_{0\le i,j<n}\)。由正密度知 \(D_n>0\)，且
\[
 \lim_{n\to\infty}\frac{\log D_n}{n^2}=2\gamma-\log4.
\]
用首一正交多项式的平方范数 \(h_j\) 有 \(D_n=\prod_{j<n}h_j\)。缩放 Chebyshev 多项式给出 \(h_j\le4(b/4)^{2j}\)。在 \([\epsilon,b-\epsilon]\) 上测度密度有正下界，故 \(h_j\) 至少为该常数乘区间长 \(l=b-2\epsilon\) 上首一 Legendre 多项式的平方范数 \(l^{2j+1}/((2j+1)\binom{2j}j^2)\)。取极限后令 \(\epsilon\downarrow0\) 得证。

特别地，若 \(\gamma\) 有理，正有理数 \(4^{n^2}D_n\) 的对数除以 \(n^2\) 将趋于有理数。这个结论本身不能推出矛盾。

## 素数幂阶的精确赋值

对 \(p\ge5,\ n=p^k,\ k\ge1\)，有
\[
 \frac{D_n}{m_n^{n-1}}\equiv(-1)^{(n-1)(n-2)/2}\pmod p,\qquad
 v_p(D_n)=(n-1)\left(\frac1{p-1}-\frac{3p-2}{p(p-1)}n\right).
\]
记 \(\lambda=(3p-2)/(p(p-1))\)。由[镜像半径计算](gamma_quantum_mirror_zh.md)，对 \(s>0\) 有 \(v_p(m_s)+s\lambda\ge1/(p-1)\)，且等号恰在 \(s=p^j,\ j\ge1\) 成立。确实 Lagrange 公式要求每个 \(g\) 因子均取第 \(p\) 项，且因子数的数位和为 1。第 0 项的赋值为零。

各排列项的总下标为 \(n(n-1)\)。达到最小加权赋值的排列必须固定 0，其余各对的下标和皆为正的 \(p\) 次幂，且至多 \(2n-2\)，故至多为 \(n\)。这些下标和的平均值恰为 \(n\)，于是只能取 \(i\mapsto n-i\ (i\ge1)\)。这给出上述同余。

同一论证适用于 \(a_{s+1}(q)\) 的行列式，只需 \(q\in\mathbb Z_p\)。所以这一列行列式在有限处取得相同赋值，与实端的三种行为相容。[核验程序](verify_gamma_quantum_mirror_pick.py)对 \(5\le p^k\le50,\ p\ge5\) 直接求有理行列式。
