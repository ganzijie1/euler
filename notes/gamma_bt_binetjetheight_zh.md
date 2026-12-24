# 限制系数高度时的端点估计

沿用[较短区间](gamma_bt_binetbandjet_zh.md)的条件。固定 \(1<\beta\le\alpha,\ N=\lceil d^\alpha\rceil,\ T=\lceil d^\beta\rceil\)，令 \(\epsilon>0\) 足够小，特别取 \(3\epsilon<\beta-1\)。则同一构造可以达到
\[
 \log\sum_i|w_i|=O_{\alpha,\epsilon}(T),\qquad
 0<|b\gamma-\sum_i w_i h_i|
 \le d^{(3-\alpha-\beta+3\epsilon)d}e^{O_{\alpha,\epsilon}(d)} .
\]
这是上界，调和值分母仍未受控。以下验证在文中使用的绝对值估计下，临界直线为 \(\alpha+\beta=3\)。

## 带步长的降次

令 \(s=\lceil N/T\rceil\)，虚拟尺度 \(Y\) 改为第一处 \(2^K M\ge N^2/(sd)\)。对 \(m\ge N\)，若 \(m\le2N\) 无需降次，否则写
\[
 x^m=x^{N+r}(x^s)^l,\qquad 0\le r<s .
\]
按[降次引理](gamma_bt_binetjet_zh.md)中的频率插值，直接对 \(u^l\) 用频率上限 \(n=\lfloor(N-r)/s\rfloor\asymp T\)，其中 \(u=x^s\)。误差至多 \(e^{O(d)}(ld/n^2)^d\le e^{O(d)}(msd/N^2)^d\)。导数保持性由复合后零点重数不减得到。所得 \(u\) 多项式一致范数至多 \(e^{O_\alpha(d\log d)}\)，频率不超过 \(n\)，由 Chebyshev 展开知系数绝对值和至多 \(e^{O_\alpha(T)}\)。乘回 \(x^{N+r}\) 不增加该量。

因而实解的总多项式一致范数至多 \(e^{O_{\alpha,\epsilon}(d)}(sd^2/N^2)^d\)，系数绝对值和至多 \(e^{O_{\alpha,\epsilon}(T)}\)。

## 只取整前 \(2d\) 阶

各块记支撑区间为 \([A,B]\)，\(L=B-A\gg N/H,\ H=\lfloor d^\epsilon\rfloor\)。在原取整引理中，只对 \(d<k\le2d\) 逐阶取整。以
\[
 \left(\frac{1-T_l(2x^s-1)}{2sl^2}\right)^k,\qquad
 l=\lfloor L/(sk)\rfloor
\]
作为调整方向，仍先去掉 \(x^A\)。它在 1 处的首个 Taylor 项为 \((1-x)^k\)。范数至多 \((4sk^2/L^2)^k\)，系数绝对值和至多 \(e^{O(T)}\)，因为按 \(x^s\) 的次数只有 \(O(T)\)。

第 \(2d\) 阶后将剩余项写成 \((1-x)^{2d+1}\) 乘实多项式，将后者的幂基系数直接取整。乘回 \(x^A\) 后这一过程的范数误差至多
\[
 (L+1)\max_{[0,1]}x^A(1-x)^{2d+1}
 \le e^{O_\alpha(d)}(d/L)^{2d},
\]
系数改变量绝对值和至多 \((L+1)2^{2d+1}\)。所以即使中间的辅助变量很大，实际多项式的总系数改变量仍受控。加入比例块的 \(H^d\) 因子后，一致范数为
\[
 \|Q\|_\infty\le e^{O_{\alpha,\epsilon}(d)}H^{3d}(sd^2/N^2)^d .
\]
最后保证非零的素数方向改取 \(k=\lfloor T/2\rfloor\)，因为 \(x^{B-k}(1-x)^k\) 在 \(B>2N\) 时范数至多 \(e^{-\Omega(T)}\)。代入 Binet 公式即得断言。

## 反向估计

若同样支撑的整数 \(Q\) 满足 \(|Q^{(d)}(1)|\ge d!\)，且系数绝对值和至多 \(e^{CT}\)，则
\[
 \frac{d!}{(2\pi)^{d+1}}\int_0^1|Q(x)|\,dx/x
 \ge d^{(3-\alpha-\beta)d}e^{-O_{C,\alpha}(d)} .
\]
事实上用每个单项式的二项分布展开，超过 \(J=\lceil C_1\sqrt{NT}\rceil\) 的频率的系数绝对值和至多 \(2\exp(CT-J^2/(16N))\)。取 \(C_1\) 足够大，即使乘以 \(e^{O_\alpha(d\log d)}\) 也趋于零。由端点导数公式，这部分对第 \(d\) 阶 Taylor 系数贡献为 \(o(1)\)。保留部分的每个 Chebyshev 系数绝对值至多 \(2\|Q\|_\infty\)，故
\[
 1-o(1)\le 2(J+1)4^d\binom{J+d}{2d}\|Q\|_\infty .
\]
按前篇由 Markov 不等式转为积分下界即得。这里没有对原振荡积分取反向估计。
