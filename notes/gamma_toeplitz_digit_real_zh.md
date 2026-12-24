# 同一组跳量的实数与局部极限

用[逐位公式](gamma_toeplitz_digit_log_zh.md)的记号。取有理数 \(0<x\le1\)，\(p\nmid\operatorname{den}(x)\)，令
\[
 A_j=\sum_{a=1}^{m_j}\frac{1}{p^j x-a}
 =\psi(p^j x)-\psi(y_j),\qquad
 U_j=A_j-p^{-1}A_{j-1}.
\]
于是 \(U_j\) 只含 \(p\nmid a\) 的项，且在 \(\mathbb Z_p\) 中
\(U_j=T(y_j)-T(p^jx)\)。因此在固定数字周期的子列上
\[
 U_j\longrightarrow T(y_j),\qquad
 U_j=\big((1-1/p)j+1/p\big)\log p+
 (1-1/p)\log x-\psi(y_j)+p^{-1}\psi(y_{j-1})+O_x(p^{-2j+1})
\]
分别按局部极限与实渐近理解。实端的 \(1/(2p^jx)\) 项相消。

## 取 \(x=1\)

此时 \(U_j=\sum_{1\le a<p^j,\ p\nmid a}1/a\)。记 \(c=1-1/p,\ t_j=j+1/(p-1)\)，
\[
 R_j=c^{-1}\big((1+t_j)U_j-t_j U_{j+1}\big).
\]
则
\[
 R_j-\gamma=\frac{p-1}{12c}\big(1+t_j(1-p^{-2})\big)p^{-2j}
 +O_p(jp^{-4j}).
\]
另一方面，\(p\ge5\) 时 \(v_p(U_j)\ge2j\)。将 \(a\) 与 \(p^j-a\) 配对得到
\(2U_j\equiv-p^j\sum_{p\nmid a}a^{-2}\bmod p^{2j}\)，和遍历单位剩余类，可乘 2 置换，故平方倒数和被 \(p^j\) 整除。于是 \(v_p(R_j)\ge 2j+1\)。

对于不同于 \(p\) 的素数 \(\ell\in(p^{j+1}/2,p^{j+1})\)，充分大时它只在 \(U_{j+1}\) 的一个分母出现，且不整除相应系数的分子。因此 \(\log\operatorname{den} R_j\ge (1/2+o(1))p^{j+1}\)。双端收敛本身不足以限制极限的有理性。
