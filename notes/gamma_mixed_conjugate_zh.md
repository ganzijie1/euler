# 移动参数在全部素数对数上的相对秩

沿用[移动节点](gamma_mixed_moving_zh.md)的 \(R_n,D_n,t_n(z)\)，设 \(X=2^k,\ X\le n\le2X\)。以下推导待独立复核。

对任意固定实数 \(z\)，若 \(z\) 无理，则任意一段长度不超过 \(c_z\sqrt{X/\log X}\) 的连续下标，其 \(\log|t_n(z)|\) 在模去全部素数对数的有理张成空间后线性独立，前提是 \(X\) 充分大。这里不需要删去任何例外下标。若 \(z\) 有理则相对秩为零。

## 证明

只需排除非平凡的
\(\prod_n(z-R_n)^{e_n}\in\mathbb Q^\times\)，其中 \(e_n\) 是整数。因为 \(R_n\) 严格递增，若 \(z\) 超越，这一点由一次式具有不同的零点立刻得到。以下令 \(z\) 为代数无理数，取一个不同的共轭 \(z'\)，并取包含两者的固定数域 \(F\)。令
\[
 B_n=\frac{z-R_n}{z'-R_n}.
\]
非平凡关系将给出 \(\prod B_n^{e_n}=1\)。

用绝对对数高度 \(h\)，对有限素理想取权 \(\lambda_{\mathfrak p}=\log N\mathfrak p/[F:\mathbb Q]\)，赋值归一为素理想分解指数。由可逆线性分式变换，
\(h(B_n)=h(R_n)+O_z(1)\)。
对 \(n<p<2n\) 的素数，\(pR_n\equiv-k\bmod p\)，故 \(h(R_n)\ge n+o(n)\) 一致成立。对每个无穷位，若相应共轭是 \(\gamma\)，有 \(\gamma-R_n\asymp k/X^2\)，由 \(g_n\) 的前两项展开可见；否则相应差值趋于固定非零数。因此无穷位的绝对对数总量为 \(O_z(\log X)\)。由乘积公式，
\[
 \sum_{\mathfrak p}\lambda_{\mathfrak p}|v_{\mathfrak p}(B_n)|\ge 2n-o(X).
\]

## 两列重叠

对同时有非零赋值的素理想，按正负号从 \(z,z'\) 中选 \(u\)，使
\[
 v_{\mathfrak p}(u-R_n)=v_{\mathfrak p}(z-z')+|v_{\mathfrak p}(B_n)|.
\]
对另一列 \(m\ne n\) 对应地选 \(w\)。则
\[
 \min(|v_{\mathfrak p}(B_n)|,|v_{\mathfrak p}(B_m)|)
 \le v_{\mathfrak p}\left(\frac{u-w-R_n+R_m}{z-z'}\right).
\]
分子非零，因为 \(R_n\ne R_m\)，且 \(z-z'\) 不能是非零有理数（对有限阶共轭自同构迭代即可）。对四种选择分别把正赋值求和，得到重叠至多
\(O_z(1+h(R_n-R_m))=O_z(|n-m|\log X)\)。
最后一步来自 \(R_{j+1}-R_j=k/(4j(j+1)(2j+1))\)。

令区间长度为 \(H\)。由[赋值列相消量的估计](gamma_mixed_moving_zh.md)，
\[
 \sum_{\mathfrak p}\lambda_{\mathfrak p}\left|\sum_n e_n v_{\mathfrak p}(B_n)\right|
 \ge\sum_n |e_n|\big(2n-o(X)-O_z(H^2\log X)\big).
\]
故只要 \(c_z\) 充分小，任何非零系数向量都给出正值，矛盾。

## Schanuel 条件结论

若采用 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的结论，记 \(E_0=\overline{\mathbb Q}(\log p:p\text{ 为素数})\)。在 \(z\) 为代数无理数时上述一段 \(H\) 个参数对数在 \(E_0\) 上的超越次数恰为 \(H\)，因为可连同任意有限多个素数对数作为输入。超越 \(z\) 时，指数值同属于 \(\overline{\mathbb Q}(z)\)，故超越次数至少 \(H-1\)。有理 \(z\) 时这些数全部在 \(E_0\) 内。这个分界适用于 \(z=\gamma\)，还没有证明它落在哪一侧。

## 二次域的有限检验

[程序](check_gamma_mixed_conjugate.py)取 \(z=\sqrt2\)，把 \(R_n=a_n/b_n\) 写成既约分数，考察 \(M_n=|a_n^2-2b_n^2|\)。对 \(R_n-R_m=u/v\) 既约，\(\gcd(M_n,M_m)\) 的奇数部分整除 \(u(u^2-8v^2)\)，因为模共同奇素数幂时，两个平方根相同或相反。程序在 \(X=64,128,256,512,1024\) 上各取三段连续八个下标，逐对检查整除关系，且每列均出现该段其他列没有的奇素因子。这一额外现象只在这些样本中核验。
