# 所有素数方向同时收敛仍有反例

令 \(\nabla=(\delta_r)_{r\ {\rm prime}}\) 为[有限对数矩](gamma_cm_dickmandiscretejet_zh.md)的形式梯度。设 \(w_r=1/(r-1)\)。对所有固定 \(s>1\)，在 \(\ell^s\) 中同时有
\[
 Y_N\to\gamma,\quad \nabla Y_N\to-w,\qquad
 Z_N\to0,\quad \nabla Z_N\to-w,
\]
其中
\[
 Z_N=\frac{\log((N^2)!)}{N^2}-2\frac{\log(N!)}N-1.
\]

对于第一列，前文中 \(\Delta F(X)\) 和 \(D(1/X)\) 在正轴有界，故两项素数幂和按绝对值至多 \(C(1+\log r)/(r-1)\)，仍属于每个 \(\ell^s,\ s>1\)。两项固定素数方向单独处理。剩下的端点项梯度范数至多
\(O((\log N)^2/N)\)，由 \(\sum_r v_r(N)\le\log N/\log2\) 可得。故逐坐标极限亦在指定范数中成立。

对第二列，以 \(A_N=\log(N!)/N\) 记，Stirling 公式给出
\(A_N=\log N-1+O((\log N)/N)\)。而
\[
 0\le \delta_r A_N=\frac1N\sum_{j\ge1}\lfloor N/r^j\rfloor\le w_r,
 \qquad\delta_r A_N\to w_r.
\]
故第二列的两项极限成立。

它也排除一种更强的传递方式。对任意有限支撑的复向量 t，把每个 \(\log r\) 替换为 \(\log r+t_r\)。则变换后的 \(Z_N\) 在任意固定有限维紧集上一致趋于 \(-\sum_r w_r t_r\)。因此即使有局部一致的解析延拓，变换后的极限也不由原数值独自决定。对任意希望把 \(Y_N\) 的梯度传给 \(\gamma\) 的论证，需要额外识别两类表达式的算术差异。
