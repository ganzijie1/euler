# 三阶整数转移的 Smith 形与候选格指数

取[本原列](gamma_cmf_primitive_zh.md)中的 \(r=3\)。从大参数组 \(N\) 逐步减到小参数组 \(M\)，各步把一个参数从 \(h\) 减至 \(h-1\)。令
\[
 F=\prod_i\frac{N_i!}{M_i!},\qquad
 H(X)=\sum_i H_{X_i},\qquad \Delta=H(N)-H(M),\qquad D=\operatorname{den}\Delta .
\]
记 \(P\) 为沿此路径的 \(hI-T\) 的复合矩阵，后做的步骤左乘。则
\[
 \operatorname{Smith}(P)=\operatorname{diag}(1,F/D,FD).
\]

事实上 \(P[u_N,v_N]=[u_M,v_M]\begin{pmatrix}F&-F\Delta\\0&F\end{pmatrix}\)。每步行列式为 \(h^2\)，由伴随特征多项式在 \(h\) 处的值给出。两侧的本原列对均可补成行列式为 1 的整数基，剩余一个对角元必为 1。以最后一行消去末列前两个元素，左上角的 Smith 形由元素公因子和行列式直接确定。

## 候选关系格

对有理 \(c\)，记
\[
 B_X=\operatorname{den}(H(X)-c),\qquad
 e_X=v_X+(H(X)-c)u_X,\qquad
 \Lambda_X=\{x\in\mathbb Z^{1\times3}:xe_X=0\}.
\]
于是 \(Pe_N=Fe_M\)，且 \(B_Xe_X\) 本原。有
\[
 [\Lambda_N:\Lambda_M P]=F B_M/B_N .
\]
这是因为行向量右乘 \(P\) 在全格中的指数为 \(F^2\)，在商格上通过本原法向量配对得到乘法 \(F B_N/B_M\)。进一步，令 \(l_X=(u_X\times v_X)^t\)，则 \(l_M P=l_N\)。故上述有限商是循环群。沿共同核取商时，以 \(x\mapsto xu_X/B_X\) 识别自由秩一商格，该映射满射由本原列对的性质给出。

固定两个有理候选时，其相应转移指数之比受候选差分母的平方控制。因此转移指数本身无法产生[候选格余体积](gamma_cmf_candidate_volume_zh.md)所需的平方根指数差。还要控制右乘矩阵在各自实平面上的面积变化。
