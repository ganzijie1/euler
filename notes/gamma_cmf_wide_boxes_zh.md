# 两个参数同时移动时小分母有理数的计数

记 \(R(n,m)=P(1)/Q(1)\)，其中 \(P,Q\) 见[三阶系统](gamma_cmf_three_flag_zh.md)。设 \(N\le n\le 2N,\ 0.95n\log n\le m\le1.05n\log n\)，只保留
\[
 \log\operatorname{den} R(n,m)\le 0.1 n\log n
\]
的有理数。则当 \(N\) 充分大时，每个边长 \(N/100\) 的坐标方框中至多出现一个不同的有理数。因此整个区域中至多有 \(O(\log N)\) 个不同的有理数。

## 同一个三维空间中的两个投影

任取框中的两点 \((n_i,m_i)\)，令 \(a=\max n_i,\ b=\max m_i,\ T=a\log a\)。从参数 \((a,a,b)\) 分别向下转移到两点。对任意中间元组 \((h,k,l)\)，置
\[
 C=\begin{pmatrix}0&1&0\\0&0&1\\hkl&-hk-hl-kl&h+k+l-1\end{pmatrix}.
\]
下调参数 \(h\) 一次，整数矩阵为 \(hI-C\)。由[降参恒等式](gamma_cmf_primitive_zh.md)，它将两列 \(u,v+(H_h+H_k+H_l)u\) 同时送到新参数的相应两列乘 \(h\)。其余参数同理。中间三参数未必有两个最小值相等，所以导数列需要保留到第二小参数。端点则恰为 \(U,V\)。

取乘积首行 \(w_i\)，相应标量乘积 \(A_i\)。若 \(R_1\ne R_2\)，则 \(w_1,w_2\) 线性独立。记 \(Q_i=Q_{n_i,m_i}(1),g=\gcd(Q_1,Q_2)\)。非零行
\[
 (A_2Q_2/g)w_1-(A_1Q_1/g)w_2
\]
湮灭 \(U_{a,b}(1)\)。用 \(\operatorname{diag}(1,b,b^2)\) 作换基，各步矩阵元素为 \(O(b)\)。两条路径总长度为
\(d=2|n_1-n_2|+|m_1-m_2|\le0.03a\)。
由 \(\log Q_i\le T+o(T)\) 及[整数关系下界](gamma_cmf_wide_pair_zh.md)，
\[
 \log g\le T/2+d\log a+o(T)\le0.53T+o(T).
\]

另一方面，写 \(q_i=\operatorname{den}R_i\)。由[调和项的素因子](gamma_cmf_wide_den_zh.md)可知
\[
 \log g\ge\min(m_1,m_2)-\log(q_1q_2)-o(T)
 \ge (0.95\cdot0.99-0.2)T-o(T).
\]
两者矛盾。按方框覆盖即得计数。这个论证允许不同参数给出同一个值，故不直接限制同值参数的重数。
