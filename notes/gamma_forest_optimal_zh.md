# 给定正间距时的最小支撑

设 \(S>0,A\) 为整数，\(\delta=S\gamma-A\in(0,1]\)。取有限整数权重 \(w_n\)，使
\[
 \sum w_n=S,\quad \sum w_n\log n=0,\quad
 \sum w_n(H_n-1/(2n))=A,\quad W_j=\sum_{n\le j}w_n\ge0.
\]
记最小可能的最大下标为 \(M_{\min}\)。若 \(S\to\infty\) 且 \(\delta S\log S\to\infty\)，则
\[
 M_{\min}\sim X,\qquad
 X=\sqrt{\frac{S}{12\delta}\log(S/\delta)} .
\]

## 必要界

记 \(\ell_n=\log(1+1/n),\ a_n=(1/n+1/(n+1))/2\)。[正余项公式](gamma_forest_prime_zh.md)给出
\[
 \delta\ge \sum_{n<M}W_n(a_n-\ell_n),\qquad
 \sum_{n<M}W_n\ell_n=S\log M .
\]
由梯形公式的积分余项，
\((a_n-\ell_n)/\ell_n\sim1/(6n^2)\)。故 \(n<M\) 上的最小值渐近于 \(1/(6M^2)\)，分成固定初段与足够大的尾段即可。由 \(M=1\) 时 \(\delta=S(\gamma-1/2)\) 和有限 \(M>1\) 时的下界，\(M\to\infty\)。代回得 \(M^2\ge(1-o(1))S\log M/(6\delta)\)，先取对数再代回即得下界。

## 选择靠近端点的对数关系

固定小量 \(\epsilon>0\)，取 \(0<\eta<\epsilon/10\)。存在固定的 \(2,3\) 的幂之比
\[
 1<2^a/3^b<1+\eta,\qquad 1<3^d/2^c<1+\eta,\qquad ad-bc=1 .
\]
取 \(\log 3/\log 2\) 的相邻两项连分数收敛分数即可。两向量 \((a,-b),(-c,d)\) 是整数基，且非负象限都能由它们的非负系数组合得到。

在 \([(1+\epsilon)X,(1+2\epsilon)X]\) 内取 \(M=2^u3^v\)，使 \(v=O_\epsilon(1)\)。这由无理旋转的有限稠密网得到，即在模 1 上取有限多个 \(v\log_2 3\)，其最大间隙小于区间两端对数之差。充分大时 \(4\mid M\)。令 \(T=M/4,\ B=10M\)，在 \([M/2,M)\) 的部分和上先放 \(B\)。它贡献 \(B\log2\)。剩余对数对应 \((Su-B,Sv)\)，因 \(M=o(S\log S)\)，两坐标非负。用上述整数基表示。

对每个固定比值 \(p/q>1\)，将其两个端点同乘 \(\lfloor M/p\rfloor\)。得到不超过 \(M\) 且不小于 \((1-2\eta)M\) 的两个整数。在它们之间的半开区间上加对应的非负整数系数，即精确贡献所需对数。最后令 \(W_n=S\) 对 \(n\ge M\) 成立。得到有理项 \(A_*\)。

## 修正到指定整数

尾项 \(S(\gamma+\log M-U(M))\ll S/M^2=o(\delta)\)，其中 \(U(n)=H_n-1/(2n)\)。预留的 \(B\) 对误差贡献 \(O(1/M)=o(\delta)\)，此处用 \(\delta M\to\infty\)。另外两个区间贡献至多
\[
 (1+o(1))\frac{S\log M}{6(1-2\eta)^2 M^2}
 \le\frac{1+o(1)}{(1-2\eta)^2(1+\epsilon)^2}\delta .
\]
故 \(r=A_*-A\gg_\epsilon\delta\)，且 \(rT\to\infty\)。

现在套用[树根平均构造](gamma_forest_prime_zh.md)。其中只需 \(T\) 为整数，叶子恰在 \([T,2T)\)，且初始叶子子位置有至少 \(B\) 的可用量。若 \(T\) 非二次幂，每次取不超过 \(T/L\) 的最大二次幂 \(q\)，宽度取 \(\lceil2L/q\rceil\)。在 \(L<T/8\) 时 \(q\ge8\)，仍有 \(w\le L/4+1\)。伸缩 \(q\) 的整层存在，因为此前各下标小于 \(T\)。最后在 \([L/2,L)\) 取满根，下标至少 \(L/2\) 的每个整数都在其中一根的无限后代树上，故首次到达 \(T\) 时仍覆盖全部 \([T,2T)\)。其余估计不变。\(rT\to\infty\) 保证新增代价 \(O(1/T)=o(r)\)。所需分母整除 \(2\operatorname{lcm}(1,\ldots,M)\)，正好由叶节点覆盖。因此可以实现 \(A\)。令 \(\epsilon\downarrow0\) 得证。

这个渐近式以给定的正间距为前提。它在假设 \(\gamma\) 有理时也适用于间距固定为正的那些整数对。
