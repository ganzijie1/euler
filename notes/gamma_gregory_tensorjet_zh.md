# 区间范数小时必须消失的偏导数

设 \(1\le d\le\log^2 n\)，
\[
 F(z,Y)=\sum_{i=1}^d E_i(z)Y^i,\quad E_i\in\mathbb Z[z],\quad\deg E_i\le n,\qquad
 F(z,V(z))\in\mathbb Z[[z]]\pmod{z^{n+1}} .
\]
假定所有反转多项式 \(t^n E_i(1/t)\) 在 \([0,1]\) 上的一致范数至多 \(\exp(o(n))\)。则对每个固定 \(c<2-\log4\) 有
\[
 F_Y(z,V(z))=O(z^{\lfloor c n/\log n\rfloor}).
\]

## 利用首个非零项

令 \(r_k\) 为偏导复合级数的首个非零系数，下标 \(k\le c n/\log n\)。对 \(k+4<p\le n-k-1\)，把 V 写成 \(W+U\)，其中 W 是 \(p-2\) 次截断。由 \(p+k+1<2(p-1)\)，至 \(p+k+1\) 次只需检查
\(F_Y(z,W)U\) 的 p 整性。前一因子在 \(k+2\) 次以前与 \(F_Y(z,V)\) 一致。去掉 \(z^k\) 后按[三个系数的比较](gamma_gregory_tensorheight_zh.md)得到 \(v_p(r_k)\ge2\)。所以最简分子绝对值至少 \(\exp(2n-o(n))\)。

另一方面由 \(v_p([z^l]V)\ge-l/(p-1)-v_p(l)\)，分母对数至多
\[
 \sum_{p\le k+1}\left(k/(p-1)+d\log_p(k+1)\right)\log p
 \le k\log(k+1)+O(k+d k).
\]
为了去掉 d 的损失，对任意 \(l_1+\cdots+l_h\le k,\ h\le d\)，用
\[
 \sum v_p(l_i)\le\min(k/p,d\log_p(k+1)).
\]
对 \(p\le k/(d+1)^2\) 用第二项，其余用第一项，损失为 \(O(k(1+\log(d+1)))=o(n)\)。因此分母对数至多 \(cn+o(n)\)。

最后，\(E_i\) 的前 \(k+1\) 项的绝对值至多 \(4^n e^{o(n)}\)。在移位 Chebyshev 基展开反转多项式，各坐标至多为两倍一致范数，而首一化的基多项式根全在 \([0,1]\)，倒数第 l 项的相对大小至多 \(\binom nl\)，对 \(l\le k\) 为 \(e^{o(n)}\)。再用 V 的正系数和 \(\gamma<1\)，可得 \(|r_k|\le4^n e^{o(n)}\)。与分子下界矛盾。

特别地 \(E_1(0)=0,\ [z]E_1=-E_2(0)\)。即使二次坐标单独的算术高度允许快速逼近，其他坐标也须配合消去一整段偏导数。
