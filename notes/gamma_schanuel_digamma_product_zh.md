# 保留欧拉常数的双伽马乘积判据

对素数 \(p\) 定义
\[
 L_p=-\frac{1}{p-1}\sum_{a=1}^{p-1}\psi(a/p),\qquad
 u_p=\frac{p}{p-1}\log p,\qquad X_p=\exp(L_p^2-u_p^2).
\]
由乘法公式 \(L_p=\gamma+u_p\)，故 \(X_p=\exp(\gamma^2+2\gamma u_p)\)。对任意不同素数 \(p_0,\ldots,p_n\)，记 \(R_i=X_{p_i}/X_{p_0}\)。

采用[素数幂判据](gamma_schanuel_prime_powers_zh.md)的 Schanuel 前提与域 \(K\)，则
\[
 \gamma\in\mathbb Q\implies R_i\in\overline{\mathbb Q}\quad(1\le i\le n),
 \qquad
 \gamma\notin\mathbb Q\implies
 \operatorname{trdeg}_{K(\gamma)}K(\gamma,R_1,\ldots,R_n)\ge n-1 .
\]
事实上 \(2(u_{p_i}-u_{p_0})\) 是有理线性无关的代数数对数，直接代入前篇证明即可。特别地，取三个素数后，两个比值同时代数等价于 \(\gamma\) 有理。

## 为什么单看乘积的独立性还不够

即使 \(\gamma\) 有理，原始的 \(Y_p=\exp(L_p^2)\) 也能组成在 \(K(e)\) 上代数独立的族。因为此时 \(Y_p/\exp(u_p^2)\) 在 \(K(e)\) 上代数。由 Schanuel，任意有限组 \(u_p^2\) 在模去代数数对数的有理线性空间及 1 后仍有理线性无关。证明时取包含这些 \(u_p\) 的对数基，利用其代数独立性比较二次项。再将基、1 和 \(u_p^2\) 同时代入 Schanuel 即得断言。

所以要用此法排除有理性，需要关于 \(Y_p\) 与 \(\exp(u_p^2)\) 两组数之间的混合关系的独立信息。

## 用四个素数的无条件版本

取 \(n=3\)。这时 \(R_1,R_2,R_3\) 同时为代数数等价于 \(\gamma\) 有理，无需假定 Schanuel。若 \(\gamma\) 无理，则 \(1,\gamma\) 有理线性无关，三个 \(2(u_{p_i}-u_{p_0})\) 也有理线性无关。由[六指数定理](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LegacyRamanujan2012.pdf#page=58)，两组数两两相乘后取指数，所得六个数中至少一个超越。第一行均为代数数，故第二行的三个比值至少有一个超越。
