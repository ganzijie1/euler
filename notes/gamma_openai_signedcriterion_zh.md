# 带符号线性形式足以推出无理性的精确判据

设存在整数 \(A_n,B_n\)，\(B_n\ne0\)，使
\[
0< A_n-B_n\gamma<\varepsilon_n
\]
并且 \(|B_n|\to\infty\) 以及
\[
|B_n|\,\varepsilon_n<1
\]
对无穷多个 \(n\) 成立，则 \(\gamma\) 无理。因为若 \(\gamma=a/b\) 为既约有理数，
\[
b(A_n-B_n\gamma)=bA_n-B_na
\]
是非零整数，故 \(A_n-B_n\gamma\ge1/b\)。当 \(\varepsilon_n\to0\) 时最终有 \(\varepsilon_n<1/b\)，矛盾。

已有的 Gregory 高阶样本只验证了
\[
0<A_n-B_n\gamma<\varepsilon_n
\]
和一次符号稳定性。它们尚未证明 \(|B_n|\varepsilon_n\to0\)。因此真正需要的定理是构造无穷多不变号整数证书，并同时让误差超过系数高度的倒数。

这比误差趋于零强得多，也是当前路线的算术缺口。

例如 144 阶已有证书的系数约为 \(4.16\times10^{42}\)，误差上界约为 \(4.3\times10^{-19}\)，乘积约为 \(10^{24}\)，距离判据仍很远。
