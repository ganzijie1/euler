# 截断 Ein 的多阶联合取值格

固定 \(d\ge1,\ L\ge d\)。令 \(D=\operatorname{lcm}(1,\ldots,L)\)，并置
\[
 E_k(X)=\sum_{j=1}^L\frac{(-1)^{j-1}X^j}{j!j^k},\quad
 V(X)=(E_1(X),\ldots,E_d(X)).
\]
记 \(\Lambda=\sum_{n=1}^L\mathbb Z V(n)\)。有正整数 \(C=e^{O_d(L)}\) 使
\[
 \frac C{L!}\mathbb Z^d\subset\Lambda\subset\frac1{L! D^d}\mathbb Z^d .
\]
任意在 \([-1,1]^d\) 内的格点，都可由总变差 \(e^{O_d(L)}\) 的整数权重实现，要求质量为 1，前 \(d\) 阶对数矩逐个素数单项式为零，最大节点为 \(p^{d+1}\)，其中 \(p\) 是不超过 \(L+1\) 的最大素数。

## 对偶格的分母限制

右侧包含关系直接成立。取 \(u\in\Lambda^*\)，多项式 \(G=u\cdot V\) 在所有整数点取整数值，因为在 \(0,\ldots,L\) 上如此。记 \(\theta=X\partial,\ \partial=d/dX,\ P(t)=\sum u_k t^{d-k}\)。则
\[
 Z=(1+\partial)^d\theta^dG
\]
只含常数及 \(L-d+1,\ldots,L\) 次项。事实上 \(\theta^dG\) 是 \(P(\theta)(1-e^{-X})\) 的 \(L\) 次截断，而 \(P(\theta)e^{-X}\) 为次数小于 \(d\) 的多项式乘 \(e^{-X}\)，被 \((1+\partial)^d\) 消去。
令 \(z_j=[X^j]Z\)。[差分公式](gamma_log_ein_grid_zh.md)给出 \(D^{3d}(\theta^i Z)(1)\in\mathbb Z\) 对 \(0\le i\le d\) 成立。令 \(V_0\) 为节点 \(0,L-d+1,\ldots,L\) 的 Vandermonde 行列式绝对值，则 \(D^{3d} V_0 z_j\) 全为整数。对 \(L-d+1\le j\le L\)，由截断遗漏项给出
\[
 j!\,z_j=\sum_{i=L+1-j}^d\binom di(-1)^{j+i}P(j+i).
\]
依次取 \(j=L-d+1,\ldots,L\)，三角解出 \(P(L+1),\ldots,P(L+d)\)。每一步对角为 \(\pm1\)。所以 \(D^{3d}V_0 P(L+i)\) 均为 \((L-d+1)!\) 的倍数。用这 \(d\) 个点插值，记对应的 Vandermonde 行列式绝对值为 \(V_1\)。得到
\[
 C u\in L!\mathbb Z^d,\qquad
 C=D^{3d} V_0 V_1\, L!/(L-d+1)! .
\]
\(V(n)\) 张成满秩由幂基上 \(1/j^k\) 的 Vandermonde 矩阵得到。取对偶即得左侧包含。
## 在指数高度内逐阶实现

记 \(b_j=\Delta^j V(0)\)，则 \(\Lambda=\sum_{j=1}^L\mathbb Z b_j\)，由二项式反演可知。算子
\[
 \mathcal A=D^{3d+1}\theta\left(\prod_{i=L-d+1}^L(\theta-i)\right)
 (1+\partial)^d\theta^d
\]
消去 \(V\) 的每个分量。它在二项式基上为整数上三角矩阵，因所用导数总次数至多 \(3d+1\)。对 \(1\le j\le L-d\) 对角元
\(m_j=D^{3d+1}j^{d+1}\prod_{i=L-d+1}^L(j-i)\)
非零，绝对值至多 \(e^{O_d(L)}\)。故 \(m_j b_j\) 是后续各列的整数组合。

将任意目标格点写成 \(b_j\) 的整数和，逐次把前 \(L-d\) 个系数模 \(|m_j|\) 约简。因 \(|b_j|_\infty\le 2^L e^L\)，余下的目标为 \(e^{O_d(L)}\) 以内。末 \(d\) 个 \(b_j\) 构成的方阵可逆，逆矩阵高度也在 \(e^{O_d(L)}\) 以内。事实上它在 \(1/i^k,\ L-d+1\le i\le L\) 构成的可逆矩阵左侧乘以三角阵
\[
 (-1)^{i-1}\Delta^j X^i|_{X=0}/i!.
\]
后者对角为 \(\pm1\)，各项绝对值至多 \(2^L e^L\)。前者为固定阶倒数节点的 Vandermonde 型矩阵，逆矩阵各项至多为 \(L^{O_d(1)}\)。所以末 \(d\) 个整数系数同样满足所需界。最后把这些系数当作二项式矩，应用[高阶网格的满射与高度界](gamma_ein_tensor_grid_zh.md)即可。
## 所有固定有理向量都能最终精确达到

对固定 \(d\) 和充分大的 \(L\)，有
\[
 \frac{1}{B}\mathbb Z^d\subset\Lambda,\qquad
 B\mid L!,\qquad \log B\ge\log L!-O_d(L).
\]
还可令每个固定正整数最终整除 \(B\)。

先看 \(p\le \sqrt L\) 的素数。由上面的对偶界，对 \(u\in\Lambda^*\)，有
\(v_p(u_i)\ge v_p(L!)-v_p(C)\)，且 \(v_p(C)=O_d(\log L/\log p)\)，故此下界对充分大的 \(L\) 一致非负，对固定 \(p\) 趋于无穷。对 \(p>\sqrt L\)，有 \(v_p(C)=O_d(1)\)，因此只须另行处理 \(m=\lfloor L/p\rfloor\) 有界的素数。\(p>L\) 时 \(p\nmid C\)，因为 \(V_1\) 只含固定的小素因子。

令 \(1\le m\le c_d\)，写 \(L=mp+r\)。取 \(u\ne0,\ h=\min_i v_p(u_i)\)，记 \(w=p^{-h}u,\ G=w\cdot V\)，则 \(w\) 模 \(p\) 非零。多项式 \(G\) 的第 \(j\) 项系数为
\[
 (-1)^{j-1}\frac{P(j)}{j^d j!},\qquad P(t)=\sum w_i t^{d-i}.
\]
在模 \(p\) 的单位剩余类中，分别提升到 \(p\) 进的 \(p-1\) 次单位根。由整数值性质与连续性，\(p^h G\) 在这些根上的值均为 \(p\) 进整数，故按 \(j\bmod(p-1)\) 分组，每个系数和乘 \(p^h\) 后都为 \(p\) 进整数。这是有限 Fourier 反演，分母 \(p-1\) 为单位。
若 \(r\ge d\)，在 \(j=mp+i,\ 1\le i\le d\) 中取一项使 \(P(i)\) 为单位。它在所在组中赋值为 \(-m\)，同组不存在 \(p\) 的倍数（这些倍数的余数只可能是 \(1,\ldots,m\)），同组其余项的赋值至少为 \(-m+1\)。因此 \(h\ge m\)。

若 \(r<d\)，改取 \(j=(m-1)p+i,\ 2d+1\le i\le 3d\)，同样取 \(P(i)\) 为单位的一项。这一组避开全部 \(p\) 倍数和最后一段 \(mp,\ldots,mp+r\)。所以 \(h\ge m-1\ge0\)。以上均用 \(p>m+3d+1\)。

得到全部素数处的非负下界后，可取 \(B=L!/\gcd(C,L!)\)。对偶给出所述包含。于是任意给定有理向量都在充分大的每个格中。

[精确格计算](verify_gamma_ein_jet_lattice.py)检查 \(1\le d\le5,\ d\le L\le40\) 的 190 组第一包含关系和逐阶约简条件。




