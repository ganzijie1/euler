# 莫比乌斯组合的指数收敛与分母限制

沿用[全体有限处的构造](gamma_quantum_mobius_zh.md)。在实数处有
\[
 |A(n)-\gamma|\le \exp(-\sqrt{2n}+O(\log(n+2))).
\]
写 \(P=\operatorname{rad}(N)\)，\(M=N/P\)，于是
\[
 |B(N)-\gamma|\le\left(\prod_{p\mid P}\frac{p+1}{p-1}\right)
 \exp(-\sqrt{2M}+O(\log(N+2))).
\]

## 系数积分

取 \(I(x)=\sum_{j\ge0}x^{2j}/j!^2\)，\(S\) 为插入 \(H_j\) 的级数。写 \(x^2=z\)。分母与误差分子除以 \(n!^2\) 后是
\[
 I(x)I(z),\qquad
 E(z)=2(S(x)-\gamma I(x))I(z)-I(x)(S(z)-\gamma I(z))
\]
的 \(z^n\) 系数。取正根 \(r+2r^2=n\)。分母系数乘 \(r^{2n}\) 至少为 \(c r^{-3}e^{2r+2r^2}\)，由前篇 Poisson 概率的单项下界得到。

令 \(z=r^2e^{i\theta},\ x=re^{i\theta/2},\ |\theta|\le\pi\)。由 \(I(w)\) 的圆周积分以及
\[
 S(w)=\int_0^1\frac{I(w)-I(\sqrt t\,w)}{1-t}\,dt
\]
可得 \(|I(w)|+|S(w)|\le C(1+|w|)e^{2|\Re w|}\)，对差商只需沿半径积分一次导数。

在 \(|\theta|\le\pi/3\) 内，由[贝塞尔对数展开](gamma_quantum_saddle_zh.md)的对数抵消，
\[
 E(z)=2K_0(2x)I(z)-I(x)K_0(2z).
\]
用 \(K_0(2w)=\int_0^\infty e^{-2w\cosh t}\,dt\) 得此段模至多 \(O(e^{2r^2})\)。在 \(\pi/3\le|\theta|\le2\pi/3\)，直接估计至多为 \(e^{r^2+2r+O(\log r)}\)。其余令 \(u=\pi-|\theta|\)，则
\[
 2|\Re z|+2|\Re x|\le 2r^2-cr^2u^2+ru\le2r^2+O(1).
\]
故误差分子系数乘 \(r^{2n}\) 至多 \(e^{2r^2+O(\log r)}\)。由于 \(2r=\sqrt{2n}+O(1)\)，相除即得上界。

## 有理假设

当 \(N=(k!)^k\) 时，若 \(\gamma=a/b\) 既约，因 \(\gamma>0\) 且 \(B(N)\to0\) 于 \(\mathbb Q_2\)，充分大的 \(k\) 均有 \(B(N)\ne\gamma\)。若 \(B(N)=u/v\) 既约，则
\[
 \log v\ge\sqrt{2M}-O(\log N)-\log b .
\]
这来自 \(|B(N)-a/b|\ge1/(bv)\)。直接通分只能给出 \(O(2^{\omega(N)}N\log N)\) 的对数分母上界。实端与各有限处的极限尚不足以排除这一量级。
