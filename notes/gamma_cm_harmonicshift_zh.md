# 平移差分将分母对数降至二次规模乘对数

取[临界素数首项](gamma_cm_harmonicfirst_zh.md)的假设，且 \(p\nmid B\)。对正整数 h 定义
\[
 V_h=\sum_{i=0}^h(-1)^i\binom hi
 \sum_j w_j\frac{1+pi}{1+p(i+j)}.
\]
则
\[
 \frac{V_h}{p^{h+p-1}h!}\equiv \binom{h+p-2}{p-2}B\bmod p .
\]
特别地，当 \(h\equiv0,1\bmod p\) 时，其赋值恰为 \(h+p-1+v_p(h!)\)。

## 两端公式

由简单分式，
\[
 V_h=-p^{h+1}h!\sum_j\frac{w_j j}{\prod_{i=0}^h(1+p(j+i))}.
\]
将乘积的倒数按 p 展开。第 l 项除去 \((-p)^l\) 后为所有 \(i_1\le\cdots\le i_l\) 对应的 \(\prod_{b=1}^l(j+i_b)\) 之和，是 j 的 l 次多项式，首项系数为 \(\binom{h+l}{l}\)。乘 j 后直到 \(l=p-3\) 全部被矩条件消掉。第 \(p-2\) 项用 \(\sum w_jj^{p-1}\equiv B\bmod p\)，得到首式。二项式系数的分子连续 \(p-2\) 项不含 p 倍数恰对应上述两个剩余类。

在实数端，beta 积分给出
\[
 V_h=-\int_0^1 x^{1/p}(1-x)^h P'(x)\,dx,\qquad
 |V_h|\ll(1+\log(h+1))\|P\|.
\]
为证估计，分部积分，令 \(t=-\log x\)，核的绝对值被
\[
 p^{-1}e^{-t/p}+h e^{-t}(1-e^{-t})^{h-1}
\]
控制。乘 \(1+t\) 后第一项有界。第二项在 \(t\le 2\log(h+1)\) 用 \(hx(1-x)^{h-1}\le1\)，其余用 \(h(1+t)e^{-t}\) 即得。又 \(K(t)=1/t-1/(e^t-1)\gg1/(1+t)\)。

## 分母规模

令 \(n=N+h\)。分母整除 \(D=\operatorname{lcm}_{1\le j\le n}(1+pj)\)。对任意素数 \(\ell\ne p\)，每个 \(\ell^u\le n\) 在数列中至少整除 \(\lfloor n/\ell^u\rfloor\) 项。扣除最大赋值一项后，由阶乘公式得
\[
 \log D\le\sum_{j=1}^n\log(1+pj)-\log(n!)+v_p(n!)\log p
 +\sum_{\ell^u\le n}\log\ell\le n\log p+O(n).
\]
若 \(h\equiv0,1\bmod p\)，非零分子至少为 \(p^{h+p-1+v_p(h!)}\)，故
\[
 \log\operatorname{den}(V_h)\ge(h+p-1+v_p(h!))\log p-
 \log(C(1+\log(h+1))\|P\|).
\]
取 \(h=p\lceil N/p\rceil\)，当范数至多为 N 的固定次幂时，上下界给出 \(\Theta(N\log p)=\Theta(p^2\log p)\)。取 \(h=1\) 也能保留非零首项和同样的分母上界，但下界只给出约 \(p\log p\)。
