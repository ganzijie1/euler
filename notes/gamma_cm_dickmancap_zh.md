# 逐阶同余需要多少精度

设 \(\beta=e^\gamma,\ \tau=\beta/4\)。考虑序列 \(A_n\) 满足
\[
 nA_n=b^n-\int_0^b t^n d\eta(t)
\]
其中 \(\eta\) 是概率测度且不在 b 处有原子。每阶允许值构成步长 \(\delta_n>0\) 的等差数列，起点可以依赖前面的值。这套规则容许原反函数序列 \(a_n\)。

## 足够稀的格唯一确定端点

若 \(\liminf n\delta_n/\tau^n>8\)，则固定充分长的原前缀后，唯一可能是原序列，且 \(b=\beta\)。

若第一次差异在 n 阶，取 \(m=\lfloor(n-2)/2\rfloor\)。对任意次数不超过 m 且 \(C(P^2)>0\) 的 P，原序列和新序列在 \(P^2,tP^2\) 上的值相同。新测度表示给出 \(C(tP^2)\ge b C(P^2)\)。故由[端点界](gamma_cm_dickmanbounds_zh.md)
\[
 b\le u_m=\beta+O(n^{-2}\log^{-2}n).
\]
取 \(B=\max(b,\beta)\)。将 \(t^n\) 换成区间 \([0,B]\) 的首一 Chebyshev 多项式，差别仅涉及已相同的低次矩。两泛函的总变差之和至多 4，故
\[
 n\delta_n\le n|A_n-a_n|\le8(B/4)^n=(8+o(1))\tau^n .
\]
这给出矛盾。序列相同时由 \((nA_n)^{1/n}\to b\) 恢复端点。

## 足够密的格允许移动端点

若 \(\limsup\delta_n^{1/n}<\tau\)，则固定任意有限原前缀后，仍能在 \(\beta\) 的某个开邻域内任选 b，包括对数为有理数的 b。选内部区间 J 的长度 \(\ell\) 满足 \(4\limsup\delta_n^{1/n}<\ell<\beta\)。由[逐阶校准](gamma_cm_dickmanperturb_zh.md)，每一步选最近允许值，在密度中所需的修正量至多
\[
 n\delta_n(2n+1)\binom{2n}n/(2\ell^{n+1}),
\]
其尾和指数衰减。该证明要求每个已经选择的前缀都能继续按规则给出非空等差数列。

## 换算为同余精度

若对 \(D_n A_n\) 指定一个模 \(M_n\) 的剩余类，则 \(\delta_n=M_n/D_n\)。由[公分母公式](gamma_cm_dickmaninverse_zh.md)，\(\log D_n=2n\log n+O(n)\)。即使指定 \(\log M_n\le(2-\epsilon)n\log n\) 的相容逐阶信息，仍能移动端点。唯一性所需的一个充分条件是 \(M_n>9D_n\tau^n/n\) 对充分大 n 成立。

这比较了任意逐阶剩余类规则的精度。原微分方程更强，它已经逐项唯一确定序列。唯一确定实数并不能决定它的对数是否有理。
