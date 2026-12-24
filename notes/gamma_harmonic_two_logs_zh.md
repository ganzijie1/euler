# 两个对数和一次调和数的检验

沿用[单调和数公式](gamma_harmonic_quarter_zh.md)。设 \(M=\lceil(\log_2 n)/4\rceil\)，取原式 \(g\) 或[调整下标的公式](gamma_harmonic_adaptive_zh.md)，记 \(a_2=L_M(1/3),\ a_3=a_2+L_M(1/5)\)。后一等式使用 \(3=2\cdot(3/2)\)。三项对 \(\gamma,\log2,\log3\) 的误差均为 \(o(n^{-\sqrt5})\)。

对任意固定的非空开区间 \(I\subset(0,1)\)，\(\gamma\) 无理等价于
\[
 \liminf_{n\to\infty}n^{\sqrt5-1}
 \min_{\substack{m/n\in I,\ p=2,3\\s=\pm1}}
 \|na_p+mg-s/n\|=0 .
\]
若 \(\gamma\) 有理，此处序列趋于正无穷，由[反幂估计](gamma_ein_hp_difference_all_phase_zh.md)即得。若 \(\gamma\) 无理，至少一组 \(1,\log p,\gamma\) 有理线性无关，否则消去 \(\gamma\) 得到 \(1,\log2,\log3\) 的非零有理关系。这由 Hermite–Lindemann 定理和唯一分解排除。对这组直接应用[正系数证明](gamma_harmonic_cone_zh.md)。

## 线性组合进入倒数项

以下允许较大的整数系数。取参数 \(X=2^k\to\infty\)，本节改取 \(M=\lceil\log_2 X\rceil\)，故各截断误差均为 \(O(X^{-8})\)。在整数对 \(b,c\) 中要求
\[
 X\le y=b+cg<3X,\qquad |b|,|c|\le 100X^2 .
\]
则 \(\gamma\) 无理等价于
\[
 \liminf_{k\to\infty} X^{4/3}
 \min_{b,c,\ p=2,3,\ s=\pm1}\|y a_p-s/y\|<\infty .
\]
若 \(\gamma\) 有理，设分母为 \(D\)，则 \(z=b+c\gamma\) 满足 \(Dz\in\mathbb Z\)。乘以 \(D\) 后，任意有界归一化子列都会给出
\[
 \|(Dz)\log p-sD^2/(Dz)\|\ll_D X^{-4/3}.
\]
这与反幂估计矛盾。

若 \(\gamma\) 无理，至少一个 \(p\) 使 \(1,\gamma,1/\log p\) 有理线性无关。这里用 [OpenAI 关于 Schanuel 猜想的预印本](https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026)对 \(\log2,\log3\) 的代数独立性结论。记 \(\alpha=\log p\)。取 \(\gamma\) 的任意充分大的收敛分母 \(q\)。对
\[
 j\gamma-i/\alpha\bmod1,\qquad 0\le i,j<q
\]
取圆周上最近两点之差。得到整数 \(u,v,w\)，满足
\[
 |u|,|v|<q,\qquad 0<|w+v\gamma-u/\alpha|\le q^{-2}.
\]
若 \(u=0\)，与收敛分数最佳逼近性质 \(\|v\gamma\|>1/(2q)\) 矛盾。更换符号使 \(u>0\)。写 \(Y=w+v\gamma\)，则 \(0.8<Y<2q,\ |w|<3q\)。令 \(t=\alpha Y-u\)，\(L\) 为 \((Y|t|)^{-1/2}\) 的最近整数。此时 \(L\to\infty\)，置 \(Z=LY\)，有
\[
 |L t-\operatorname{sgn}(t)/Z|\ll 1/(ZL),\qquad
 Z\asymp\sqrt{Y/|t|},\qquad L\gg Z^{1/3}.
\]
最后一式来自 \(Y^2|t|\ll1\)。又 \(q\ll Z\)，\(Lq\le 4Z^2\) 对充分大的 \(q\) 成立。

取 \(b=Lw,c=Lv\)，取二幂 \(X\) 使 \(1.25X\le Z<2.5X\)。此时 \(|b|,|c|\le100X^2\)，替换误差 \(O(X^{-6})\)，得到结论。

## 非齐次逼近的加强

在上述二次大小的系数范围内，可以固定 \(p=2,s=1\)，把归一化因子改为 \(X^2\)，并要求在同一尺度上对每个整数 \(X\le j\le 3X/2\) 都有
\[
 |ya_2-1/y-j|\le 20/X^2 .
\]
无理分支取 \(\gamma\) 的任意大收敛分母 \(q\)，取二幂 \(X\) 使 \(X^2\le q<4X^2\)。令 \(r\) 为 \(r\log2-1/r=j\) 的正根，落在 \([1.4X,2.2X]\)。因收敛分数的分子与 \(q\) 互素，\(0\le c<q\) 时 \(c\gamma\) 模 1 与网格 \(i/q\) 一一配对，距离小于 \(1/q\)。故存在整数 \(b,c\) 使 \(|b+c\gamma-r|\le 3/(2q)\)，同时 \(|b|<5X^2\)。在所选区间导数有界，截断误差为 \(O(X^{-6})\)，故有上述估计。有理分支仍由同一反幂下界排除。

非齐次法的关键前提是存在任意大的收敛分母。给定截断式的分母很大，仅凭这一点不能保证其连分数在 \(X^2\) 附近有收敛分母。
