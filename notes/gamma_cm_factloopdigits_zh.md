# 用有限调和和构造等价的局部参数

固定 \(p\ge5\)，取[有理数 \(R_k\)](gamma_cm_factloopbridge_zh.md)。定义
\[
 b_k=\lfloor p^k R_k\rfloor,\quad d_k=b_k-p b_{k-1}\ (k\ge2),\quad
 C_p=\sum_{k\ge2}(1+d_k)p^{2k}\in\mathbb Z_p .
\]
它只涉及有理数运算。则
\[
 \gamma\notin\mathbb Q
 \quad\Longleftrightarrow\quad C_p\notin\mathbb Q
 \quad\Longleftrightarrow\quad
 \bar H_{C_p}(X),\bar H_0(X)\text{ 在 }\mathbb F_p(X)\text{ 上代数独立}.
\]

由误差渐近，\(R_k>\gamma\) 且最终递减，且 \(p^k(R_{k-1}-R_k)\to0\)。故充分大时 \(-1\le d_k\le p-1\)。采用 \(p^2\) 进制是为了容纳 \(1+d_k=p\) 而不进位。去掉有限前缀后，\(C_p\) 有理当且仅当 \(d_k\) 最终周期。这由有理数除法中的有限余数或周期级数求和得到。

若 \(d_k\) 最终周期，则 \(b_1/p+\sum_{k\ge2}d_k/p^k=\lim b_k/p^k=\gamma\) 是有理数。若 \(\gamma=u/v\)，则 \(p^k\gamma\) 到严格更大整数的距离至少 \(1/v\)。因为 \(0<p^k(R_k-\gamma)\to0\)，最终 \(b_k=\lfloor p^k\gamma\rfloor\)，其差分最终周期。第二个等价由[旋转族的代数独立性](gamma_cm_factloopind_zh.md)立即得到。

这里只是把有理性问题转到一个明确的局部参数。它与实端积分的联系用到了逐层下取整，不能用 \(R_k\to0\) 的局部极限代替。尤其对单一旋转族本身的独立性证明尚不能控制两组同时出现的情形。
