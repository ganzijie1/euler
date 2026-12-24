# 共同值的分母与无理性判据

考察整数多项式 \(P=\sum_{j=1}^N w_jx^j\)，固定非零质量 B，对数和为零，\(E=\|P\|\le N^A\)。令
\[
 Z_q=(1-1/q)^2 V_q(P)
 =2T(F_qP)-T(F_{q^2}P)-(2/q-1/q^2)T(P).
\]
设 X 趋于无穷，\(\log N=O(\log X)\)，且对所有 \(X\le q\le2X\) 的素数，\(Z_q\) 都是同一个有理数 Z。则
\[
 |Z-B\gamma|\le\exp(-(2+o(1))X),\qquad
 \log\operatorname{den}(Z)\ge(1-o(1))X.
\]
若能对某个固定 \(\epsilon>0\) 在无穷多个 X 上同时实现
\(\log\operatorname{den}(Z)\le(2-\epsilon)X\)，则 \(\gamma\) 无理。

## 实端

沿用[实数外推](gamma_cm_harmonicextrapolate_zh.md)，将 H 替换为
\[
 H(u)=f(1)-2f(u)+f(u^2)-(1-u)^2T(P)+Z .
\]
仍在所有 \(1/q\) 取零，且 \(H(0)=Z-B\gamma\)。仅改动次数至多为二的部分，原证明中高阶导数估计、最小下标抽取和偶次外推都适用。由 \(n\sim X/\log X,\ \log N=O(\log X)\) 得所列上界。

## 局部端

对 \(q\ge5\)，记 \(h_q=H_{q-1}\)。令
\(A_q(t)=\sum_{r=1}^{q-1}(qt+r)^{-1}\)。展开到二次，使用 \(\sum r^{-3}\equiv0\bmod q\) 得
\[
 A_q(t)\equiv h_q-qt\sum_{r=1}^{q-1}r^{-2}\pmod{q^3}.
\]
由 \(A_q(-1)=-h_q\) 及 \(\sum r^{-2}\equiv0\bmod q\)，得到 \(q^2\mid h_q\) 和 \(A_q(t)\equiv(2t+1)h_q\bmod q^3\)。所以
\[
 L_q(P)\equiv h_q M_2\bmod q^3,\qquad M_2=\sum_j w_j j^2.
\]
对 \(F_qP\) 对应的二阶矩多出 \(q^2\)。代入
\(Z_q=(2-1/q)L_q(P)-L_q(F_qP)\) 得
\[
 Z_q\equiv -(h_q/q)M_2\bmod q^2.
\]
特别地，Z 的分子被区间内所有素数整除。因实端极限非零有限，素数定理给出分母下界。若 \(M_2=0\)，下界提高到 \((2-o(1))X\)，就超出了判据要求的小分母范围。

若 \(B\gamma\) 有理，则因分子整除性，Z 最终不同于 \(B\gamma\)。故
\[
 |Z-B\gamma|\ge 1/(\operatorname{den}(B\gamma)\operatorname{den}(Z)).
\]
这与判据中额外要求的分母上界冲突。

## 后续限制

[实数障碍](gamma_cm_harmonicbarrier_zh.md)已排除上述多项式增长条件下的无限族。这里的充分条件无法据此证明无理性。
