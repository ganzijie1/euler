# 任意非零小修正的全下标分母界

沿用[差分](gamma_positive_difference_density_zh.md)记号。令
\[
 \frac{A_n}{B_n}=
 \frac{c_n+\lambda_n(-1)^nH_{n+1}/(n+1)}{b_n}
\]
为既约比。每个 \(n\) 可以独立选择非零有理数 \(\lambda_n\)。记 \(h_n\) 为其既约分子绝对值与分母中较大者的自然对数。若对某个固定 \(0\le\rho<1/2\) 有 \(h_n\le n^{\rho+o(1)}\)，则
\[
 \liminf_{n\to\infty}\frac{\log B_n}{n\log n}
 \ \ge\ \min\left(\frac1{20},\frac{1-2\rho}{4}\right).
\]
这覆盖每个固定的非零有理函数在整数点的取值。零修正不在本结论内。

## 用平方处的赋值分开两项

取 \(0<\delta<\min(1/5,1-2\rho)\)，置 \(K=\lfloor n^\delta\rfloor,\ N=n+1\)，考虑
\[
 \sqrt{N/(K+1)}<p\le\sqrt N,\qquad t=\lfloor N/p^2\rfloor .
\]
有 \(1\le t\le K<p\)。舍去以下素数。

- 整除 \(\lambda_n\) 分子或分母的素数。
- 整除任一个 \(H_1,\ldots,H_K\) 的既约分子的素数。
- 满足 \(N-tp^2\le p\) 的素数。

第一类的对数和至多 \(2h_n\)。第二类为 \(O(K^2\log K)\)，用 \(j!\) 清除 \(H_j\) 分母即可。第三类对每个 \(t\) 至多一个，因为 \(\sqrt{N/t}-p\le1/(2t)\)。因此三类损失的 \(\sum(\log p)/p\) 至多
\[
 O\left((h_n+K^2\log N)\sqrt{(K+1)/N}\right)=o(1).
\]

剩余素数有 \(p^2 H_N\equiv H_t\ne0\bmod p\)，修正项的赋值为 \(-2-v_p(N)\)。另一方面由[卷积公式](gamma_positive_difference_density_zh.md)，\(v_p(c_n)\ge-1\)。确实，只有 \(p^2\mid n-j\) 的项需要检查，此时 \(p^3>N\) 且 \(j\ge n-tp^2\ge p\)，故 \(p\mid b_j\)。因此两项无法相消。

由 \(v_p(b_n)\ge n/(2p)-1\) 及素数定理，
\[
 \log B_n\ge\sum_{p\ \mathrm{保留}}(n/(2p)-1)\log p
 =(\delta/4+o(1))n\log n.
\]
让 \(\delta\) 趋于上限即得结论。由于修正项的大小至多 \(\exp(n^{\rho+o(1)})\)，原来两项阶乘量级的实渐近不变，故约分后整数线性形式的绝对值仍趋于无穷。

[边界核验](verify_gamma_positive_uniform.py)在 \(n\le600\) 中逐项作有理差分，检查 4088 组保留的赋值等式。另有 253 组余数落在排除边界，174 组调和数分子被整除。

## 临界高度

更直接地，若在某无穷子列上 \(\log B_n=O(\sqrt n)\)，则沿该子列必有
\[
 \log|\operatorname{num}(\lambda_n)|\ge(1-o(1))\sqrt n.
\]
这里可不限制分母。固定正整数 \(K\)，仍取上述素数区间，排除后两类素数。若 \(v_p(\lambda_n)\le0\)，则修正项赋值至多 \(-2\)，无法与 \(c_n\) 相消，单个素数就贡献至少 \((n/(2p)-1)\log p\gg\sqrt n\log n\)，与假设矛盾。因此区间内余下的素数全部整除修正系数的分子。用素数定理，先让 \(n\) 增大再让 \(K\) 增大即得下界。
