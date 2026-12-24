# 整数矩的连续多线性形式能检测什么

用[有理二次型](gamma_moment_hilbert_zh.md)中的实 Hilbert 空间 \(\mathcal H\)，记 \(I(F)=\int F\,d\mu\)，令
\[
 \Lambda_K=\sum_{k\ge K}\mathbb Z f_k\qquad (K\ge1).
\]
连续 \(d\) 重线性形式 \(B\) 若在 \(\Lambda_K^d\) 上只取整数值，则必为
\[
 B(F_1,\ldots,F_d)=c\prod_{j=1}^d I(F_j),\qquad c\in\mathbb Z .
\]
以下只使用实函数空间，不涉及指数周期的算术轨道保持定理。

## 证明

先证明 \(\overline{\Lambda_K}=I^{-1}(\mathbb Z)\)。由[差分估计](gamma_moment_hilbert_zh.md)，\(\sum\|\Delta^6 f_k\|_{\mathcal H}<\infty\)。若连续线性泛函消去从某处开始的六阶差分，则其在 \(f_k\) 上的值最终为次数不超过 5 的多项式，而增长至多为 \(O(k^{3/4})\)，只能是常数。减去对应倍数的 \(I\) 后消去所有充分高阶偶幂。用余弦变换，其变换为多项式且在实轴上趋零，所以泛函为零。故任意尾段的差分实张成空间稠密于 \(\ker I\)。按[逐项取整](gamma_moment_rounding_zh.md)，在足够靠后的尾段取整代价任意小，等式得证。

固定除一个变量外的其余格点变量。得到的连续线性泛函在 \(\ker I\) 上取整数，只能为零。由格点的实张成空间稠密，其他变量允许任取。逐个变量使用即得结论，其中 \(c=B(f_K,\ldots,f_K)\)。

## 加入常数

若在 \((\Lambda_K+\mathbb Z\,1)^d\) 上也要求取整数，则还需
\(c(2+\gamma)^j\in\mathbb Z,\ 1\le j\le d\)。
于是若 \(\gamma=p/q\) 已约分，恰好允许 \(q^d\mid c\)。若 \(\gamma\) 无理，则只有零形式。对 Hilbert 张量积上的连续线性泛函同样成立，因为纯张量的张成空间稠密。

若只要求对角取值 \(B(F,\ldots,F)\) 为整数，先对称化。由极化恒等式，\(d!B\) 在混合格点上取整数，因此仍由积分的乘积给出。代入 \(f_K\) 恢复 \(c\in\mathbb Z\)，代入 1 即得 \(q^d\mid c\)（有理情形）。若 \(\gamma\) 无理，代入 \(1+l f_K\) 并取 \(d-1\) 次有限差分，可得 \(d!c(2+\gamma)\) 为整数，故 \(c=0\)。
