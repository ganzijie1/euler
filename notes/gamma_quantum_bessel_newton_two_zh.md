# 两个尺度的同一列有理数

取 \(n=3^k\)，沿用[两端插值](gamma_quantum_bessel_newton_zh.md)的 \(D(n)\)。令
\[
 Q_k=\frac34((2k+5)D(n)-(2k+3)D(3n)).
\]
这对应在取对数导数前先作分式乘积 \(R_n^{2k+5}/R_{3n}^{2k+3}\)，再乘 \(3/4\)。有
\[
 \lim_{k\to\infty}\frac{324 n^2}{8k+21}(Q_k-\gamma)=1,\qquad
 \lim_{k\to\infty}\frac{4Q_k}{27(16k+22)n^2}=\zeta_3(3)\quad\text{在 }\mathbb Q_3.
\]
并且 \(\log\operatorname{den}(Q_k)\sim9n\)。

实端由
\[
 D(n)=H_{3n-1}-H_{n-1}/3
 =\tfrac23\log n+\log3+\tfrac23\gamma+\frac1{54n^2}+O(n^{-4})
\]
直接代入。三进端取[三进展开](gamma_quantum_bessel_shell_zeta_zh.md)中的 \(H^*(3n)\)，得到
\[
 Q_k=\frac{27}4(16k+22)\zeta_3(3)n^2+O_3(n^4).
\]
因 \(v_3(16k+22)=O(\log k)\)，除法后的余项趋零。

分母上界来自 \(4\operatorname{lcm}(1,\ldots,9n)\)。对固定 \(\epsilon>0\) 与 \(\epsilon n<p<9n\)，写
\[
 A=\sum_{1\le j<3n/p,\ 3\nmid j}1/j,\qquad
 B=\sum_{1\le j<9n/p,\ 3\nmid j}1/j .
\]
则 \(4pQ_k\equiv3((2k+5)A-(2k+3)B)\pmod p\)。有限多个可能的数对中 \(B>0\)，若 \(A=B\)，右侧是非零常数。若 \(A\ne B\)，则最终是非零的 \(k\) 的一次式。清固定分母后绝对值为 \(O_\epsilon(k+1)<p\)，故这些素数全部留在分母。由素数定理得结论。

所以该有理序列在实端逼近 \(\gamma\)，三进端归一化后逼近已知无理数，但 \(\operatorname{den}(Q_k)|Q_k-\gamma|\to\infty\)。保留 \(\gamma\) 时，两个尺度的对数消去并没有消去最大的素数区间。
