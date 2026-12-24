# 合并大下标后仍保留多少素数分母

令 \(C>1\) 固定，整数权重支集在 \([N,CN]\)，质量 \(A\ne0\)，总绝对值 \(S=\sum|w_j|\)，对数和为零。记 \(B=\sum w_j h_j\)。若 \(S\ll |A|\log N,\ S=o(N)\)，则
\[
 \log\operatorname{den}(B)\gg N.
\]
因此[固定区间边界构造](gamma_tree_boundary_scale_zh.md)中即使重新安排所有节点及系数，只要保持上述成本量级就仍有指数分母。

令 \(W(t)=\sum_{j>t}w_j+w_t/2\)，非整数位置约定权重为零。取 \(F(t)=\sum_{m\ge1} W(mt)/m\)。对 \(N\le t\le CN\) 两者一致为 \(O_C(S)\)，总变差亦为 \(O_C(S)\)。由 Möbius 反演及对数和，
\[
 |A|\log N=\left|\int_N^{CN}W(t)\frac{dt}{t}\right|
 \ll_C N^{-1}\int_N^{CN}|F(t)|dt .
\]
设 \(E=\max_{N\le x\le CN}|\vartheta(x)-x|\)，其中 \(\vartheta(x)=\sum_{p\le x}\log p\)。有界变差求和给出
\[
 N|A|\log N\ll_C \sum_{N<p\le CN}|F(p)|\log p+S(E+\log N).
\]
对跳点半权，单独补差不超过 \(O_C(S\log N)\)。对每个相应素数有 \(pB\equiv F(p)\pmod p\)，且 \(F(p)\) 分母整除固定的 \(2\operatorname{lcm}(1,\ldots,\lfloor C\rfloor)\)。由 \(S=o(N)\) 得 \(F(p)\ne0\) 时 \(p\mid\operatorname{den}(B)\)。因此
\[
 \log\operatorname{den}(B)+E+\log N\gg_C N|A|\log N/S .
\]
由素数定理 \(E=o(N)\)，即得结论。

## 短区间估计

若 \(S=o(N)\) 且 \(S/|A|\le N^{13/30-\epsilon}\)，有
\[
 \log\operatorname{den}(B)\gg_C N|A|\log N/S.
\]
取 \(H=N^{17/30+\epsilon/2}\)。由 [Guth 与 Maynard 推论 1.3](https://arxiv.org/pdf/2405.20552#page=3)，对 \(N\le t\le CN\) 有 \(\vartheta(t+H)-\vartheta(t)\gg H\)。用区间中素数处的 \(|F(p)|\) 加权平均估计 \(|F(t)|\)，再加该段的总变差。积分得
\[
 \int_N^{CN}|F(t)|dt\ll_C \sum_{N<p\le CN}|F(p)|\log p+HS.
\]
最后一项为 \(o(N|A|\log N)\)，故结论成立。

还有一个不要求消对数的结论。若 \(S=o(N^{13/15-\epsilon}|A|)\) 且 \(S=o(N)\)，则
\[
 \log\operatorname{den}(B)\gg_{C,\epsilon} N^{13/15-\epsilon}.
\]
对 \(N/2<t<N\)，有 \(W(t)=A\)。取 \(H=N^{2/15+\epsilon/2}\)，由同文推论 1.4，对除去 \(o(N)\) 个整数 \(t\) 以外的各点，所有 \(1\le d\le2C\) 的 \(dt\) 右侧 \(H\) 内均有素数。又各段 \([dt,dt+H]\) 上 \(F\) 的变差之和对 \(t,d\) 总计为 \(O_C(HS)=o(N|A|)\)。因此对 \(\gg N\) 个 \(t\)，Möbius 反演迫使至少一个这样的素数有 \(F(p)\ne0\)。每个素数只被计 \(O_C(H)\) 次，且 \(p>N/2\) 的同余提升仍成立，即得结论。

同一证明实际上给出
\[
 \boxed{\log\operatorname{den}(B)\gg_{C,\epsilon}N}
\]
在上述第二组条件下成立，仍无须消去对数。因为推论 1.4 给出的通常区间里，素数对数和至少为常数乘 \(H\)。对 \(\gg N\) 个 \(t\)，所有相关区间上的总变差小于 \(|A|/(2\sum_{d\le2C}1/d)\)，并且都具有正常的素数密度。由反演至少存在一个 \(d\)，使 \(|F(dt)|\ge |A|/\sum_{d\le2C}1/d\)。该区间上的**每个**素数都满足 \(F(p)\ne0\)。于是按重数统计的对数贡献为 \(\gg NH\)，每个素数至多重复 \(O_C(H)\) 次，结论成立。

## 可允许任意大系数的稀疏版本

令 \(J\) 是非零权重数目。若 \(J\le N^{13/15-\epsilon}\)、\(J\log(2+S)=o(N)\) 且 \(A\ne0\)，仍有 \(\log\operatorname{den}(B)\gg_{C,\epsilon}N\)。

沿用 \(H=N^{2/15+\epsilon/2}\)。舍去所有使任意一个 \([dt,dt+H]\) 含 \(F\) 跳点的整数 \(t\)，至多损失 \(O_C(JH)=o(N)\) 个点。其余通常区间中仍得到素数对数和 \(\gg N\)，且 \(F(p)\ne0\)。在所有选中素数处 \(F\) 至多有 \(O_C(J)\) 个不同非零有理值。各值分子的绝对值至多 \(O_C(S)\)，故即便 \(S\) 很大，满足 \(F(p)\equiv0\bmod p\) 的例外素数对数和也只有 \(O_C(J\log(2+S))=o(N)\)。这就给出结论。

## 利用短区间的下界筛

以上证明只需素数个数下界。[贾朝华定理](https://matwbn.icm.edu.pl/ksiazki/aa/aa76/aa7613.pdf#page=1)给出对固定充分小 \(\eta>0\)，除去 \(o(X)\) 个整数 \(x\in[X,2X]\) 外，\((x,x+x^{1/20+\eta}]\) 内素数对数和 \(\gg X^{1/20+\eta}\)。因各 \(dt\) 与 \(N\) 可比，可用同一 \(H=C' N^{1/20+\eta}\) 覆盖全部这些区间。因此上述指数分母结论在以下任一条件下成立，\(A\ne0\)，\(\epsilon>0\) 固定。
- \(S=o(N),\ S/|A|\le N^{19/20-\epsilon}\)。
- \(J\le N^{19/20-\epsilon},\ J\log(2+S)=o(N)\)。

同样，[固定倍数区间的质量估计](gamma_tree_band_mobius_zh.md)中可将 \(2/15\) 换成 \(1/20\)。从而若高度为 \(N^{o(1)}\)、对数和为零、有整数调和值且无穷多次质量非零，则 \(\gamma\) 有理或无理性指数至少为 \(1+(177/100)\cdot20=182/5\)。

## 缓慢扩大支集

设 \(2\le C\le(\log N)^a\)，\(a\) 固定。若 \(A\ne0,\ J\le N^{19/20-\epsilon}\)，且
\[
 CJ(\log(2+S)+C)=o(N/\log(2C)),
\]
则 \(\log\operatorname{den}(B)\gg_{a,\epsilon}N/\log(2C)\)。

取 \(\theta=1/20+\eta\) 且 \(0<\eta<\epsilon\) 足够小，令 \(H_d=2(dN)^\theta\)，\(1\le d\le 2C\)。贾朝华定理的例外数为 \(O_B(dN/\log^B N)\)，可取 \(B>2a+2\)，故仍能同时保证全部区间有 \(\gg H_d\) 的素数对数和。跳点至多 \(2CJ\)，每个跳点排除 \(O(\sum_d(1+H_d/d))\) 个 \(t\)，总计 \(o(N)\)。对余下各 \(t\) 选一个 \(F(dt)\ne0\) 的 \(d\)，区间内素数按 \(\log p/H_d\) 计重，总和 \(\gg N\)。每个素数至多贡献 \(O(\log p\sum_d(1/H_d+1/d))=O(\log p\log(2C))\)。各个 \(F(p)\) 的分子对数为 \(O(C+\log(2+S))\)，例外素数的损失仍可忽略。这里 \(p^2>CN\) 最终成立。

特别地，若采用[切比雪夫构造](gamma_tree_chebyshev_sharp_zh.md)的缓慢增长阶数，且 \(A\ne0\)，则最后实现整数调和值的解不可能只用 \(N^{19/20-\epsilon}\) 个非零坐标。因为该构造的支集上界比率至多 \(\exp(O(n^3\log(2n)))=(\log N)^{o(1)}\)，总成本对数为 \(O(n\log N)\)。
