# 相邻截断的固定整数线性组合

用[截断比](gamma_floor_ein_project_ratio_zh.md)的 \(S_L,D_j\)，令 \(A_L=\sum_{j\le L}D_jm^j/j!\)。取固定的非零整数多项式 \(P(X)=\sum_{i=0}^b c_iX^i\)，\(P(1)\ne0\)，定义
\[
 R_L(P)=\frac{\sum_i c_i A_{L+i}}{\sum_i c_i S_{L+i}},\qquad m=2^k .
\]
若 \(L/m\to e\)，则其既约分母满足 \(\log q\ge(1/2-o(1))L\log L\)。当系数非负时，在 \(k\le K\) 的范围内，存在任意 \(L\) 满足 \(|R_L(P)-\gamma|\le e^{-2m}\) 的 \(k\) 至多为 \(O_P((\log K)^5)\)。

## 分母

当 \(L/m\to e\) 时，\(S_{L+i}=e^m(1+o(1))\) 对有限的 \(i\) 一致，故组合后的分母与 \(P(1)e^m\) 等价。分子绝对值至多 \(O_P(e^m\log m)\)。2 进处的分母等于 \(P(1)e^m\) 加上 2 进绝对值至多 \(\exp(-(1+o(1))L\log L)\) 的尾项，故赋值固定。两个截断式在该处的尾项估计均保持，[截断比的临界证明](gamma_floor_ein_project_ratio_zh.md)便给出结论。若 \(c_i\ge0\)，此论证对 \(\log m/\log L\to1\) 都适用，因为实数处可用正权平均控制比值。

## 抵消

若 \(c_i\ge0\)，在 \(L<m-10k-b\) 时各个部分和 \(\sum_{j\le L+i}(D_j-\gamma)m^j/j!\) 均为负且绝对值有常数下界。中心条带延伸 \(b\) 项仍然适用[中心区域估计](gamma_floor_ein_project_finite_zh.md)。此后各个尾和都严格递减。于是只需在 \(J=L+1=em+O(k)\) 处比较正尾与目标值。

设 \(u=J-em\)，用[四点行列式证明](gamma_floor_ein_project_sparse_zh.md)的展开得到
\[
 \sum_i c_i T_{J+i}=
 \frac{e^{-u}P(e^{-1})}{\sqrt{2\pi e m}(1-e^{-1})}
 \left(1-\frac{u^2}{2em}+O_P(k/m)\right).
\]
抵消时此量为 \(P(1)(1+k/2)(1+O(1/m))/m\)。因此原来的定位常数需要加上 \(\log(P(e^{-1})/P(1))\)，但下一项的主系数不变。四点行列式消去常数，原计数结论保持。

对有负系数的情形，该局部展开与计数仍适用于 \(|J-em|\le 2\log m\)。若 \(P(e^{-1})/P(1)<0\)，局部不可能抵消。由于 \(e\) 超越，比值不为零。离开这一区间时，若 \(P\) 在 \((1/e,1)\) 内有根，主尾项可能在其他位置抵消，以上单调性证明不再适用。
