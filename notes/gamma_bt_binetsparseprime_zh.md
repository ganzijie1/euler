# 加倍关系与少量素数平方尺度

对有限支撑整数权重，写 \(A_j=\sum_n w_n(H_{jn}-1/(2jn))\)，\(a=A_1\ne0\)。令 \(T\) 为有限正整数集，假定 \(A_{2n}-A_n\) 在 \(n\in T\) 时等于同一有理数。对任意素数 \(p\) 置
\[
 r_p=\#\{n\in T:pn\in T\},\qquad D_p=A_{p^2}-2A_p+a.
\]
下面的约束只在 \(r=r_p>0\) 时使用。置
\[
 h_p=2r-\lfloor\log_p(2r)\rfloor,\quad
 e_p=\max_{1\le i\le r}v_p(4^i-1),\quad k_p=h_p-e_p .
\]
则有
\[
 v_p\big(p^2D_p-(p-1)^2a\big)\ge k_p .
\]
特别地，若 \(D_p=0\)，则 \(v_p(a)\ge k_p\)。若 \(v_p(a)<k_p\)，则 \(D_p\ne0\) 且 \(v_p(D_p)=v_p(a)-2\)。

## 证明

沿用[加法公式中的级数](gamma_bt_binetadditive_zh.md)，有 \(G(n^2)=pA_{pn}-A_n\)，系数 \(c_i\) 满足 \(c_0=0\) 及 \(v_p(c_i)\ge 2i-\lfloor\log_p(2i)\rfloor\) 对 \(i\ge1\) 成立。记共同加倍差值为 \(b\)。则 \(G(4X)-G(X)-(p-1)b\) 在这 \(r\) 个平方节点上取零。按原文的首一多项式取余论证，其全部系数均在 \(p^{h_p}\mathbb Z_p\)。由此 \(G(1),G(p^2)\) 均在 \(p^{k_p}\mathbb Z_p\)。直接展开
\[
 pG(p^2)-(2p-1)G(1)=p^2D_p-(p-1)^2a
\]
即得。此处没有要求 \(p^2\in T\)。

## 稀疏补充行

取 \(T=[1,V]\cap\mathbb Z\)，对每个 \(p\le V\) 要求 \(D_p=0\)，则
\[
 \log|\operatorname{num}a|\ge 2V\log V-O(V).
\]
事实上 \(r_p=\lfloor V/p\rfloor\)，如[后段估计](gamma_bt_binettail_zh.md)所示 \(\sum h_p\log p=2V\log V+O(V)\)。对 \(p\le\sqrt V\)，用 \(e_p\log p\le(p-1)\log4+\log V\)，其中 \(e_2=0\)，总损失 \(O(V)\)。对较大的素数直接用 \(e_p\log p\le (V/p)\log4\)，由 \(\sum_{\sqrt V<p\le V}1/p=O(1)\) 得同样的总损失。相较只用前 \(M=2V\) 行的[加法估计](gamma_bt_binetadditive_zh.md)，主项从 \(\tfrac12 M\log M\) 增至 \(M\log M\)。所补行数至多 \(\pi(V)\)，最大下标可达 \(V^2\)。

若不补这些行，仍能读出固定非零 \(a\) 的代价。因 \(4^i-1<p^i\) 对 \(p\ge5\) 成立，故 \(e_p\le r-1\)，而 \(\lfloor\log_p(2r)\rfloor\le r-1\)，于是 \(k_p\ge2\)。对每个 \(5\le p\le V\) 且 \(v_p(a)=0\) 的素数均有 \(v_p(D_p)=-2\)。同时 \(G(1)\equiv0\bmod p\) 强制 \(v_p(A_p)=-1\)，继而 \(v_p(A_{p^2})=-2\)。所以这些新增行的公分母至少含有所有相应的 \(p^2\)，对固定 \(a\) 其对数至少为 \(2V-o(V)\)。

## 直接用于小误差时的限制

上面的 \(p^2\) 分母因子只用到 \(G(1),G(p^2)\) 的整除性达到一次，这由原始级数已经成立。加倍条件额外提供的是随节点数增长的高次同余。

[精确零空间检验](verify_gamma_bt_binetsparseprime.py)对两个连续集和一个稀疏集分别施加和不施加平方条件，用有理零空间基清分母产生整数权重，共检查 114 个权重与素数的配对。

若原权重质量一且对数和为零，记 \(E\) 为其 Binet 核绝对积分，\(Q\) 为 \(A_n,A_{2n}\ (1\le n\le V)\) 与 \(A_{p^2}\ (p\le V)\) 的公分母。由各行误差至多为 \(E\)，\(4QE<1\) 将强制全部加倍差相等且 \(D_p=0\)。因此固定非零 \(a\) 后，对充分大的 \(V\) 必有 \(4QE\ge1\)。这里没有从有理假设推出小公分母。并且若加倍差非零，[加倍差本身的分子下界](gamma_bt_binettail_zh.md)已经对前一批行给出了限制。
