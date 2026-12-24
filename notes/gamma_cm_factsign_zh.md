# 整数点为零的扰动

设 \(W(t)\) 在整数点 \(0,\ldots,N\) 解析，取
\[
 U(t)=W(t)\frac{\sin\pi t}{\pi}\psi(1+t),\qquad \psi=\Gamma'/\Gamma.
\]
导数和为 \(\sum(-1)^k W(k)(H_k-\gamma)\)。当 \(W(k)=\binom{2n}k^2\) 时，这个和等于
\[
 (-1)^n\binom{2n}n\left((H_{2n}+H_n)/2-\gamma\right).
\]
事实上 \((1-X)^x(1+X)^x=(1-X^2)^x\)，取 \(2n\) 次系数后对 \(x\) 求导并令 \(x=2n\)，利用 \(k\leftrightarrow 2n-k\) 的对称性即得。因此这一扰动下的交错抵消仍留下 \(\log n+O(1)\) 的归一化误差。
