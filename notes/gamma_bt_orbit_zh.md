# 相邻高度比的收敛判据

沿用[相邻项](gamma_bt_direction_zh.md)的有理序列 \(Z_n\)。则
\[
 \gamma\in\mathbb Q\quad\Longleftrightarrow\quad
 \lim_{n\to\infty} Z_{n+1}/Z_n\ \text{存在}.
\]
有理时极限为 1。以下排除无理时的收敛，关键是鞍点给出的伸缩因子超越。

## 极限格

令 \(\theta=\exp(\lambda/2)=\sqrt{1+b^2}\)，其中 \(b=\pi+\arctan b\)。若 \(b\) 代数，则
\[
 \exp(2ib)=(1+ib)/(1-ib)
\]
与 Hermite–Lindemann 定理矛盾，故 \(\theta\) 超越。由[误差主项](gamma_bt_prefactor_zh.md)，\(\delta_{n+1}/\delta_n\to\theta^{-2}\)。

假设 \(\gamma\) 无理且相邻比收敛。由[高度二分](gamma_bt_twoheight_zh.md)，\(\liminf n^{-1}\log Z_n=-\lambda/2\)，故相邻比极限必为 \(\theta^{-1}\)，而 \(W_n=Z_n/\sqrt{\delta_n}\) 的相邻比趋于 1。

考虑面积为 1 的格
\[
 \Lambda_n=\{(q\sqrt{\delta_n},(q\gamma-a)/\sqrt{\delta_n}):q,a\in\mathbb Z\}.
\]
由定义 \(W_n\) 是格上范数
\[
 \max(|y-\eta_n x|,|y-(1+\eta_n)x|),\qquad
 \eta_n=(\gamma-d_n)/\delta_n\to0
\]
的第二逐次极小值，即取得两个无关格向量所需的最小半径。取连分数分母 \(q_k\)，选择首次进入 \(\delta_n\le q_k^{-2}\) 的大下标，则 \(\delta_n\asymp q_k^{-2}\)。相邻收敛分数 \(k-1,k\) 对应的基向量均有界，故可抽取收敛的基，极限格记为 \(\Lambda\)。对每个固定整数 \(j\ge0\)，后移 \(j\) 层的极限格为
\[
 \operatorname{diag}(\theta^{-j},\theta^j)\Lambda.
\]
范数趋于 \(\max(|y|,|y-x|)\)。第二逐次极小值连续，因为在可逆基矩阵的充分小邻域内只需比较有限个有界整数坐标。由相邻比趋于 1，所有这些极限格的第二逐次极小值都等于同一个 \(C>0\)。

## 同一个值至多出现 18 次

对每个取到 \(C\) 的时刻 \(j\)，可选一个原始整数坐标向量 \(v_j\) 取到边界，因两个无关向量均可先除去公因子。将 \(\Lambda\) 的基矩阵两行记为 \(X,Y\)。调整向量符号后有两种等式
\[
 \theta^jYv_j=C,\qquad
 \theta^jYv_j-\theta^{-j}Xv_j=C.
\]
第一类若有三个时刻，三个向量间的有理线性关系给出三个不同 \(\theta^{-j}\) 之间的非平凡有理线性关系，矛盾。

第二类若有五个不同方向，按时刻从小到大取对应五行
\[
 (-T^{-j}v_j^{\mathsf t},\ T^jv_j^{\mathsf t},\ -1).
\]
行列式是非零 Laurent 多项式。最高次项只能将最早两行配给前两列，最晚两行配给中间两列，中间一行配给常数列，其系数是两个非零二阶行列式之积乘符号。但在 \(T=\theta\) 时它有非零核向量 \((X,Y,C)^{\mathsf t}\)，矛盾。因此至多四个方向。每个方向只有两个原始向量，每个向量的等式乘以 \(\theta^j\) 后是关于 \(\theta^j\) 的非零二次以下方程，至多两个时刻。

故两类总计至多 \(2+4\cdot2\cdot2=18\) 次，排除了极限格的恒定高度。仍须独立证明实际的相邻比不收敛，才能推出无理性。
