# 有向取整后的分母乘误差

令 \(L_j=\operatorname{lcm}(1,\ldots,j)\)。可以只用两阶中心差分，构造两个有理数 \(j_r^-/q_r,j_r^+/q_r\) 及正整数 \(S_r\)，满足
\[
 0<\pm(j_r^\pm-q_r S_r\gamma)<1+e^{-r},\qquad
 \log q_r=2r\log r+O(r),\quad \log S_r=O(r).
\]
还可保证其来自绝对值和为 \(e^{O(r)}\) 的整数权重，中心均在 \([c r^2,C r^2]\) 内，全部对数消去。两侧乘分母后的误差和 \(j_r^+-j_r^-\) 为 1 或 2，且
\[
 \gamma\notin\mathbb Q
 \ \Longleftrightarrow\
 j_r^+-j_r^-=1\quad\text{无穷多次}.
\]
这里分母允许未约分。如能将任一侧严格压到 1 以下无穷多次，即可排除有理性。

## 可嵌套的尺度

取 \(k=2r+2,\ C_r=2L_{2r+1}\)，在[两阶实现](gamma_central_sharp_zh.md)中用 \(M=100 k^2\)。这时无需生成元估计，直接对所有奇素数 \(p\le k\) 作边修正，用小于 \(p\) 的全体正整数生成非零剩余类即可。因为 \(s\le k\)，仍有 \(2ks<M\)，支撑满足要求。可取
\[
 S_r=C_r\prod_{3\le p\le k}p\cdot 2^{k-1}
 \prod_{3\le p\le k}p^{\lfloor(k-1)/(p(p-1))\rfloor}
\]
其中两处乘积只取素数。取两种方向的有理项 \(A_r^\pm\)，满足
\[
 0<\pm(A_r^\pm-S_r\gamma)<e^{-2r\log r+B r}
\]
对某个常数 \(B>0\) 及充分大 \(r\) 成立。

取 \(d_r\) 为满足
\(\log L_{d_r}\le 2r\log r-(B+3)r\)
的最大正整数，置 \(q_r=L_{d_r}/L_{2r+1}\)。由素数定理 \(d_r\sim2r\log r\)，且上界与实际 \(\log L_{d_r}\) 的差最多为 \(\log(d_r+1)\)。于是
\[
 D_r=q_r S_r,\qquad D_r\mid D_{r+1},\qquad D_{r+1}/D_r=r^{O(1)} .
\]
最后一个估计对 \(L_{d_r}\) 由相邻上界之差为 \(O(\log r)\) 得到。小素数幂积只在 \(p(p-1)\) 整除 \(k\) 或 \(k+1\) 时提升，每个素数至多提升一次，这些素数之积整除 \(k(k+1)\)。

## 取整与实现

令 \(j_r^-=\lfloor q_r A_r^-\rfloor,\ j_r^+=\lceil q_r A_r^+\rceil\)。则开头的误差界成立。在[调和值投影](gamma_central_projection_zh.md)中取 \(a=M/2,\ T=6M\)，有 \(q_r\mid 2L_T/C_r\)。初始有理项在 \(C_r(2L_T)^{-1}\mathbb Z\) 中，故取整可由整数修正实现。因为 \(1/(C_r q_r b_a)=e^{O(r)}\)，修正后仍保留所述高度。

若 \(\gamma\) 有理，\(D_r\gamma\) 最终为整数，两侧误差都恰为 1。若间距最终都是 2，则中间整数 \(m_r=j_r^-+1\) 满足
\(|m_r-D_r\gamma|\le e^{-r}\)。因此整数 \(m_{r+1}-(D_{r+1}/D_r)m_r\) 最终为零，取极限即得有理性。

这里使用了一个充分大的固定常数 \(B\)，尚未优化它的有效数值。判断无穷次间距为 1 仍是未解的步骤。
