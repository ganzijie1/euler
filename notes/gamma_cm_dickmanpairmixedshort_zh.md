# 整矩格中同时很小的多项式

设 \(m_1<\cdots<m_r\)，\(C_r\) 如[体积公式](gamma_cm_dickmanpairmixedmultimoment_zh.md)。取非零有理多项式 q，次数不超过 N，所有 \(M_{m,l}(q)\) 为整数。写
\[
 p_m=[q\widehat F_m]_{\ge0},\quad
 H(q)=\max\{\|q\|_\infty,\|p_{m_i}\|_\infty:1\le i\le r\}
\]
为各普通系数中最大的绝对值，记 \(H_N\) 为最小值。定义
\[
 B_{r+1}=0,\qquad B_i=\frac1{4m_i(1-m_i B_{i+1})}\quad(i=r,\ldots,1).
\]
则
\[
 C_r-B_1-o(1)\le\frac{-\log H_N}{N\log N}
 \le \frac{2C_r}{r+1}+o(1).
\]

## 分母给出的限制

取[比较算子](gamma_cm_dickmanpairmixedcollision_zh.md) \(\mathcal D\) 同时作用在全部组，以 0 至 r 次迭代行构成行列式 W。通过把各列变为 \(\theta^j A_m\)，可知 W 非零，理由是 \(q,A_{m_1},\ldots,A_{m_r}\) 在无穷远有互不相同的指数增长率，且形式余项均非零。

在无穷远将各 p 列减去 q 列乘对应 \(\widehat F_m\)。每个余项是整系数形式 Laurent 级数，迭代 \(\theta-m(1+x^m)\) 仍保留整性。故 W 的分母只来自第一列，整除[最大不变因子](gamma_cm_dickmanpairmixedsmith_zh.md) \(D_N\)。而普通系数绝对值至多 \(N^{O(1)} H(q)^{r+1}\)。比较即得右边不等式。

## 体积给出的构造

将 q 的普通系数向量映至 q 和全部 p 的普通系数向量，实矩阵记为 L。任一满阶子式绝对值的对数至多 \(B_1 N^2\log N+O(N^2)\)。为证明此点，考虑行列式展开的一项，记 \(t_i\) 为来自第 i 组 p 的行占比，\(s_i=\sum_{j\le i}t_j\)。第 i 组第 l 行第 j 列的非零元素绝对值为 \(((j-l)/m_i)!\)。把最大的 j 分给最小的 m，各自用最小的 l，下标差总贡献的二次系数至多
\[
 \sum_i \frac{t_i(1-s_i)}{m_i}.
\]
未分配的行属于 q 本身的单位阵。按组从后往前取最大值，正是
\(\max_{0\le z\le1} z(1-z)/m_i+(1-z)^2B_{i+1}=B_i\)，这里最大值对整个和取，且 \(B_i<1/(2m_i)\)。

由 Cauchy–Binet 公式，L 的体积伸缩因子对数有相同上界。初始整数矩格的余体积为 \(1/I_N\)。因此在像空间用欧氏球和 Minkowski 凸体定理，得到所需的非零向量。球体积的开方或维数次根损失对上述主项无影响。
## 单组情形

若只有一个 m，右边的 \(1/m\) 即为确切主项。取 \(b=\lfloor N/m\rfloor\)，
\[
 q=P_b(x^m)/(b!(b+1)!)
\]
其中 \(P_b\) 为[矩正交基](gamma_cm_dickmanpairmixedmoment_zh.md)。由正交性全部矩都是整数。q 的 \(mi\) 次系数为 \(\binom bi/(b!(i+1)!)\)，与形式级数相乘后的非负次系数也至多 \(2^b/b!\)，因为卷积阶乘不超过 \(i!\)。由此达到上界主项。

