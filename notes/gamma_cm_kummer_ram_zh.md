# 端点高度与分歧的直接限制

在[代数端点的假设](gamma_cm_kummer_degree_zh.md)下，若 \(h(b)\le C\)，则
\[
 \log|\operatorname{disc} F|^{1/[F:\mathbb Q]}\gg t\log t.
\]
这个结论对次数没有限制。

取 \(t/3\le j\le 2t/5\)，每个 \(j\) 选一个 \(p\in\mathcal P_j\)，由[原始因子总量](gamma_cm_kummer_height_zh.md)可行。令 \(e_p=v_p(4^j+1)\)。在 \(\mathfrak p\mid p\) 上写 \(e,f\) 为分歧指数与剩余次数。则
\[
 v_\mathfrak p(b)\equiv e\,2^{2j+3}e_p\pmod{2^t}.
\]
对 \(e\le 2^{t/6}\)，右端小于 \(2^{t-1}\)，因 \(2j\le4t/5\) 且 \(e_p=O(t)\)。所以这部分素理想的局部次数比例满足
\[
 \frac{\sum_{e\le2^{t/6}}ef}{[F:\mathbb Q]}
 \le\frac{2C}{2^{2j+3}e_p\log p}.
\]
每个大分歧指数的素理想对判别式指数贡献至少 \(f(e-1)\)，故该 \(p\) 对根判别式对数的贡献至少 \((1-o(1))\log p\)。由 \(p\ge2j+1\) 及不同 \(j\) 的素数互异，求和即得。

特别地，在根判别式有界的塔上，不论次数增长多快，端点高度都不能有界。若固定域中除有限多个奇素数外全部不分歧，则在这些素数处直接用 \(e=1\)，恢复有理端点的指数高度下界。

