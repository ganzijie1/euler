# 单尺度上末端的素数与分母

对整数向量 \(w\) 记 \(N=\max\{n:w_n\ne0\}\to\infty\)，\(H=\sum|w_n|\)。取任意固定 \(\delta>0\)，若 \(L\ge N^{17/13+\delta}\)，则
\[
 \log\operatorname{den}\left(\sum w_n h_{Ln}\right)\ge (1-o(1))L-\log H .
\]
对 \(p\in(L(N-1),LN)\)，只有最后一项的调和数含 \(1/p\)，且 \(p\) 不整除 \(LN\)，故 \(pY_L\equiv w_N\bmod p\)，于是所有这些素数都整除 \(\operatorname{den}(Y_L)w_N\)。

这里用 [Guth–Maynard 推论 1.3](https://arxiv.org/pdf/2405.20552#page=3)。置 \(x=L(N-1)\)，则 \(L\ge x^{17/30+\epsilon}\)，其中 \(\epsilon>0\) 充分小。若 \(L\le x^{0.99}\) 可直接应用。若更大，把区间等分为 \(\lceil2L/x^{0.99}\rceil\) 份并在各份应用同一结果。得到素数对数和为 \((1+o(1))L\)。

还有一个允许小 \(L\) 的版本。若 \(L\ge N^{2/13+\delta}\)，设
\(s=\#\{N/2+1<j\le N:\sum_{i\ge j}w_i\ne0\}\)，则
\[
 \log\operatorname{den}(Y_L)
 \ge (s-o(N))L/3-s\log H .
\]
事实上在每个 \(((j-1)L,jL)\) 中同一论证给出尾和模 \(p\)。由上述论文推论 1.4，长度 \(y=\lfloor L/2\rfloor\) 的短区间在 \(X\asymp NL\) 处，除 \(o(NL)\) 个整数起点外均给出渐近的素数计数，因为 \(y\ge X^{2/15+\epsilon}\)。上限超出 \(X^{0.99}\) 时用第一段的等分办法。每个整段有至少 \(L/3\) 个合格位置可作为候选起点，故除 \(o(N)\) 个整段外都可找到一个有渐近式的子段。在这些子段上素数对数和至少为 \(L/3\)。逐段扣除至多 \(\log H\) 后即得。

