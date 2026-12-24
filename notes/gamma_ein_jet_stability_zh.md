# 固定有理值强迫低阶矩消失或增长

取整数权重 \(w_n\)，写 \(M_j=\sum w_n n^j\)。要求
\[
 \sum_{j=1}^L\frac{(-1)^{j-1}M_j}{j!j}=q
\]
为固定有理数。若 \(r\) 是固定正整数，则
\[
 \prod_{L/(r+1)<p\le L/r,\ p\ {\rm prime}}p\ \mid\ M_r
\]
对充分大的 \(L\) 成立。因为[相邻阶估计](gamma_ein_jet_consecutive_zh.md)给出 \(p\mid M_{rp}\)，又有 \(M_{rp}\equiv M_r\bmod p\)。因此
\[
 M_r=0\qquad\text{或}\qquad \log |M_r|\ge (1/(r(r+1))+o(1))L.
\]
特别地，对支撑在 \(L^{O(1)}\)、总变差为 \(e^{o(L)}\) 的权重，所有固定正阶矩都最终消失。

## 稳定范围的限制

若某一系列这样的整数表示在每个下标都保持此前全部矩，即第 \(L+1\) 阶表示保留前 \(L\) 阶幂矩，则上述结论强迫全部正阶矩为零，故 \(q=0\)。这不排除只在逐渐变宽的初始区间上相容。

对于 \(q=u/v\ne0\)，令 \(s\) 是第一个非零正阶矩的下标。则 \(s\) 以下的消失迫使权重以足够高的阶数参与取值。以下给出检查是否存在这种表示的整数格方法。
[单坐标极点](gamma_ein_tail_fixed_zh.md)、[多坐标极点](gamma_ein_tail_joint_zh.md)和[定量圆盘估计](gamma_ein_tail_explicit_zh.md)说明末端固定宽度足够。
[固定维数的最优宽度](gamma_ein_tail_vector_width_zh.md)把标量主项推广到同时控制多阶导数。
