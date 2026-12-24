# 短区间消去对数的最小整数权重与调和相位

取 \(H/\sqrt N\to\infty,\ H=o(N)\)，记 \(L=\log N,\ h=\log(1+H/N)\)。在区间 \(I=[N,N+H]\cap\mathbb Z\) 上，可以取整数 \(c_n\) 满足
\[
 \sum c_n=1,\qquad\prod n^{c_n}=1,\qquad \sum |c_n|\sim 2L/h.
\]
最后一个等价式的主项最优。下界由将 \(\log n\) 减去 \(L+h/2\) 后求和得到 \(\sum|c_n|\ge1+2L/h\)。

沿用[短区间路径](gamma_mixed_derivation_zh.md)中的 \(k=2^j,u=\lceil\sqrt N\rceil\)。记 \(e_t\) 为节点 \(t\) 的单位向量。对从 \(a\) 到 \(b\) 的整条路径，把每一步 \(v\to w\) 对应的 \(e_{qw}-e_{qv}\) 加起来，记为 \(U(a,b)\)，其中 \(q=\lceil N/v\rceil\)。其节点乘积等于 \(b/a\)，权重和为零。于是
\[
 c=e_{u^2}-2jU(k,2k)-2U(k,u).
\]
乘积为 \(u^2 2^{-2j}(u/k)^{-2}=1\)。按步数上界，总绝对值至多
\[
 1+4j(1+\log2/(h-11/\sqrt N))+4(1+\log(u/k)/(h-11/\sqrt N))\sim 2L/h.
\]

## 调和相位

令 \(g_n=H_n-1/(2n)\)，\(R_N=\sum c_n g_n\)，
\(E(t)=\inf_\alpha \max_{n\in I}\|t g_n+\alpha(n)\|\)，其中 \(\alpha\) 为取值 \(\mathbb R/\mathbb Z\) 的完全可加函数。对每个固定正整数 \(t\) 有
\[
 \lim_{N\to\infty}\frac{2L}{h}E(t)=\|t\gamma\|.
\]
确实，\(g_n=\log n+\gamma+O(N^{-2})\)，故 \(R_N=\gamma+O(L/(hN^2))\)。任意相位都满足 \(\|t R_N\|\le\|c\|_1\max_I\|t g_n+\alpha(n)\|\)。反向取 \(\theta\in[-1/2,1/2]\) 为 \(t\gamma\) 的模 1 代表，令 \(\alpha(n)=-(t+\theta/(L+h/2))\log n\) 即可。

## 实误差的主项与约分

下述结论适用于所有满足上述两个等式且 \(\sum|c_n|=O(L/h)\) 的整数权。设 \(s_n=\log(n/N)\)，则 \(\sum c_n s_n=-L\)。由
\(g_n=\log n+\gamma-1/(12n^2)+O(n^{-4})\) 得
\[
 R_N-\gamma=-\frac{1+2L+O(Lh)}{12N^2}
 +O\left(\frac{L}{hN^4}\right)
 \sim-\frac{\log N}{6N^2}.
\]
这个符号来自 \(e^{-2s_n}=1-2s_n+O(h^2)\)。

若 \(d_N\) 是 \(R_N\) 的既约分母，则
\(\log d_N\sim N\)。上界来自 \(2\operatorname{lcm}(1,\ldots,N+H)\)。对下界，固定 \(0<\delta<1\)，考虑 \(\delta N<p<N\) 的素数。剔除那些有倍数在闭区间 \([N,N+H]\) 内的素数。因倍数指标至多 \(2/\delta\)，由素数定理，剔除的对数和为 \(o_\delta(N)\)。余下各素数都满足 \(pR_N\equiv H_{\lfloor N/p\rfloor}\pmod p\)，因 \(\sum c_n=1\)。只有有限种可能的正调和数，充分大的 \(p\) 均不能整除其分子。因此 \(\log d_N\ge(1-\delta)N-o_\delta(N)\)。令 \(\delta\downarrow0\) 即得。这里分母结论只需要质量为 1，不需要乘积关系或权重大小限制。

## 变质量的代价

设整数权质量为 \(M\ne0\)，且 \(A=\sum c_n g_n\in\mathbb Z\)。在上一段保留的每个素数处有 \(0\equiv pA\equiv M H_{\lfloor N/p\rfloor}\pmod p\)，故
\[
 \log |M|\ge N-o(N).
\]
此主项可以达到，把质量为 1 的权乘 \(2\operatorname{lcm}(1,\ldots,N+H)\) 即可。若另要求消去对数，且 \(\|c\|_1=O(|M|L/h)\)，则归一化以后仍有上一节的实误差主项，所以 \(|A-M\gamma|\to\infty\)。由 Taylor 余项的同一估计，若欲令 \(|A-M\gamma|\to0\)，至少需要 \(\|c\|_1\gg |M|L/h^2\)。
