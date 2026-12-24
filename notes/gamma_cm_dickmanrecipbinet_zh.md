# 用一次二倍差分精确消去对数

令
\[
 G(z)=\int_0^\infty\frac{z}{1+tz}\frac{dt}{e^{2\pi\sqrt t}-1},
 \qquad A(z)=G(z)-G(z/4),\quad h_n=H_n-1/(2n).
\]
由[Binet 公式](gamma_pade_binet.md)，
\(\gamma=h_n-\log n+G(1/n^2)\)。
取任意 N 个互异正整数 \(m_i\)，令 \(x_i=m_i^{-2}\)。取 \(M=2^L\ge\max m_i\)，\(L>0\)，\(y=M^{-2}\)。用 \(I\) 表示这些节点上的次数小于 N 的插值算子。对多项式 \(P=\sum p_k z^k\) 令
\[
 T(P)=LP(0)-\sum_{k\ge1}\frac{p_k y^k}{1-4^{-k}},\qquad
 c_i=T(I_i),
\]
其中 \(I_i\) 是 Lagrange 基多项式。则所有 \(c_i\) 有理，且
\[
 S=h_M+\sum_i c_i(h_{m_i}-h_{2m_i})<\gamma .
\]
因为 \(\sum c_i=L\) 正好消去 \(\log M\)，且所有 \(k=1,\ldots,N-1\) 满足
\(M^{-2k}+\sum c_i(m_i^{-2k}-(2m_i)^{-2k})=0\)。

## 正余项

置 \(E=A-IA\)。由望远镜和及 T 的定义，
\[
 \gamma-S=-LE(0)+\sum_{j\ge0}\big(E(y4^{-j})-E(0)\big).
\]
对第二个积分换元，A 的密度为
\(\rho(t)=(e^{2\pi\sqrt t}-1)^{-1}-(e^{4\pi\sqrt t}-1)^{-1}>0\)。
对每个 t 插值 \(z/(1+tz)\)，直接清分母得到
\[
 E(z)=-\prod_i(x_i-z)\int_0^\infty
 \frac{t^{N-1}\rho(t)\,dt}{(1+tz)\prod_i(1+tx_i)} .
\]
故在 \(0\le z\le\min x_i\)，E 从严格负值单调增加到 0。特别地
\[
 L\int_0^\infty\frac{t^{N-1}\rho(t)}{\prod_i(t+m_i^2)}\,dt
 \le\gamma-S .
\]
再由 \(1-\prod(1-u_i)\le\sum u_i\) 和 \(1-1/(1+tz)\le tz\)，得
\[
 \gamma-S\le\int_0^\infty
 \left(L+\tfrac43 y(t+\sum_i m_i^2)\right)
 \frac{t^{N-1}\rho(t)}{\prod_i(t+m_i^2)}\,dt .
\]
此处留下的是 S 的最简分母与正误差的乘积估计。
