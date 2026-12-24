# 用有理正定二次型逼近欧拉常数的线性式

沿用[整数矩](gamma_moment_rounding_zh.md)，定义
\[
 \|P\|_{\mathcal H}^2=\int_0^\infty P(t)^2(1+t)^4 e^{-2t}dt,\qquad
 D_n(b,a)=\min_{\substack{c_k\in\mathbb Z\\\sum_{k=1}^n c_k=-2b-a}}
 \left\|b+\sum_{k=1}^n c_k f_k\right\|_{\mathcal H}.
\]
对整数 \(b\ne0,a\)，这是正定有理二次型最小值的平方根。因为
\(\int_0^\infty t^j e^{-2t}dt=j!/2^{j+1}\)，计算本身只用有理数。对任意固定 \(0<\epsilon<1/2\)，
\[
 |b\gamma-a|+\frac{|b|}{\sqrt{\log n}}
 \ll D_n(b,a)\ll_\epsilon
 |b\gamma-a|+\frac{|b|}{(\log n)^{1/2-\epsilon}} .
\]

## 下界

积分泛函连续，因 \(g e^t/(1+t)^2\in L^2\)，而积分精确为 \(b\gamma-a\)。范数平方另有下界 \(c b^2/\log n\)，由偶对称延拓和[双曲正割权的原点评价](gamma_paired_hankel.md)得出，使用 \((1+t)^4 e^{-2t}\ge \tfrac12\operatorname{sech}(2t)\)。

## 实系数近似

取 \(K=\lceil(\log n)^\delta\rceil,\ 0<\delta<1/4\)。有
\[
 \operatorname{dist}_{\mathcal H}(1,\operatorname{span}_{\mathbb R}\{f_K,\ldots,f_n\})
 \ll\sqrt{K/\log n}.
\]
取单位向量 \(h\) 正交于该空间。对 \(w=(1+t)^4 e^{-2t}\) 令
\(F(z)=\int h(t)w(t)\cos(zt)\,dt\)。
此函数在 \(|\Im z|<1/2\) 一致有界，且实轴上 \(L^2\) 范数有绝对上界，分别由 Cauchy–Schwarz 和 Plancherel 得出。低阶 Taylor 截断 \(P\) 的次数至多 \(2K-2\)，其余项从 \(2n+2\) 阶开始。\(P\) 的系数至多 \(C\,4^{2K}\)。

将 \(F-P\) 除以 \((1-iz)^{2K}\)，所得函数在条带内有界于 \(\exp(O(K))\)，因为 \(|1-iz|\gg 1+|z|\)。用映射 \(\tanh(\pi z/2)\) 和 Schwarz 引理，在 \(|x|\le T=(\log n)/(2\pi)\) 上得
\[
 |F(x)-P(x)|\le\exp(O(K\log(2+T)))\tanh(\pi T/2)^{2n+2}=o(n^{-1}).
\]
故 \(P\) 在 \([-T,T]\) 上 \(L^2\) 范数有界。Legendre 正交展开给出 \(|P(0)|\ll\sqrt{K/T}\)，因为 \(P_{2j}(0)=(-1)^j\binom{2j}j/4^j\)，归一化后每项在原点有界。对 \(h\) 取上确界即证。

## 保持积分并取整

先用实系数取 \(Q=b+\sum_{K\le k\le n} u_k f_k\)，使 \(\|Q\|_{\mathcal H}\ll |b|\sqrt{K/\log n}\)。再加 \(f_1\) 的实数倍，使积分为 \(b\gamma-a\)。若直接使用 \(f_1\)，会带来低阶取整问题。因此实际改用 \(f_1\) 在高阶空间上的正交投影，除以其积分。这个修正向量范数有界。事实上上面证明也给出了
\[
 |\langle h,f_1\rangle|=|P''(0)|/m_1=o(1)
\]
因为 Legendre 展开给出 \(\max_{[-T,T]}|P|\ll K/\sqrt T\)，两次 Markov 不等式再乘 \(O(K^4/T^2)\)。故投影趋向 \(f_1\)，积分趋向 1。修正后的范数至多 \(O(|b\gamma-a|+|b|\sqrt{K/\log n})\)。

最后按[临界范数中的取整方法](gamma_moment_critical_zh.md)，对系数多项式在 1 处调整第 1 至 \(r-1\) 阶 Taylor 系数，使用 \(X^A(X^A-1)^j,\ A=\lfloor n/r\rfloor\)，总和已为整数。由阶乘公式或 Stirling 估计，
\(\|f_k\|_{\mathcal H}=O(k^{3/4})\)，故代价 \(O_r(n^{-1/4})\)。同样的复圆盘估计给出
\(\|\Delta^r f_k\|_{\mathcal H}=O_r(k^{3/4-r/2})\)。
取 \(r\) 足够大，商多项式逐项取整的代价 \(O_r(K^{7/4-r/2})\) 小于 \((\log n)^{-1/2}\)。取 \(\delta<2\epsilon\) 即得结论。

于是 \(\gamma\) 有理当且仅当存在一对固定整数 \(b\ne0,a\) 使这些最小值趋零。尚须从有理二次型本身排除该极限。
