# 奇数参数提升的实极限与有限处极限

在[连接公式](gamma_quantum_bessel_connection_zh.md)中取奇数 \(N=2h+1\)，记
\[
 V_N(x)=Y_{h+1}(x/N),\qquad W_N(x)=e^{x/N}L_h(-2x/N).
\]
则二者均满足 \(D_x^2 y=(x+x^2/N^2)y\)。在 0，\(W_N(0)=1\)，而
\[
 V_N(x)=-\log x-\gamma-T_N+o(1),\qquad
 T_N=H_h+\log(2/N).
\]
由中点调和和展开 \(T_N=\gamma+1/(6N^2)+O(N^{-4})\)。

## 实轴上整条解的极限

令 \(v=(1+2u)/N\)，则
\[
 V_N(x)=\int_{1/N}^{\infty}e^{-xv}
 \left(\frac{Nv-1}{Nv+1}\right)^h\frac{dv}{v+1/N}.
\]
对 \(N\ge3\) 幂次项至多为 \(\exp(-1/(3v))\)，由 \(\log(1-r)\le-r\) 即得。故在 \(\Re x>0\) 的紧集上
\[
 V_N(x)\to\int_0^\infty e^{-xv-1/v}\frac{dv}{v}
 =2K_0(2\sqrt x),\qquad W_N(x)\to I_0(2\sqrt x).
\]
后者用有限和逐项比较 \(\binom hj(2/N)^j\le1/j!\)。原点的对数常数也随之趋于 \(-2\gamma\)。

## 有限处的归一化

对 \(p\ge5,\ N=p^k\)，取 \(\log_p p=0\)，定义
\[
 T_N^{(p)}=H_{(N-1)/2}+\log_p2,\qquad
 S_k=T_N^{(p)}-p^{-1}T_{N/p}^{(p)}.
\]
则 \(v_p(S_k+(1-1/p)\log_p2)\ge2k\)。令 \(U\) 为 \(1\le j<N,\ p\nmid j\) 的集合。倍乘 2 在模 \(N\) 的单位群上为置换。因此
\[
 -\varphi(N)\log_p2
 =\sum_{j\in U,\ j>N/2}\log_p(1-N/(2j)).
\]
这些 \(j\) 的倒数平方和模 \(p^k\) 为零，因为全体单位的倒数平方和由倍乘 2 后不变，且上下半段相等。故二次项被 \(p^{3k}\) 整除，三次以上也都成立。一次项经 \(j\mapsto N-j\) 变为
\[
 (N/2)\sum_{j\in U,\ j<N/2}1/j\pmod {p^{3k}} .
\]
除以 \(N/2\) 得半段单位倒数和模 \(p^{2k}\) 等于 \(-2(1-1/p)\log_p2\)。\(T_N^{(p)}\) 只补回一份对数，故仍余一份负对数。

实端相应的 \(T_N-p^{-1}T_{N/p}\to(1-1/p)\gamma\)。若把同一表达式展开，实端含 \(\log 2,\log p\)，有限处使用各自的对数。因而这两个极限没有给出一个同时在两处很小的非零有理数。
