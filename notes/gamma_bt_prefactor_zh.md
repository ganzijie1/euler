# 连续节点的误差主项

用[两列高度](gamma_bt_twoheight_zh.md)的 \(b,\lambda,S(n)\)，令
\[
 F(X)=\sum_{k\ge0}(1-e^{-X4^{-k}}).
\]
则
\[
 \gamma-S(n)=\frac{2\sqrt\pi}{b\sqrt n}e^{-\lambda n}
 \left(F(n^3/3)+O((\log n)/n)\right).
\]
特别地 \(F(n^3/3)=3\log n/\log4+O(1)\)。

## 二进求和

在[正积分公式](gamma_cm_dickmanrecipbinet_zh.md)中令 \(t=n^2x^2,\ L=1+\lfloor\log_2 n\rfloor\)。[指数估计](gamma_cm_dickmanrecipbinetrate_zh.md)中的核心因子乘以下式就是准确的被积函数
\[
 L+\sum_{k\ge L}\left(1-
 \frac{\prod_{j=1}^n(1-j^24^{-k})}{1+n^2x^24^{-k}}\right).
\]
在 \(x\) 的正紧区间内，令 \(v=n^34^{-k}/3\)。若 \(n^24^{-k}\le1/2\)，分式的负对数在 \(v\) 与 \(v+O((v+v^2)/n)\) 之间，来自平方和与四次方和公式。因此分式与 \(e^{-v}\) 的差至多为 \(O(e^{-v}(v+v^2)/n)\)，对等比序列求和为 \(O(1/n)\)。其余 \(k\ge L\) 至多一个，两项均指数小。\(k<L\) 时 \(v\ge n/3\)，故整个乘子为 \(F(n^3/3)+O(1/n)\)。

## 鞍点

Euler–Maclaurin 求和给出核心因子为
\[
 e^{-n\Phi(x)}\frac{2}{\sqrt{1+x^2}}(1+O(1/n))\,dx,
\]
其中 \(\Phi\) 见前引指数估计。两端尾部由该文估计指数压低。极小点为 \(1/b\)，且 \(\Phi''(1/b)=2b^4/(1+b^2)\)。在内点用 Laplace 公式，光滑振幅与非退化极小点给出相对误差 \(O(1/n)\)，由此得到所列主项。

对 \(T=(S(2n)-S(n))^{-1}\)，这给出
\[
 T^2(\gamma-S(2n))\sim
 \frac{b\log4}{6\sqrt{2\pi}}\frac{\sqrt n}{\log n}.
\]
这个量趋于无穷。若改用 \(S(3n)\) 作第二列，对应的量则指数趋零。
