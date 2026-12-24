# 二次型中心的偏移与有理修正

取[主项公式](gamma_moment_constant_zh.md)中的权 \(w\)，记 \(P_n\) 为原点值为 1 的最小范数偶多项式，\(\lambda_n=\|P_n\|^2\)。在 \(E_n(1,a)^2\) 中放宽 \(a\) 到实数时的中心为有理数
\[
 a_n=-2-\sum_{k\ge1}m_k[t^{2k}]P_n=\gamma-\int P_n g\,dt.
\]
则
\[
 a_n=\gamma-2\lambda_n+O((\log n)^{-2}),\qquad
 \gamma-a_n\sim\pi^2/(2\log n).
\]

## 积分函数的分解

设 \(K_n=P_n/\lambda_n,\ T=\log n\)，则 \(\langle K_n,Q\rangle=Q(0)\) 对次数不超过 \(2n\) 的偶多项式成立，且 \(\|K_n\|=O(\sqrt T)\)。令 \(F(z)=\langle K_n,\cos(zt)\rangle\)，此处积分作复线性延拓。\(F-1\) 在零点的阶数至少 \(2n+2\)，在 \(|\Im z|\le1-\eta\) 的上界为 \(O(\sqrt T\,\eta^{-5/2})\)。

用部分分式取 \(R(s)\) 满足
\[
 2(t-1)/(t(1+t)^3)=\int_0^\infty e^{-st}R(s)\,ds .
\]
它是常数加 \(e^{-s}\) 乘二次多项式，原点为 \(O(s^2)\)。于是
\[
 g(t)/w(t)=2\int_0^1R(s)\cosh((1-s)t)\,ds+B(t).
\]
余项 \(B\) 在 0 光滑。对 \(t\ge1\)，余项为快速衰减的高斯项加上
\[
 \int_1^\infty e^{-(s-1)t}R(s)\,ds-\int_0^1e^{-(1-s)t}R(s)\,ds .
\]
故 \(B^{(j)}(t)=O_j(t^{-1-j})\)。其余弦变换在大频率处由两次分部积分为 \(O(\xi^{-2})\)，且整体平方可积。

## 再生误差

对双曲余弦部分，在条带中用映射 \(\tanh(\pi z/(4(1-\eta)))\) 和 Schwarz 引理，取 \(\eta=s/2\)，得
\[
 |F(i(1-s))-1|\ll\sqrt T\,s^{-5/2} e^{-cns}.
\]
乘 \(R(s)\) 后积分为 \(O(\sqrt{T/n})\)，相应向量积分由 \(s^{-1/2}\) 可积保证合法。

对 \(B\) 作余弦反演。在频率 \(\xi\le T/(2\pi)\) 上取 \(\eta=1/2\)，误差为 \(O(\sqrt T e^{-c\sqrt n})\) 乘余弦变换的 \(L^1\) 范数。其余部分常数项贡献 \(O(1/T)\)，而 \(F\) 项由 Plancherel 和 Cauchy–Schwarz 至多为 \(O(\sqrt T\,T^{-3/2})\)。所以
\(\int K_n g\,dt=g(0)/w(0)+O(1/T)=2+O(1/T)\)。乘回 \(\lambda_n\) 即得公式。

[有理 Gram 矩阵核验](verify_gamma_moment_projection.py)在 \(n=1,2,4,8,16,32,64,96\) 检查了仿射约束、正交性及最小值。\(n=96\) 时 \(\lambda_n\approx0.756757,\ a_n\approx-0.277667\)。渐近式不保证低阶时修正后的近似更好。
