# 只含一个正积分的必要条件

令
\[
 D=N!,\qquad I_N=\frac1{N!}\int_0^\infty
 \frac{e^{-x}x^N}{1+x}\,dx.
\]
如果欧拉常数有理，那么对每个固定 \(\sigma>1/2\)，
\[
 \min_{1\le l\le D^\sigma}\|l I_N\|_{\mathbb Z}
   =D^{-\sigma+o(1)} .
\]
这个式子的上界无条件成立。下界来自[任意多对列插值](gamma_quantum_even_zh.md)。

记 \(T=\sum_{i<N}(-1)^ii!,\ g=eE_1(1)\)。有限几何级数积分给出 \(g=T+(-1)^N D I_N\)。对最接近 \(l I_N\) 的整数 k 置 \(v=lT+(-1)^NDk\)。若 \(\|l I_N\|\le D^{-\sigma}\)，则
\[
 v\equiv lT\bmod D,\qquad |v-gl|\le D^{1-\sigma}.
\]
故 \(|v|\le O(D^\sigma)\)。在有理假设下，取插值定理中的 \(a=\gamma\)，任意略增高度指数就得到所需下界。上界由抽屉原理得到。

## 小于半阶

对固定 \(0<\sigma<1/2\)，若存在固定 \(\epsilon>0\) 和无穷多个 N 有 \(\|l I_N\|\le D^{-1/2-\epsilon}\)，则前述 l、v 的大小均严格低于 \(D^{1/2-\delta}\)，其中可取任意 \(0<\delta<\min(1/2-\sigma,\epsilon)\)，与[单独同余的高度下界](gamma_cm_dickmanpairmixedbinary_zh.md)矛盾。这一论证仅给出 \(D^{-1/2-o(1)}\) 的无条件下界。

在 \(\gamma\) 有理的假设下，\(\sigma=1/2\) 的等式也成立，只需在主结论中取任意略大于 \(1/2\) 的高度指数。

[显式二列格](gamma_quantum_lowtail_zh.md)进一步在 \(0<\sigma<1/2\) 无条件得到 \(D^{-\sigma+o(1)}\)。[统一估计](gamma_quantum_uniform_zh.md)给出有理假设下横跨临界点的定量余项。
