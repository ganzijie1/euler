# 移出局部整数集后的极限

沿用[局部半径](gamma_cm_harmonicradius_zh.md)的记号。写 \(C_l=P^{(l)}(1)/l!\)，前 s 个正阶系数为零。则
\[
 J_P(z)=\sum_{l=s+1}^N\frac{(-1)^{l-1}(l-1)!\,C_l}{(z+1)\cdots(z+l)} .
\]
这是将 \(1/(k+z)\) 在 \(k=1\) 作 Newton 差分，再使用
\(\sum S_k\binom{k-1}{l-1}=C_l\) 的结果。

对 \(z\in\mathbb C_q\setminus\mathbb Z_q\)，令 \(u\ge0\) 满足 \(v_q(z-a)\le u\) 对一切 \(a\in\mathbb Z_q\) 成立，记 \(m=\lceil u\rceil\)。则
\[
 v_q(J_P(z))\ge v_q(\lfloor s/q^m\rfloor!)-m .
\]
事实上分母的赋值至多为 \(\sum_{i=1}^m(\lfloor(l-1)/q^i\rfloor+1)\)。这是因为 \(v_q(z+k)>i-1\) 的下标只占模 \(q^i\) 的一个剩余类。由阶乘赋值公式相减即证。于是 \(s\to\infty\) 时，每个固定素数处 \(J_P\) 在 \(\mathbb C_q\setminus\mathbb Z_q\) 的紧集上一致趋零，尽管原点处取值为固定 T。

## 变化的临界素数

取[临界 Taylor 展开](gamma_cm_harmonicprofile_zh.md)的代表。若 \(z\in\mathcal O_{\mathbb C_p}\) 的剩余值 \(\bar z\notin\mathbb F_p\)，则
\[
 J_P(z)\equiv B/(\bar z^{p-1}-1)\pmod{\mathfrak m_{\mathbb C_p}} .
\]
因为充分大时 \(s>p\)，第 \(p-1\) 项的系数是 \((-1)^{p-2}(p-2)!(-B)\equiv B\bmod p\)，第 p 项系数零，其后各项的分子被 p 整除。分母的剩余值由 \(\prod_{i=1}^{p-1}(Z+i)=Z^{p-1}-1\) 给出。

特别地若 \(\bar z\ne0\) 且 \(\bar z^p=-\bar z\)，则剩余值为 \(-B/2\)。所以在变化的临界素数处，离开所有整数剩余类仍可读出非零质量。
