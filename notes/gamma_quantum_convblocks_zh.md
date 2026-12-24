# 短区间内同时逼近两个斜率

沿用[两个极限](gamma_quantum_twosides_zh.md)的有理数
\[
 A_n=-\frac{2p}{p-1}\frac{\sum_{j\le n/p} w_j(H_{n-pj}-H_j/p)}
 {\sum_{j\le n/p} w_j},\qquad
 w_j=\left(\frac{n!}{(n-pj)!\,p^j j!}\right)^2 .
\]
固定素数 \(p\ge5\)。有 \(A_n\to-2\gamma-2\log p/(p-1)\) 于实数处，沿全部正整数成立，见前文的实端集中估计。若采用[量子联络](gamma_quantum_line_zh.md)的过收敛 Frobenius，则在 \([X,2X]\) 中除至多
\(O_p((\log X)^2(\log\log X)^2)\) 个整数之外，
\[
 v_p(A_n-a_p)\ge c_p n,\qquad a_p=\frac{2p}{p-1}\Gamma'_p(0),
\]
其中 \(c_p>0\)。此外任意连续 \(\lceil(\log X)^2\rceil\) 个下标中，例外至多为 \(O_p(\log X\log\log X)\)。

## 大区间

记 \(n=pm+r\)。在[归一化估计](gamma_quantum_convlevel_zh.md)中取
\(L=\lceil C_p(\log X)^2(\log\log X)^2\rceil\)，其中 \(C_p\) 充分大使 \(p^h>2X\)。这可行，因为 \(B\ll_p\sqrt L\log L,\ h=\lfloor L/(100B)\rfloor\)。由 \(Bp^d\ll_p L\log L\)，直接得到 \(O_p(L\log L)\) 个例外。为去掉这里多出的 \(\log L\)，将该证明中的 \(d\) 改取
\[
 d=\left\lfloor\log_p\sqrt{L/\log L}\right\rfloor .
\]
此时 \(v_p(D_a(0))=O_p(\sqrt{L\log L})\)，而 \(v_p(U_a)\) 的上界为 \(O_p(p^d\log L)=O_p(\sqrt{L\log L})\)。取 \(B\asymp_p\sqrt{L\log L}\) 即够，剩余单位一次项因子的数量也为 \(O_p(\sqrt{L\log L})\)。增大 \(B\) 的常数，原证明照用，且 \(Bp^d\ll_p L\)。因此实际可取更小的 \(L=\lceil C_p(\log X)^2\log\log X\rceil\)，大区间例外为 \(O_p((\log X)^2\log\log X)\)。

## 短区间

改取 \(L=\lceil 4\log_p(2X)\rceil\)。此时 \(m\le2X\) 的尾项全部自动满足估计。仍用调整过的 \(d\)，有 \(p^h>(\log X)^2\) 对充分大 \(X\) 成立。因此每个例外剩余类在所给短区间内至多包含一个点，总数 \(O_p(Bp^d)=O_p(\log X)\)。

## 比值的估计

在两种保留集上，\(v_p(U_m)\le L/2\)。由[数位公式](gamma_quantum_convnormal_zh.md)有 \(v_p([t^{2n}]I(\pi_pt)I(\pi_pt^p))\le L/2+O_p(\log X)\)。真正的过收敛矩阵对应系数赋值至少为 \(\alpha_p n-O_p(1)\)。利用前文的比值恒等式，取 \(c_p=\alpha_p/2\) 即得结论。这里同时逼近的两个极限仍然有实端伸缩修正，尚未证明实数斜率有理会与局部值相符。
