# 从反函数的素数幂阶读出阶乘和

沿用[有理变形](gamma_cm_dickmanlaplace_zh.md)里的 \(G=(f e^{-H})^{\langle-1\rangle}\)，记
\[
 \mathcal I_N(G)=\frac{(-1)^N}{N}-(N-1)![y^N](y/G(y))^N.
\]
则对每个充分大的素数 p 和所有 \(s\ge1\) 有
\[
 \mathcal I_{p^s}(G)\equiv J_p(R)\pmod{p^s}.
\]
有理数 c 在所有充分大的 p 处满足这组同余，当且仅当 \(R=P'-P,\ -P(0)=c\)，其中 P 是有理函数。

## 证明

令 \(F=G^{\langle-1\rangle}\) 并写 \(\phi=y/G(y)\)。因 \(F=t\phi(F)\)，由反演公式
\[
 [t^N]\log(F/t)=\frac1N[y^{N-1}]\phi'\phi^{N-1}
 =\frac1N[y^N]\phi^N .
\]
从 \(\log(f/t)=-\operatorname{Ein}(t)\) 得 \(\mathcal I_N=H^{(N)}(0)\)。对奇数 \(N=p^s\)，
\[
 H^{(N)}(0)=\sum_{j=0}^{N-1} r_j\prod_{\ell=1}^j(\ell-N)
 \equiv\sum_{j=0}^{N-1}j!r_j\pmod N .
\]
更高次 j 的阶乘都被 N 整除，故得到同余。固定 p 让 s 趋于无穷，再用[同时逼近](gamma_cm_dickmanadelic_zh.md)即得等价条件。

## 与第二位的关系

\(R(0)=A_2-1\)。所以原第二位公式等价于
\(\mathcal I_p(G)\equiv1-A_2\bmod p\)。若对所有充分大素数能将它提升至上述全部素数幂阶，且 R 在非负实轴无极点，则
\[
 \int_0^\infty R(t)e^{-t}dt=1-A_2,\qquad
 -\log\lim_{t\to\infty}F(t)=\gamma+1-A_2.
\]
原函数取 \(R=0\) 时两式恒成立，尚未提供对 \(\gamma\) 的有理性限制。
