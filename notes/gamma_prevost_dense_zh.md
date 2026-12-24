# 控制卷积主项时分母也能接近通用上界

取[线性差分](gamma_prevost_linear_zh.md)中的 \(k=\lfloor K/\log K\rfloor\)，\(r=6k\)，\(B_K=\mathrm B(K,k+1)\)。相同证明仍成立，极限参数 \(\tau=0\)。在 \(S\gamma=A\) 的假设下，可以取支撑在 \([1,12K]\) 上的整数权重 \(W\)，使
\[
 S(W)=S,\quad A(W)=A,\quad L_p(W)=0,\qquad
 SA-A(W^{*2})=(7/2+o(1))B_K^2,
\]
同时
\[
 \log\operatorname{den} A(W^{*2})=(144+o(1))K^2 .
\]
这里 \(A(W)=\sum w_i H_{i-1}\)，\(L_p(W)=\sum w_i v_p(i)\)。

## 保持主项

令 \(L=\lceil K/\sqrt{\log K}\rceil\)，对 \(L+r+1\le m\le6K\) 取
\[
 U_m=\Delta^r V_{m-r-1},\qquad W=P+Z+\sum_m t_m U_m,\qquad
 0\le t_m\le\lfloor\log K\rfloor .
\]
所有修正保持线性投影。由[差分范数估计](gamma_prevost_integer_zh.md)，总修正的 \(B\) 范数至多 \(K^{O(1)}(Cr/L)^r\)。全部权重绝对值之和至多 \(e^{O(k)}\)。由[混合项界](gamma_prevost_square_zh.md)，平方误差改变至多
\[
 e^{O(k)}(Cr/L)^r=\exp(-3k\log\log K+O(k))=o(B_K^2),
\]
因为 \(\log B_K=-k\log\log K+O(k)\)。

## 最高下标

对 \(16L^2<p<4(6K-3)^2\) 的素数，取
\[
 m=\lfloor\sqrt p/2\rfloor,\qquad l=\lfloor p/(4m)\rfloor+1 .
\]
则 \(m<l\le m+3\)，且
\[
 4(m-1)l\le4m(l-1)<p<4ml<2p .
\]
每个 \(U_m\) 最高下标为 \(2m\)，系数为 \(-d_{m-1}\)，其他下标至多 \(2(m-1)\)。因此 \(p A(W^{*2})\bmod p\) 中 \(t_mt_l\) 的系数为 \(2d_{m-1}d_{l-1}\ne0\bmod p\)。这里 \(p^2>144K^2\)，且每个 \(d\) 的两因子都小于 \(p\)。

让各 \(t_m\) 独立均匀取值。二次多项式为零的概率至多 \(2/(\lfloor\log K\rfloor+1)\)。由期望和素数定理，某组参数使分母对数至少 \((144-o(1))K^2\)。上界由 \(L_{144K^2}\) 给出。这个结论是可选性，未对每组权重给出同一下界。

