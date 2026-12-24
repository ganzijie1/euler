# 固定有理系数相邻组合在所有截断点的误差

固定有理数 \(1<a<e\)，取 \(P(X)=1-aX\)。对[相邻截断比](gamma_floor_ein_project_mix_zh.md)有
\[
 \inf_{L\ge0}|R_L(P)-\gamma|\gg_a k e^{-m}/m,\qquad m=2^k .
\]
约去权重的共同分母不改变比值。

## 简单零点的通式

先考虑固定整系数多项式 \(P\)，假定 \(P(1)\ne0\)，\(\rho\in(1/e,1)\) 是其单根。沿 \(J/m\to1/\rho\) 考察 \(|R_L(P)-\gamma|\le k e^{-m}\) 的情形，记 \(U(x)=P(x)/(1-x)\)。由[有符号例子的展开](gamma_floor_ein_project_signed_zh.md)，取 \(x=m/J,\ \sigma=(-1)^J\)，有
\[
 \frac{\sum c_iT_{J+i}}{w_J}=-\log x\,U(x)+\frac1J\left[
 xU'(x)+\frac{U(x)}2+\frac{\sigma k}2 U(-x)
 +\frac{\log x}2 (x^2U''(x)+2xU'(x))\right]+O_P(k/J^2).
\]
这是因为第 \(i\) 项对应的生成函数为 \(x^i/(1-x)\)。左边指数小，因为分子为 \(O_P(k)\)，且 \(w_J\) 指数大。单根性先得 \(s=J-m/\rho=O_P(k)\)，再得
\[
 (s+b)\log(1/\rho)=1+\sigma k c+O_P(k^2/m),\qquad
 b=1+\frac{\rho U''(\rho)}{2U'(\rho)},\qquad
 c=\frac{U(-\rho)}{2\rho U'(\rho)} .
\]

若 \(\rho\) 有理，\(b,c\) 有理，且 \(s\) 的分母有界。右侧的主项对充分大 \(k\) 非零。若 \(s+b=0\) 已矛盾。否则把主项除以 \(s+b\) 得高度至多 \(O_P(k)\) 的有理数，它与固定非零对数之差不可能指数小。所用下界见 [Waldschmidt，定理 4.2](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LN1819-2003.pdf#page=55)，固定对数与数域后给出高度的负幂下界。

## 推回一次多项式

当 \(P=1-aX\) 时有 \(\rho=1/a,\ b=a/(a-1),\ c=-(a-1)/(a+1)\)。误差分子在整体变号后为
\[
 (a-1)A+a t_Jw_J-(a-1)T_J,
\]
其中 \(A=\sum t_jw_j\)。中心条带及以前沿用[负系数证明](gamma_floor_ein_project_signed_zh.md)，把其中的额外项系数 2 改成 \(a/(a-1)\)。当 \(J>m+10k,\ J/m\to1\) 时取超过 \(4a/(a-1)\) 个固定尾项即可。若 \(J/m\to\lambda\in(1,\infty)\)，尾项组合除以 \(w_J\) 后趋于
\(\log\lambda\,(\lambda-a)/(\lambda-1)\)。当 \(\lambda<a\) 时为负且 \(w_J\) 指数大，\(\lambda>a\) 时为正。若 \(\lambda=\infty\) 同样为正。剩下 \(\lambda=a\) 由上述有理单根论证排除。这证明所述一致下界。

## 允许有理系数随 \(k\) 移动

固定 \([a_0,a_1]\subset(1,e)\)。存在 \(c>0\) 使每个充分大的 \(k\) 及此区间内所有高度 \(H(a)\le\exp(c\sqrt{k})\) 的有理数 \(a\) 都满足原来的一致下界，常数仅依赖该区间。这里高度是既约分子分母绝对值的最大值。

若不成立，沿反例子列可先取 \(a\) 收敛，再用上节的符号分析，得 \(J/m-a=o(1)\)。在紧区间上简单根导数有一致正下界，故 \(s=J-am=O(k)\)，且
\[
 \left(s+\frac{a}{a-1}\right)\log a
 =1-\frac{\sigma k(a-1)}{a+1}+O(k^2 2^{-k}).
\]
右侧绝对值一致地至少为常数乘 \(k\)，左侧对数的系数也有同阶下界。若 \(a=u/v\) 既约，则 \(s\) 的分母整除 \(v\)，分子绝对值至多 \(O(kv)\)。从而把主项相除所得有理数 \(b\) 满足
\[
 \log H(b)\ll\log k+\log H(a),\qquad
 |b-\log a|\ll k2^{-k}.
\]
用上引定理 4.2，取 \(E=e\)，\(D=1\)，可得
\[
 \log|b-\log a|\ge -C(1+\log H(a))(\log k+\log H(a)).
\]
这在 \(c\) 充分小时矛盾。

因此这族权重不能产生 \(0<q|R_L(P)-\gamma|\to0\)，其中 \(q\) 表示既约分母。事实上 \(L<m/2\) 时比值为 \(D_j\) 的正权平均，误差有固定正下界。\(L\ge m/2\) 时，按[比值分母证明](gamma_floor_ein_project_ratio_zh.md)取任一使 \(\log m/\log L\) 收敛的子列。写 \(a=u/v\) 后，分母组合 \(v S_L-u S_{L+1}\) 在 2 进处的赋值为 \(v_2(v-u)=O(\sqrt k)\)，两处的额外高度均可忽略。组合的实数比值为正权平均，在 \(\log m/\log L\) 的极限小于 1 时，两个无穷级数都乘上相同的 \(v-u\)，仍保留原尾界。因此 \(\log q\ge(1/2-o(1))L\log L\)，从而 \(q|R_L(P)-\gamma|\to\infty\)。

## 非有理代数单根

在同一根附近，至多 \(O_P(\log K)\) 个 \(k\le K\) 可能达到上述精度。具体地，将两个参数 \(k,k+h\) 的关系按 \(2^h,-1\) 组合，消掉 \(m/\rho\)，得到
\[
 (2^h J-J'+(2^h-1)b)\log(1/\rho)
 =(2^h-1)+c(2^h\sigma k-\sigma'(k+h))
 +O_P(2^{h-k}k^2)
\]
对 \(1\le h\le k/4\) 成立。右侧主项的绝对值至少为常数乘 \(2^h\)，因为若 \(c\ne0\)，括号的绝对值至少为 \(2^h k-(k+h)\)。左侧系数中 \(2^hJ-J'\) 是绝对值 \(O_P(2^h k)\) 的整数。若该系数不为零，其绝对值由固定数域内的范数估计至少为 \(\exp(-O_P(h+\log k))\)。两边相除得到固定数域中对数高度 \(O_P(h+\log k)\) 的近似数。再次用定理 4.2，得 \(h\gg_P k\)。因此按比例增长的相邻下标只可能有对数个。
