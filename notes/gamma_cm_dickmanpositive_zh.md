# 消去跳跃后的正积分

定义
\[
 K(y)=\int_0^\infty e^{-yu}\frac{\log u}{u-1}du,\qquad y>0.
\]
在[两条路径的记号](gamma_cm_dickmantransfer_zh.md)取 \(x=1/y\)。对任一路径
\[
 yK(y)=(\gamma+\log y)[u^0]J_\pm-[u^1]J_\pm .
\]
两边由 \(t=yv\) 换元得到，被积函数在 1 的奇点可去。特别地 K 的所有交错导数都严格为正。

令 \(B_j(y)=\sum_{n\ge1} y^n/(n!n^j)\)。有
\[
 e^y K(y)=\tfrac12(\log y+\gamma)^2+\tfrac{5\pi^2}{12}
 +(\log y+\gamma)B_1(y)-B_2(y).
\]
因为 \(K'+K=(\log y+\gamma)/y\)，求导后两边一致。为确定常数，在 \(0<\Re s<1\) 取 Mellin 变换得到
\(\Gamma(s)\pi^2/\sin^2(\pi s)\)。其中 \(\int_0^\infty u^{-s}\log u/(u-1)\,du\) 分成两段，用几何级数即得 \(\sum_{k\in\mathbb Z}(s+k)^{-2}\)。在零点的 Laurent 展开为
\[
 s^{-3}-\gamma s^{-2}+(\gamma^2/2+5\pi^2/12)s^{-1}+O(1).
\]
由已知导数式，K 的小 y 展开除常数外已确定，误差为 \(O(y(1+\log^2 y))\)。比较 Mellin 的留数即得常数，因 \(K(y)=O((1+\log y)/y)\) 在无穷远成立。

## 超越度

固定整数 \(b\ge2\)，令 \(y=b^j,\ j\ge0\)。对任意 n 个不同的这样取值，由它们的 K 值生成的域在 \(\overline{\mathbb Q}(e)\) 上的超越度至少是 \(n-3\)。若 \(\gamma\) 代数，则至少是 \(n-2\)。

事实上，所有这些 \(B_1(y),B_2(y)\) 在 \(\overline{\mathbb Q}(e)\) 上代数独立。沿用[对数矩的有限端点证明](gamma_mixed_moments.md)，将指数 \(e^{-yx}\) 改为 \(e^{yx}\)，结论不变。具体地，加入 \(\log x\) 后对 \(B_1(yx),B_2(yx)\) 作三角变换，得到导数分别为 \(e^{yx}/x,e^{yx}\log x/x\) 的原函数。对不同正整数 y，在 \(\mathbb C(x,e^x,\log x)\) 内不存在这些导数的非零常系数组合的原函数。按 \(e^x\) 提取 Laurent 系数、再按 \(\log x\) 取最高项，会要求有理函数满足 \(h'+yh=c/x,\ c\ne0\)，由零点的极点阶数排除。用[原函数独立性论证](gamma_cm_dickmanpolynomial_zh.md)及 [Siegel–Shidlovskii 定理](https://arxiv.org/pdf/math/0405549#page=2) 即得取值结论。所用 E 函数满足仅在 0 有有限奇点的系统，分母由 \(L_n^2\) 控制。

在所有 \(B_1\) 的值上再加入 \(\gamma,\pi^2,\log b\)，最多损失三个超越度。由显式公式，剩余的 \(B_2\) 与对应 K 值在此域上彼此可解。因此至多三个 \(K(b^j)\) 为代数数。若能找到三个不同 j 使这些值都是代数数，则可推出 \(\gamma\) 超越。这里没有提供这样的三个值。
