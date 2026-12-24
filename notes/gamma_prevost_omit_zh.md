# 删去一素数的无对数有理逼近

取 \(S=\{p:p\le X\},\ k=|S|,\ Q=\prod_{p\in S}p\)。对 \(k\ge2\) 记
\[
 A_Q=\sum_{p\in S} T_{S\setminus\{p\}}(1)-(k-1)T_S(1).
\]
由[互素调和和](gamma_prevost_sieve_zh.md)，每个 \(\log p\) 正好消去，故 \(A_Q\in\mathbb Q\)，总权重为 1。

令 \(C=\sum_{e\ge1}\mu(e)e R(e)>0\)，则
\[
 A_Q-\gamma\sim-\frac{\mu(Q)C}{\varphi(Q)}\sum_{p\le X}p,\qquad
 \log\operatorname{den} A_Q\sim Q .
\]
其中 \(\sim\) 表示两边之比趋于 1。第一式来自
\[
 \mu(Q)\varphi(Q)(A_Q-\gamma)
 =-\sum_{p\le X}(p-1)\left(C_{Q/p}(1)-\frac{\varphi(Q/p)}{12(Q/p)}\right)
 -(k-1)\left(C_Q(1)-\frac{\varphi(Q)}{12Q}\right).
\]
因 \(|C_Q(1)-C_{Q/p}(1)|\ll p^{-3}\)，而 \(\varphi(Q/p)/(Q/p)\le2\varphi(Q)/Q\)，结论成立。

## 分母

对任意固定 \(0<\delta<1\)，取 \(\delta Q<l<Q\) 的素数，写 \(h=\lfloor Q/l\rfloor\)。当 \(X\) 充分大，\(h<X\)，在 \(1,\ldots,h\) 中只有 1 与 \(Q\) 互素。由容斥或直接展开
\[
 \frac{\varphi(Q)}Q l A_Q
 \equiv 1-k+\sum_{p\le h}\frac{p-1}p
 \sum_{\substack{1\le t\le h/p\\(t,Q/p)=1}}\frac1t\pmod l .
\]
右边除 \(1-k\) 外只取决于有界的 \(h\)，因为内层只剩 \(p\) 的非负次幂。故清除固定分母后得到绝对值介于 1 与 \(O_\delta(k)\) 的整数。每个这样的 \(l\) 都进入既约分母。反向上界由 \(\operatorname{den} A_Q\mid\varphi(Q)L_Q\) 得到。用素数定理后令 \(\delta\downarrow0\)。

这种组合从两个方向逼近 \(\gamma\)，且相邻素数层有相反的误差符号。分母的增长超过误差倒数，尚不能据此证明无理性。

