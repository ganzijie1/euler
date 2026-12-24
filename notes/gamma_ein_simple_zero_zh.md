# 保持算术取值的张量修正与一阶零点

记 \(E\) 为[截断 Ein](gamma_log_ein_grid_zh.md)，\(w\) 为整数权重，质量为 1。定义
\[
 W(t)=\sum w_ne^{-nt},\quad T(t)=\sum_{j=0}^L a_j t^j,\quad
 a_j=\frac{(-1)^j}{j!}\sum w_n n^j,
\quad
 \Phi_w(s)=\Gamma(s)\sum w_n n^{-s}-\sum_{j=0}^L\frac{a_j}{s+j}.
\]
零点的极点抵消。要求 \(\sum w_n\log n=0\)。则
\[
 \Phi_w(0)=\sum w_nE(n)-\gamma,\qquad
 \Phi_w'(0)=\frac{\gamma^2}2+\frac{\pi^2}{12}
 +\frac12\sum w_n\log^2 n+\sum_{j=1}^L\frac{a_j}{j^2}.
\]
在 \(\Phi_w(0)=0\) 的情况下，\(\gamma\) 已经是有理数。用 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 所述结论，可条件性地排除 \(\Phi_w'(0)=0\)。因为有限多个不同素数的实对数和 \(i\pi\) 在有理数上线性无关，且指数均为代数数，故这些数代数无关。上式中 \((i\pi)^2\) 的系数是 \(-1/12\)，其他二次项只涉及素数对数。

## 无条件消去对数平方

实际上，对任意给定的截断矩，都可以使上述一阶零点结论只依赖 \(\pi\) 的超越性。令
\[
 \nu=\sum_{i=1}^{L+1}(-1)^{i-1}\binom{L+1}i\delta_i,\quad
 w^*=\delta_1+(w-\delta_1)*(\delta_1-\nu)^{*2}.
\]
这里 \(*\) 表示乘法卷积，\(\delta_i*\delta_j=\delta_{ij}\)。因 \(\nu\) 质量为 1、前 \(L\) 个正次矩为零，\(w^*\) 具有和 \(w\) 相同的全部 \(a_j\)。又
\[
 \sum w_n^* n^{-s}=1+\left(\sum w_n n^{-s}-1\right)
 \left(1-\sum \nu_n n^{-s}\right)^2=1+O(s^3).
\]
这只要求原权重质量为 1。于是前两阶对数矩均为零。由此
\[
 \Phi_{w^*}(0)=0\quad\Longrightarrow\quad
 \Phi_{w^*}'(0)\in\pi^2/12+\mathbb Q,
\]
故若原点为零点，必为单零点。这个推论未排除单零点。

