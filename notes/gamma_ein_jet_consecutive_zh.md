# 连续截断阶下的斜率界

令 \(\Lambda_2(L)\) 为[联合取值格](gamma_ein_jet_lattice_zh.md)，\(q\) 是任意固定有理数。置
\[
 z_q=q^2/2+\pi^2/12,\qquad
 \sigma_L(q)=\min_{(q,y)\in\Lambda_2(L)}|y-z_q|.
\]
则对充分大的 \(L\) 此数有定义且严格为正，满足
\[
 \limsup_{L\to\infty}\frac{\log(L!\sigma_L(q))}{L}=-1 .
\]
若 \(\gamma=q\)，这就是[消掉前两阶对数矩](gamma_ein_simple_zero_zh.md)后、误差恰等于零时，导数绝对值的最小值。

## 新增的整除性

写 \(D_L=\operatorname{lcm}(1,\ldots,L)\)，
\[
 R_L=\prod_{p\le\sqrt L}p^{\lfloor\log_p L\rfloor},\qquad
 M_L=L!D_LR_L .
\]
取充分大 \(L\)，每个可行 \(y\) 都满足 \(M_L y\in\mathbb Z\)。小素数用显然分母 \(L!D_L^2\)。对 \(\sqrt L<p\le L\) 写 \(m=\lfloor L/p\rfloor\)。设两个坐标的共用幂矩为 \(w_j\in\mathbb Z\)，则
\[
 q=\sum_{j=1}^L(-1)^{j-1}w_j/(j!j),\qquad
 y=\sum_{j=1}^L(-1)^{j-1}w_j/(j!j^2).
\]
第一式只有 \(j=mp\) 可能有赋值 \(-m-1\)。由于 \(p\) 足够大，\(q\) 为 \(p\) 进整数，故 \(p\mid w_{mp}\)。第二式因此赋值至少 \(-m-1\)。结论成立。
## 连续阶与严格下界

有 \(M_L\mid M_{L+1}\)，\(\log M_L=\log L!+L+o(L)\)。取最接近 \(z_q\) 的可行 \(y_L\)，由[末坐标间距](gamma_ein_jet_volume_zh.md)得
\(\sigma_L(q)\le e^{-L+o(L)}/L!\)。因 \(z_q\) 无理，\(y_L\) 必有无穷多次变化。每次变化时
\[
 \sigma_L(q)+\sigma_{L+1}(q)\ge1/M_{L+1}.
\]
即得所称上极限。

还有一条较弱但对所有充分大下标有效的界。对任意 \(\mu>5.095412\)，由 [Zudilin 的 \(\zeta(2)\) 无理性度量](https://arxiv.org/abs/1310.1526)，
\[
 \sigma_L(q)\gg_q M_L^{-\mu}
\]
对充分大 \(L\) 成立。因为 \(2y_L-q^2\) 是趋于 \(\zeta(2)\) 的有理数，分母至多为 \(M_L\) 乘固定常数。因此任意固定 \(c>5.095412\)，充分大的每个 \([L,cL]\) 内至少有一次变化，否则两端的上界和下界矛盾。


