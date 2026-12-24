# 有限个主单位上的 2 进对数插值

令 \(E/\mathbb Q_2\) 为任意有限扩张，\(v(2)=1\)。设 \(y_1,\ldots,y_M\) 是主单位，并且 \(v(\log_2 y_i)\ge0\)。存在次数小于 \(M\) 的插值多项式 \(P\in E[X]\)，满足
\[
 P(y_i)=\log_2 y_i,\qquad 2^{\lceil\log_2 M\rceil+4}P\in\mathcal O_E[X].
\]
精度界与 \(E\) 的分歧次数无关。

## 差商

删去重复点。对任意 \(k+1\) 个节点，若所有点间差的赋值至少 \(1/M\)，在其中一点 \(y_0\) 展开
\[
 \log_2 y=\log_2 y_0+\sum_{n\ge1}\frac{(-1)^{n-1}}n ((y-y_0)/y_0)^n .
\]
\(k\ge1\) 时 \(n\) 次项的 \(k\) 阶差商在 \(n<k\) 时为零，在 \(n\ge k\) 时由完全齐次对称多项式公式得到赋值下界
\[
 (n-k)/M-\log_2 n\ge-\log_2 M-2 .
\]
这是因为 \(k<M\)，且 \(t-\log_2 t\) 在 \(t>0\) 上有下界。否则利用差商的对称性，把赋值小于 \(1/M\) 的一对置于首尾。用递推公式降阶，损失至多 \(1/M\)。最多递推 \(M-1\) 次，所以所有差商的赋值均至少 \(-\log_2 M-3\)。Newton 插值给出结论。

## 对张量特征的应用

对[两尺度构造](gamma_split_scale_zh.md)的 \(\chi_u\)，采用[单项式行代数](gamma_galois_monomials_zh.md) \(\mathcal A\) 与 \(M=|I_s|\)。对局部互反中所有 \(\exp_2(4x)\) 的像，各单项式值都是主单位且对数在 \(4\mathcal O_E\) 内。逐行使用本引理，得到
\[
 2^{\lceil\log_2 M\rceil+4}\log_2 Y(g)\in\mathcal A .
\]
由[稀疏 Fourier 反演](gamma_sparse_fourier_zh.md)，设 \(b=\mu+8+\lceil\log_2 M\rceil\)，则每个指数坐标函数 \(2^b n_u\) 属于 \(\mathcal A\)。再用多元二项式基，清掉阶乘至多损失 \(s\) 位，故
\[
 2^{(b+1)s}\mathcal O_E^{I_s}\subset\mathcal A .
\]
在固定 \(s\) 时损失为 \(O_s(\log C)\)，完全独立于 \(T=2^{j\ell}\) 中的 \(j\)。当 \(s\) 增长时可与原有 \(O(s\log T)\) 界取较小者。
