# 多个极点及各阶调和系数的共同线性独立性

令 \(x_i\) 为不同非零代数数，\(m_i\) 为正整数，\(m=\sum_i m_i\)。把 \(F_i=\sum_{j\ge0}(1+u)_j x_i^j z^j\) 看成模 \(u^{m_i}\) 的级数。则 1 和所有 \([u^r]F_i(1),\ 0\le r<m_i\)，在一个包含这些参数的数域的所有充分大剩余特征的有限处，没有共同的非零数域线性关系。

## 同时消失

增补共轭点并把同轨道重数统一取最大值，只须处理共轭稳定情形。固定 \(0<\epsilon<1\)，取 \(N=mn+\lfloor\epsilon n\rfloor\)。寻找
\[
 Q=N!\sum_{j=0}^N b_j z^{N-j}/j!,\qquad
 P_i=(QF_i)_{\le N},\qquad QF_i-P_i=O(z^{N+n+1}).
\]
要求的是对 \(1\le l\le n\)，
\[
 \sum_{j=0}^N b_j x_i^j\binom{l+u+j}j=0\bmod u^{m_i}.
\]
这来自提取第 \(N+l\) 次项并除以 \(N!x_i^l(1+u)_l\)。可在每个共轭轨道选一点，用 \(\mathbb Q(x_i)\) 的有理基写出条件，合计 mn 条有理方程。清分母后整数系数高度至多 \(\exp(O(n))\)。因为乘 \(x_i\) 是固定有理矩阵，二项式展开的分母由[调和数逼近](gamma_cm_dickmanharmonicjet_zh.md)中的最小公倍数估计控制。比较盒内整数向量个数和像的数量，可取非零整数向量 b，大小至多 \(\exp(O_\epsilon(n))\)。具体取坐标从 0 到 \(\lfloor e^{Cn}\rfloor\)，令 C 足够大后两个向量同像，取差。

## 导数矩阵非退化

令 \(a_i=1/x_i,\ \partial=z^2d/dz\)。有
\(\partial F_i=(a_i-z(1+u))F_i-a_i\)。对向量 \(V=(Q,(P_i)_i)\) 逐次作用
\[
 \nabla V=(\partial Q,(\partial P_i-(a_i-z(1+u))P_i+a_iQ)_i).
\]
这里每块按 u 的系数展成 \(m_i\) 个坐标。则
\(\Delta=\det(V,\nabla V,\ldots,\nabla^m V)\ne0\)。

先把每块改为余项 \(E_i=P_i-QF_i\)，迭代变为 \(\partial-a_i+z(1+u)\)。再乘可逆因子 \(e^{a_i/z}z\exp(u\log z)\)，迭代变为普通 \(\partial\)。所以只需证明 Q 和各块
\([u^r]e^{a_i/z}z\exp(u\log z)E_i\)
在常数域上线性独立，行列式即为 Wronskian。每块的对数次数严格递增，因为 \([u^0]E_i\ne0\)，否则系数为 \(j!x_i^j\) 的零半径级数会是有理函数。各块的指数单项式不同。

为说明这里的形式常数域，取含参数的代数闭常数域 K。先在 \(K((z))(\ell)\) 中规定 \(\partial\ell=z\)，再对所有 \(a_i\) 的整数张成群取基 \(\alpha_j\)，添加独立变量 \(T_j\)，规定 \(\partial T_j=-\alpha_j T_j\)。前一个域的常数仍是 K，因为在 \(\ell=\infty\) 展开常数，最高次系数为常数，若最高次数非零，下一项要求 Laurent 级数的导数含非零留数。若最高次数为零先减去常数。该域也没有满足 \(\partial h=c h,\ 0\ne c\in K\) 的非零元，因为最高次系数的 z 赋值在 \(\partial\) 下严格上升。再按 T 逐层作 Laurent 展开，整数独立性使常数只能在零指数处出现。这样 Wronskian 判据适用，它也可由除以首函数后逐个求导归纳得到。
## 在 1 处取值

\(\deg\Delta\le(m+1)N+m(m+1)/2\)。改为余项坐标后每个后续列的每个余项仍有 \(N+n+1\) 阶零，故 \(\operatorname{ord}_0\Delta\ge m(N+n+1)\)。因此在 1 处的消失阶至多 \(\lfloor\epsilon n\rfloor+O_m(1)\)。逐次求导行列式可知，前 \(\epsilon n+O_m(1)\) 阶的 \(\nabla^jV(1)\) 张成全部空间。具体地，普通 \(\partial\) 作用到行列式，等于对各列分次作用 \(\nabla\) 的和再加上固定多项式乘行列式，由迹公式得到。且 \(\partial\) 在 1 不消失。

若存在所说的非零关系，取一个 j 使该关系的系数向量与 \(\nabla^j V(1)\) 配对非零。所有好有限处该代数数都含有因子
\[
 N!n!/L_{(2m+2)n}^{m},
\]
理由与[统一整除证明](gamma_cm_dickmanharmonicjet_zh.md)相同。余项每次迭代只乘整数下标或整系数，不损失整除性。取 z 为 1 时各 p 进余项均收敛。

乘以固定整数的 \(O(n)\) 次幂后得到非零代数整数，每个共轭绝对值至多 \(N!\exp(O_\epsilon(n))n^j\)。这是因为初始截断的高度由 \(N!\exp(O_\epsilon(n))\) 控制，每次迭代的多项式次数为 \(O(n)\)。取数域范数并开扩张次数次方根，下界为 \(N!n!\exp(-O(n))\)。因 \(j\le\epsilon n+O_m(1),\ \epsilon<1\)，矛盾。
[取值点秩的核验](verify_gamma_cm_dickmanmultijet.py) 对四种重数安排下的 20 组矩阵逐一核对，在这些小例子中均无需额外求导。
