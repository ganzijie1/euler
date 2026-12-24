# 对数收敛分母与曲线周期的乘积逼近

以下结论以 [OpenAI 的 integer_subspace 定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 为前提。用 \(K\) 表示该定理中的曲线周期域的实部交集。设 \(\alpha\in K\) 超越，\(x\in K\)，\(p/q\) 取遍 \(\alpha\) 的连分数收敛分数。对任意固定 \(A,\epsilon>0\)，若无穷多个 \(q\) 满足
\[
 \exists d\in[1,q^A]\cap\mathbb Z,\qquad d\|d q x\|\le q^{-\epsilon},
\]
则 \(x\in\mathbb Q+\mathbb Q\alpha\)。反向若 \(x\) 在该空间内，取固定公分母 \(d\) 就有 \(d\|d q x\|\ll 1/q\)。

## 对称幂与整数子空间定理

取 \(m\) 足够大使 \((m+1)\epsilon>A\)。记 \(a\) 为 \(dqx\) 的最近整数，\(H_s(q,p)=(q^s,q^{s-1}p,\ldots,p^s)\)，取整数向量
\[
 Z=(dH_{m+1}(q,p),\ a H_m(q,p)).
\]
令 \(E=p-\alpha q\)，在实数处使用以下线性型，给出的是它们在 \(Z\) 上的取值。
\[
 d q^{m+1-j} E^j\quad(0\le j\le m+1),\qquad
 (a-dqx)q^{m-j} E^j\quad(0\le j\le m).
\]
它们的系数在 \(K\) 中。将 \(p\) 替换成 \(p-\alpha q\) 的两组齐次变换都是可逆三角矩阵，第二组再减去第一组相应项的 \(x\) 倍。故确有满秩。有限素数集合取空集。由 \(|q E|\le1\)，全部绝对值的乘积至多
\[
 d^{m+2}|a-dqx|^{m+1}
 \le q^{A-(m+1)\epsilon}.
\]
向量高度至多为常数乘 \(q^{A+m+1}\)，故满足定理要求的固定负幂界。

取含有无穷多个解的真有理子空间，得到固定有理齐次式 \(U,V\)，次数为 \(m+1,m\)，使 \(d U(q,p)=a V(q,p)\)。其中 \(V\) 不恒为零，否则 \(U\) 也为零。因 \(\alpha\) 超越，\(V(1,\alpha)\ne0\)。令 \(R(t)=U(1,t)/V(1,t)\)，则
\[
 a/d=q R(p/q),\qquad x=R(\alpha).
\]

## 排除非线性有理函数

常值函数已满足结论。非常值时 \(R'(\alpha)\ne0\)，因 \(\alpha\) 超越。由同一子空间定理的二维情形，\(\alpha\) 的无理性指数为 2，故沿该子列
\[
 |qx-a/d|=q|R(\alpha)-R(p/q)|=q^{-1+o(1)}.
\]
若 \(U/V\) 约分后的齐次分母次数为 \(s\ge1\)，则[齐次贝祖估计](gamma_correlation_determinant_zh.md)给出 \(d\gg q^s\)。这会使 \(d|dqx-a|\ge q^{1+o(1)}\)，产生矛盾。故 \(s=0\)，即 \(R\) 是有理仿射函数。

## 应用和限制

对 \(\alpha=\log2,\ x=\log3\)，有
\[
 \min_{1\le d\le q^A} d\|dq\log3\|=q^{-o(1)} .
\]
把 \(x\) 改成 \(\gamma+\log3\) 时，若 \(\gamma\) 有理，结论仍成立。因此如果沿 \(\log2\) 的收敛分母发现 \(\gamma+\log3\) 的无穷多次固定幂次节省，便可推出 \(\gamma\) 无理。反之，单凭现有周期定理无法保证这个节省。对 \(x=\gamma\)，有理假设恰好落在命题允许的线性空间内。
