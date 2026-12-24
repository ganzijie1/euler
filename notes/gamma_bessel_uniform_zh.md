# 四矩同时逼近的临界分母

取 \(P=P_n\)，\(B_n\) 为[四矩列](gamma_bessel_moment_zh.md)。设 \(y\) 无理，固定 \(\beta\ge4/3\)。借助[投影格估计](gamma_bessel_projection_zh.md)，有
\[
 \liminf_n\frac{-\log\min_{1\le b\le P^\beta}
       \|byB_n\|_{\mathbb Z}}{\log P}=\beta-1.
\]
上式中的 \(b\) 均为整数。特别在临界值 \(4/3\)，指数为 \(1/3\)，正好等于四维 Dirichlet 逼近所保证的指数。

由一维 Dirichlet 定理有 \(b\le P^\beta\) 使 \(\|by\|\le P^{-\beta}\)，得下极限至少为 \(\beta-1\)。反设对于全部充分大的 \(n\) 存在 \(b_n\le P^\beta\)，使距离小于 \(P^{1-\beta-\eta}\)，其中 \(\eta>0\) 固定。因 \(\beta\ge4/3\)，投影下界迫使最近整数向量恰为 \(m_n B_n\)。故
\[
 |b_n y-m_n|\le P^{-\beta-\eta+o(1)}.
\]
由于 \(P_{n+1}=P_n^{1+o(1)}\)，得整数 \(b_{n+1}m_n-b_n m_{n+1}\) 为 \(o(1)\)。于是分数最终固定，矛盾。

## 有限修正

将[正极点公式](gamma_bessel_offset_zh.md)的 \(\delta_n\) 截至 \(0\le j\le 2n\)，所得向量记为 \(s_n\)。令 \(Y_n=X_n-s_n\)。由阶乘尾界，
\[
 Y_n=-2\gamma B_n-C_n^*+O(P_n^{-3+o(1)}).
\]
取 \(Q_n=\lfloor P_n^{4/3}\rfloor\)。若 \(\gamma\) 无理，则
\[
 \liminf_n\frac{-\log \min_{1\le b\le Q_n}\|bY_n\|_{\mathbb Z}}{\log P_n}
 =1/3.
\]
因为放大后的尾项至多 \(P^{-5/3+o(1)}\)，在实现下极限的子列上可忽略。若 \(\gamma\) 有理，取固定分母则下极限至少为 3，零距离按指数正无穷处理。尚未无条件确定实际下极限。

## 原始四矩的较短范围

在没有上述有限修正时，对每个 \(0<\epsilon<1/3\)，若 \(\gamma\) 无理，则存在无穷多个 \(n\) 同时满足
\[
 \min_{1\le b\le P_n^{2/3-\epsilon}}\|bX_n\|_{\mathbb Z}
 \ge P_n^{-1/3-\epsilon/2}.
\]
否则误差 \(b\delta_n\) 可忽略，投影后得到 \(\|2b_n\gamma\|\le P^{-4/3-\epsilon/2+o(1)}\)，仍可用相邻分数比较。反向若 \(\gamma\) 有理，固定的分母就使此不等式最终失败。
