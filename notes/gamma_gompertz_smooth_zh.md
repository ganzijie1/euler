# 候选分母的素因子固定时的约分量

沿用[矩形行列式](gamma_gompertz_fibres_zh.md)，记
\[
 J_n(b)=\prod_{j=0}^{n-1}\frac{2b}{\gcd(2b,\lfloor j/2\rfloor!)} .
\]
则
\[
 b^n g(0)\mid J_n(b)g(a/b),\qquad
 g(a/b)\mid J_n(b)b^n g(0).
\]
若 \(b\) 的素因子均在固定有限集合中，则
\(\log J_n(b)=O((1+\log b)^2)\)，常数仅依赖于该集合。

## 证明

两个格 \(\Lambda_0,\ b\Lambda_c\) 都包含于 \((2L)^{-1}\mathbb Z^n\)，并且对于此大格内的向量 \(v\)，两个格的成员检验分别是
\[
 v^tM(0)\in\mathbb Z^w,\qquad
 v^tM(0)-(La/b)v^tQ\in\mathbb Z^w .
\]
在子格 \((2Lv)^t Q\equiv0\bmod 2b\) 上，两种检验相同。该子格在大格中的指数整除 \(J_n(b)\)。事实上，把 \(Q\) 的行基从 \(t^j\) 换为 \((t-1)^j\)，由[移位矩的整除性](gamma_gompertz_content_zh.md)，第 \(j\) 行均被 \(\lfloor j/2\rfloor!\) 整除。故模 \(2b\) 后像群的阶整除各行阶上界的乘积。两格与子格相交得到同一个格，分别比较指数即得结论。若 \(p^e\parallel 2b\)，在 \(j\ge 2pe\) 后该素数不再贡献，给出所述对数上界。

[核验程序](verify_gamma_gompertz_fibres.py)对十种矩阵尺寸使用整数 Hermite 和 Smith 标准形，检查最大不变量、两种约分界及[末子式判据](gamma_gompertz_linear_test_zh.md)的有限比较。
