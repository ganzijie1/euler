# 有限次数下小范数整数张量的二维约化

采用[整数投影](gamma_moment_projection_zh.md)。令 \(V_n\) 为次数至多 \(2n\) 的偶多项式，格 \(\mathcal L_n\) 由 \(1,f_1,\ldots,f_n\) 生成，定义
\[
 \pi(P)=(b,a),\qquad P=b+\sum u_k f_k,\quad a=-2b-\sum u_k.
\]
记 \(W_n=\ker\pi,\ \Gamma_n=W_n\cap\mathcal L_n\)。对固定 \(d\ge1\)，存在常数 \(c_d>0\)，使充分大 \(n\) 时所有在 \(\mathcal L_n^d\) 上取整数的实多线性形式 \(B\)，只要
\(\|B\|_{\rm op}< c_d(\log n)^{5/2}\)，就必写成
\[
 B(P_1,\ldots,P_d)=T(\pi P_1,\ldots,\pi P_d)
\]
其中 \(T\) 为二维整系数张量。

## 短生成元

[逐个修正](gamma_moment_projection_zh.md)适用于 \(W_n\) 内的每个实向量，故 \(\Gamma_n\) 在 \(W_n\) 中的覆盖半径至多 \(R=C(\log n)^{-5/2}\)。半径 \(3R\) 的格向量生成整格，因为可将从 0 到任一格向量的线段分成长度至多 \(R\) 的小段，每个分点取最近格点，各相邻差长至多 \(3R\)。补入 \(1,f_1\) 后生成 \(\mathcal L_n\)，因这两个像形成 \(\mathbb Z^2\) 的基。全体生成元的范数有绝对上界 \(M\)。

若一个输入取短生成元，其余取任意生成元，则整数值的绝对值至多 \(3R M^{d-1}\|B\|_{\rm op}<1\)，故为零。多线性给出结论。反过来从二维张量提升后，算子范数恰等于在二维商范数 \(E_n(b,a)\) 下的算子范数，因为任意二维向量有等范数的正交提升。

## 两个后果

第一，对充分大 \(n\)，对偶格最短向量平方精确等于
\[
 \min_{(u,v)\in\mathbb Z^2\setminus\{0\}}
 \left(\frac{(u+v a_n)^2}{\lambda_n}+\frac{v^2}{H_n}\right),
 \quad E_n(b,a)^2=\lambda_n b^2+H_n(a-a_nb)^2 .
\]
这里 \(H_n\) 是二次型系数。因为单取 \(u=1,v=0\) 已给出 \(O(\sqrt{\log n})\) 的范数，远低于约化阈值。[中心偏移](gamma_moment_bias_zh.md)给出 \(a_n=\gamma+O(1/\log n)\)，且 \(H_n\to 1/C_\mu\)。若 \(\gamma=p/q\) 已约分，最短向量平方趋于 \(q^2C_\mu\)。若无理，则该平方趋于无穷。

第二，任一范数 \(o((\log n)^{5/2})\) 的整数交替三线性形式最终为零，因为二维空间的三次外幂为零。非零整数交替二线性形式的最小范数则为 \(1/\sqrt{\lambda_n H_n}\)，来自 \(\pi P_1,\pi P_2\) 的行列式。
