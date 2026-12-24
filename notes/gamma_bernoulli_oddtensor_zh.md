# 所有张量阶上的统一二次界

取 \(\mathcal A=\mathbb Q[\gamma,\log p:p\text{ 为奇素数}]\)，写 \(R_n=\gamma+\log n-f_n\)。对有理线性映射 \(\lambda:\mathcal A\to\mathbb C\)，在每个固定正整数 \(d\) 上考虑
\[
 \left|\lambda\left(\prod_{j=1}^d\sum_n w_{jn}R_n\right)\right|
 \le C_d N^2\prod_{j=1}^d\sqrt{Q(w_j)}.
\]
每个有理列可选自己的[奇数窗口](gamma_bernoulli_oddrational_zh.md)，\(N\) 为窗口上端的最大值。若所有阶都成立，则
\[
 \lambda(P)=\lambda(1)P+c\,\partial_X P
\]
在 \(X=\gamma,\ Y_p=\log p\) 处成立，\(P\) 可为任意有理多项式。因而存在 \(c\ne0\) 的这种映射，当且仅当 \(\gamma\) 在 \(\mathbb Q(\log p:p\text{ 奇})\) 上超越。

## 一次变化

所有 \(R_n\) 生成的有理代数包含 \(\gamma\) 及所有奇素数对数。即使只取充分大奇数也成立。取充分大的奇数 \(u\)，有
\[
 2R_{3u}-R_u-R_{9u}=f_u+f_{9u}-2f_{3u}\ne0,
\]
因为 \(R_u-2R_{3u}+R_{9u}\sim (1-1/9)^2/(12u^2)\)。对任意奇素数 \(p\)，由 \(R_{pu}-R_u\) 恢复 \(\log p\)，继而恢复 \(\gamma\)。

固定任意 \(x\in\mathcal A\)，将它表示为固定乘积之和，允许有理常数。对 \(y\mapsto\lambda(xy)\) 使用[保留全部对数的分类](gamma_bernoulli_oddalltransport_zh.md)。二次界排除了 \(N^2\log N\) 项，故
\[
 \lambda(x\log p)=\lambda(x)\log p .
\]
于是 \(\lambda\) 对全部奇素数对数生成的多项式环线性。

## 二次变化

定义 \(D\lambda(x)=\lambda(\gamma x)-\gamma\lambda(x)\)。令 \(r=\sum w_nR_n,\ s=\sum w_n\)。由上述线性得到
\[
 \lambda(xr^2)=r^2\lambda(x)+2srD\lambda(x)+s^2D^2\lambda(x).
\]
取质量 \(s=1\) 且 \(\sqrt Q=O(N^{-2})\) 的有理端点列，可用[端点多项式](gamma_bernoulli_oddendpoint_zh.md)中的 \(Q\) 乘 \(e^{-Ax}\)，其系数为有理数，次数取固定小比例的 \(N\)。由积分界 \(r=O(N^{-2})\)。左端为 \(O_x(N^{-2})\)，故 \(D^2\lambda=0\)。这说明 \(D\lambda(x)=cx\)，其中 \(c=D\lambda(1)\)，从而给出所述导数公式。

反过来，若该公式能在数值代数上良定义，由 \(|r|\ll\sqrt Q,\ |s|\ll N^2\sqrt Q\) 及乘积求导即得所有阶的界。若 \(c\ne0\)，代数关系的最小多项式清分母后对 \(X\) 求导将产生矛盾，因特征为零。若 \(\gamma\) 超越则可直接用形式求导。

这说明把一阶的二次增长条件原样要求到所有张量阶，非平凡解的存在会同时给出超越性，强于最初的无理性目标。
