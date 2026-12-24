# 同号积分的次数限制

令 \(P=\sum c_ne_n\) 为整系数多项式，\(P(1)=0,\ P\le0,\ S=\sum n c_n>0\)，且所有素数对数系数为零。设 \(n\le N,\ \sum|c_n|\le N^B\)，其中 \(B>0\) 固定。则
\[
 A-S\gamma\gg_B\frac{S}{N^2\log N}.
\]
这里不需要 \(A\) 为整数。

## 对数关系

令 \(F(t)=-e^{-t}P(e^{-t})\ge0\)，则 \(F(0)=0,F'(0)=S\)。分部积分与 Frullani 公式给出
\[
 \int_0^\infty \frac{F(t)-St e^{-Nt}}{t^2}\,dt
 =\int_0^\infty\frac{\sum n c_n e^{-nt}-Se^{-Nt}}t\,dt+S
 =S(1+\log N).
\]
记 \(E=A-S\gamma=\int_0^\infty F(t) B(e^{-t})\,dt\)，其中函数 \(B(x)\) 与指数常数 \(B\) 分开理解。对 \(0<t\le1\)，\(B(e^{-t})\gg1\)，而 \(t\ge1\) 时 \(B(e^{-t})\gg t^{-2}\)。因此取 \(h=1/(N\log N)\)，上式在 \(t\ge h\) 部分的贡献至多 \(O(E/h^2)\)。

## 靠近零点

取 \(L=(\log N)/N\)。在 \([0,L]\) 上以次数 \(d=\lceil C_B\log N\rceil\) 的 Taylor 多项式 \(R\) 逼近 \(F\)。由 \(nt\le\log N\) 和 Taylor 余项，\(C_B\) 充分大时
\[
 \|F-R\|_\infty+\|F''-R''\|_\infty\le N^{-12}.
\]
例如二阶导数余项至多 \(N^{B+2}(\log N)^{d-1}/(d-1)!\)。Markov 不等式给出
\(\|R'\|_\infty\le2d^2\|R\|_\infty/L\)，故在最大绝对值处的一侧至少长度 \(L/(4d^2)\) 上绝对值保持一半。于是
\[
 \|R\|_\infty\ll_B h^{-1}(E+N^{-12}),\qquad
 \|F''\|_\infty\ll_B h^{-3}(E+N^{-12}).
\]
第二式再用两次 Markov 不等式。在 \(0<t<h\) 上，分子绝对值至多
\(t^2(\|F''\|_\infty/2+SN)\)。整个积分不超过
\[
 O_B((E+N^{-12})/h^2)+O(SNh).
\]
因 \(S\) 为正整数，余项可吸收，得到结论。

## 与构造比较

当 \(A=2a,S=2b,\ a-b\gamma\asymp1/b\) 时，必须有 \(N\gg_B b/\sqrt{\log b}\)（若 \(N>b\) 则已满足）。[严格符号构造](gamma_residue_strict_zh.md)在给定这种整数对时达到 \(N\ll b\sqrt{\log b}\)，两者只差一个对数因子。
