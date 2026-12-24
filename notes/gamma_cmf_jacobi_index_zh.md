# 长区间 Jacobi 归约的分母

沿用[参数变换](gamma_cmf_jacobi_reduction_zh.md)，取 \(L=2d+s,\ s\ge0\)，令 \(b(t)=\sum_{j=0}^s b_j t^j\)。分母问题是计算使
\[
 \binom{x+d+j}d[t^j](t-1)^d b(t)\in\mathbb Z,\quad 0\le j\le d+s
\]
的有理向量模整数向量所成的有限群 \(G\)。

对 \(p^2>x+2d+s\) 的素数 \(p\)，置 \(d=qp+r,\ 0\le r<p\)。则 \(G[p]\) 的维数恰为
\[
 \#\{0\le j\le s+r-p:\ (x+j)\bmod p\ge p-r\}.
\]
此限制保证二项式只能在最低位进位。

在模 \(p\) 下写 \(T(t)=(t-1)^d p b(t)\)。因二项式只有最低位进位可使其被 \(p\) 整除，\(T\) 仅能支撑在 \((x+j)\bmod p\ge p-r\) 的位置。按这些剩余类分解
\[
 T(t)=\sum_{a} t^a T_a(t^p),\qquad 0\le a<p .
\]
若 \(r=0\)，允许集合为空。否则有 \(r\) 个允许的剩余类。取各多项式在 1 的展开，若其中最低阶为 \(h\)，那么 \(T\) 在 1 的消失阶在 \(ph\) 与 \(ph+r-1\) 之间，因为该阶的系数组合 \(\sum_a c_a t^a\) 在 1 的前 \(r\) 个 Taylor 系数矩阵是可逆的二项式 Vandermonde 矩阵。于是 \(T\) 被 \((t-1)^d\) 整除当且仅当各 \(T_a\) 均被 \((t-1)^{q+1}\) 整除。故一组基为
\[
 T=t^j(t^p-1)^{q+1},\qquad
 0\le j\le s+r-p,\quad(x+j)\bmod p\ge p-r .
\]
此时 \(p^2\) 不整除任一二项式，故 \(G\) 的整个 \(p\) 部分就是这一初等阿贝尔群。

## 全部素数幂的公式

令 \(C_j=\binom{x+d+j}d\)，取素数 \(p\) 和 \(a\ge1\)，记 \(w_j=\min(a,v_p(C_j))\)。则
\[
 \log_p|G[p^a]|=\sum_{j=0}^{d+s}w_j-
 \max_{\substack{S\subset\{0,\ldots,d+s\}\\|S|=d}}
 \left(\sum_{j\in S}w_j-\sum_{i<j\in S}v_p(j-i)+
 \sum_{i=0}^{d-1}v_p(i!)\right).
\]
因此用相邻 \(a\) 的差分可读出全部不变因子。

将 \(b\) 映到 \((t-1)^db(t)\) 的系数 \(y_j\) 模整数。首一性保证单射，像恰为所有满足
\[
 y_j\in p^{-w_j}\mathbb Z/\mathbb Z,\qquad
 \sum_j \binom ji y_j=0\bmod1\quad(0\le i<d)
\]
的向量。事实上若矩条件为整数，可减去整系数的 \(1,t-1,\ldots,(t-1)^{d-1}\) 线性组合使其严格为零，然后除以 \((t-1)^d\)。记 \(V_j=(\binom ji)_{0\le i<d}\)，矩映射的像大小是由 \(p^{-w_j}V_j\) 生成的格相对 \(\mathbb Z_p^d\) 的指数。前 \(d\) 个未缩放的列生成标准格，最大子式的最小赋值给出这个指数的负对数。用二项式 Vandermonde 行列式展开即得公式。

最大值可由逐层分余数类求出。把权重列表按下标模 \(p\) 分组。每组选了 \(m\) 个下标会多出 \(\binom m2\) 的代价，其余差的赋值在组内下标除去最低位后递归计算。单元素组的边际收益仅为该权重。每层对各子组已经递减的边际收益依次减去 \(0,1,2,\ldots\)，合并后降序排列，取前 \(d\) 项之和即是括号内前两项的最大值。因为子组边际收益仍递减，取前若干项时可保持每一子组也都取前缀。

[整数矩阵检验](verify_gamma_cmf_jacobi_index.py)在 468 组参数上用 Smith 标准形同时核对素数幂的递归公式和大素数的剩余类公式。

## 加长区间对分母的影响

无论 \(x\) 取多大，\(G\) 的指数都整除
\[
 L_{d,s}=\operatorname{lcm}_{0\le j\le s}\binom{d+j}j
 \quad\text{且}\quad L_{d,s}\mid\binom{d+s}s\operatorname{lcm}(1,\ldots,s).
\]
事实上取[变换公式](gamma_cmf_jacobi_reduction_zh.md)中 \(L_{d+j}(0)\)，得到
\[
 (-1)^d\binom{d+j}j\sum_{i=0}^s b_i\binom{x+d+i}j\in\mathbb Z.
\]
内层矩阵是连续整数点上的二项式 Vandermonde 矩阵，行列式为 1，所以第一处整除成立。对于第二处，逐素数用 Legendre 公式。对 \(p^h>s\)，在 \(0\le j\le s\) 中出现的进位必也在 \(j=s\) 时出现。其余进位数至多为 \(\lfloor\log_p s\rfloor\)。当 \(s=0\) 约定空最小公倍数为 1。

故当额外长度 \(s=o(d)\) 时，
\[
 \log\operatorname{exp}(G)\le O(s)+s\log(e(d+s)/s)=o(d).
\]
当 \(s=o(\sqrt d/\log d)\) 时，损失甚至为 \(o(\sqrt d)\)。这里只估计归约系数的公共分母，组合本身可能另有约分。
