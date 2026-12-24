# 任意正指数节省下调和数例外层的对数计数

以 [OpenAI 整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 给出的 \(\log 2\) 无理性指数 2 为前提。固定 \(A,\delta>0\)。对任意实数 \(\xi\)，有
\[
 \#\{1\le m\le X:\exists\,1\le d\le 2^{Am},
 \ d\,\|d(H_{2^m}+\xi)\|\le2^{-\delta m}\}
 \ll_{A,\delta}\log(2X).
\]
常数与 \(\xi\) 无关。此处无需关于 \(\gamma\) 的算术假设。[两层比较](gamma_kummer_harmonic_zh.md)中的条件 \(\delta>2A\) 因此可以去掉。

## 选出近邻层

若有某个固定 \(c>0\) 和固定层数上界，使每个充分大的区间 \([m,(1+c)m]\) 对任意公共平移只有有界个例外，几何分段即可。反设不存在这样的常数。则对于后文指定的任意固定 \(k\)，可取趋于无穷的 \(m\) 和同一平移下的 \(k\) 个例外层
\(m+h_i\)，其中 \(0\le h_i\le H=o(m)\) 且下标互异。平移可随组变化。写 \(M=2^m\)，取相应分母 \(d_i\) 和最近整数 \(v_i\)。令 \(\eta=\min(\delta/10,1/10)\)。将 \(\log_M d_i\) 按宽度 \(\eta\) 分组，最初多取固定倍数的层即可保证选出的 \(k\) 项满足
\[
 M^a\le d_i\le M^{a+\eta},\quad 0\le a\le A+1,\qquad
 |d_i(H_{M2^{h_i}}+\xi)-v_i|\le M^{-a-\delta}.
\]

## 构造小整数权重

取 \(J>2A+6\)，\(t\) 为充分大的固定整数，令
\[
 k=(t+1)(Jt+1),\qquad b=2Jt+1.
\]
可使 \(k\eta>b(A+2+2\eta)\)。用抽屉原理取非零整向量 \((\lambda_i)\)，满足 \(|\lambda_i|\le M^\eta\) 和
\[
 \sum_i\lambda_i d_i 2^{-rh_i}=0\qquad(0\le r\le2Jt).
\]
确实，把每行乘以 \(2^{rH}=M^{o(1)}\)，对 \([0,\lfloor M^\eta\rfloor]^k\) 中的整数点，每个输出坐标只有 \(O(M^{a+2\eta+o(1)})\) 种可能。取相同输出之差即可。

## 逐行得到更多矩

记 \(S_{\ell,r}=\sum_i\lambda_i d_i h_i^\ell 2^{-rh_i}\)，约定 \(0^0=1\)。我们证明
\[
 S_{\ell,r}=0\quad(0\le\ell\le t,\quad 0\le r\le(2t-\ell)J).
\]
第零行已知。设第 \(\ell\) 行成立，取 \(r\le(2t-\ell-1)J\)。利用
\[
 H_{M2^{h_i}}+\xi=\gamma+\xi+m\log2+h_i\log2+
 \sum_{j=1}^J c_j M^{-j}2^{-jh_i}+O_J(M^{-J-1})
\]
并将每个逼近式乘以 \(\lambda_i h_i^\ell 2^{r(H-h_i)}\) 后求和。公共项与前 \(J\) 个修正项因第 \(\ell\) 行全部消去。留下整数
\(U=2^{rH}S_{\ell+1,r}\)，满足
\[
 |U|\le M^{a+2\eta+o(1)},\qquad
 \|U\log2\|\le M^{-a-\delta+\eta+o(1)}
 +M^{a+2\eta-J-1+o(1)} .
\]
因而 \(|U|\|U\log2\|\) 至多为 \(M\) 的固定负次幂。非零有界 \(U\) 由无理性排除，非零无界 \(U\) 由无理性指数 2 排除。故第 \(\ell+1\) 行成立。

## 最后得到满秩

取其中 \(0\le\ell\le t,\ 0\le r\le Jt\) 的矩形部分，共 \(k\) 个函数 \(y^\ell 2^{-ry}\)。它们在 \(k\) 个不同实数上的取值矩阵可逆。事实上，若 \(\sum_r P_r(y)2^{-ry}\) 有 \(k\) 个不同实零点，且 \(\deg P_r\le t\)，先除去最低频率的指数因子，再求导 \(t+1\) 次。由 Rolle 定理至少保留 \(k-t-1\) 个不同零点。最低频率项消失，其余非零多项式不变次数。对频率数归纳即矛盾。故全部 \(\lambda_i d_i=0\)，与构造冲突。

[整矩阵检验](../check_gamma_kummer_triangle.py)在清除二次幂分母后，核对了 36 组连续或离散层数的满秩结论。

## 对数阶可以达到

对任意 \(A,\delta>0\)，取整数 \(B>2+\delta/A\)，指定 \(m_j=m_0B^j\) 及 \(d_j=\lfloor 2^{Am_j}\rfloor\)。第 \(j\) 层所有满足条件的平移包含等距区间族
\[
 \left|\xi-\left(\frac{v}{d_j}-H_{2^{m_j}}\right)\right|
 \le 2^{-\delta m_j}/d_j^2,\quad v\in\mathbb Z .
\]
下一层的中心间距至多 \(2\cdot2^{-ABm_j}\)，远小于本层区间的半径。取充分大的 \(m_0\)，每个区间都包含至少两个互不相交的下一层完整区间。选取嵌套闭区间即得不可数多个固定平移，它们的例外层数均至少为 \(\log X/\log B-O(1)\)。因此对任意平移的一致上界在量级上已经最佳。

特别地，由[单层逼近限制](gamma_kummer_harmonic_zh.md)的多项式因子论证，这些平移都满足 \(\gamma+\xi\notin K\)。这并未证明 \(\xi=0\) 具有此性质。
