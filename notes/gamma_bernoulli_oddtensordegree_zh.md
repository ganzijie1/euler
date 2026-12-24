# 有限张量阶需要排除的关系

设 \(V_d\) 为 \(\gamma\) 与奇素数对数总次数不超过 \(d\) 的单项式在有理数上的张成空间。令 \(d\ge1\)。在[统一二次界](gamma_bernoulli_oddtensor_zh.md)中只测 \(1,\ldots,d\) 阶，要求有理线性映射 \(\lambda:V_d\to\mathbb C\) 满足 \(\lambda(1)=0,\lambda(\gamma)=1\)。则这种映射存在，当且仅当
\[
 P(\gamma,(\log p)_p)=0,\quad \deg P\le d
 \ \Longrightarrow\ 
 (\partial_XP)(\gamma,(\log p)_p)=0
\]
对所有有理系数多项式成立，\(X\) 代表 \(\gamma\)。

确实，前文用到 \(1,\gamma,\log p\) 的恢复只需一次线性组合。故固定 \(x\in V_{d-1}\) 时可以使用一次变化，得到 \(\lambda(x\log p)=\lambda(x)\log p\)。固定 \(x\in V_{d-2}\) 时可以使用二次变化，得到
\[
 \lambda(x\gamma^2)=2\gamma\lambda(x\gamma)-\gamma^2\lambda(x).
\]
归纳得 \(\lambda(P)=\partial_XP\) 在实际点的值，反向用乘积求导。特别地，最低失效阶等于一个涉及 \(X\) 且对数系数在实值代入后仍为非常数的关系的最小总次数。若该最低次数关系的导数也为零，它的导数会给出次数更低的关系，或为数值上非零的常数，均矛盾。

## 一阶与两个互素集合

只用一阶时，存在性等价于 \(\gamma\) 不在 \(1,\log p\) 的有理线性张成空间。若把对数集合限制到两个不相交的非空素数集 \(S_1,S_2\)，有
\[
 \big(\mathbb Q+\operatorname{span}_{\mathbb Q}\{\log p:p\in S_1\}\big)
 \cap
 \big(\mathbb Q+\operatorname{span}_{\mathbb Q}\{\log p:p\in S_2\}\big)=\mathbb Q.
\]
这是由非零有理数指数的超越性和唯一分解得到的。因此至少有一组对数允许固定对数、移动 \(\gamma\) 的线性变化，等价于 \(\gamma\) 无理。这里只说两个子空间上的线性变化，并未将完整窗口的增长结论移植到稀疏素数集。
