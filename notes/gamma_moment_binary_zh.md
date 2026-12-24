# 二次幂同余与小分母的间距

取[分块逼近](gamma_moment_block_error_zh.md) \(Y_n\)，包括 \(Y_0=-2\)。对任意 \(r\ge0,\ h\ge1\)，有
\[
 v_2(Y_{r+h}-Y_r)\ge v_2(h)-1.
\]
特别地 \(d_{2^j}\gg2^j\)，故沿二次幂不能令清分母后的误差趋零。

## 差分证明

记 \(x=t^2,\ R_n(x)=P_{2n}(t)/P_{2n}(0)\)。由三项递推消去奇数阶，
\[
 \Delta R_n=v_n\Delta R_{n-1}-x u_n R_n,\quad
 u_n=(2n+1)^{-2},\quad v_n=4n^2u_n.
\]
在 \(n=0\) 取 \(\Delta R_{-1}=0\)。令 \(J=(2,x)\subset\mathbb Z_{(2)}[x]\)。则 \(\Delta^j R_n\in J^j\)。事实上 \(\Delta^l u_n,\Delta^l v_n\in2^l\mathbb Z_{(2)}\)，因对 \(2n\) 作幂级数展开后 \(l\) 次差分消去低次项。对上式作 \(j-1\) 次差分，使用
\[
 \Delta^d(fg)_n=\sum_{l=0}^d\binom dl(\Delta^l f)_n
 (\Delta^{d-l}g)_{n+l}.
\]
除 \(v_n\Delta^j R_{n-1}\) 外，均由低阶归纳属于 \(J^j\)。剩余一项由对 \(n\) 的归纳处理，起始 \(v_0=0\)。

因 \(m_k\) 是 \((k-1)!\) 的倍数，且 \(v_2((k-1)!)=k-1-s_2(k-1)\)，其中 \(s_2\) 为二进制数位和，对 \(j\ge1\) 有
\[
 v_2(\Delta^j Y_n)\ge j-1-\lfloor\log_2 j\rfloor .
\]
这里 \(k\le j\) 时 \(s_2(k-1)\le\lfloor\log_2 j\rfloor\)，\(k>j\) 则用阶乘整除。由 Newton 公式和 \(v_2\binom hj\ge v_2(h)-v_2(j)\)，得所述结论。

## 分母

\(Y_n\) 的分母为奇数。若 \(Y_m\ne Y_n\)，则
\[
 d_m d_n |Y_m-Y_n|\ge 2^{v_2(n-m)-1}.
\]
取 \(m=0,\ n=2^j\) 即得首个应用。更一般地，若 \(n\) 充分大，\(m>n\)，并且两下标均满足 \(d_l|\gamma-Y_l|\le1\)，则误差与单调性给出
\[
 2^{v_2(m-n)}\ll \log^2 m .
\]
确实 \(d_n d_m(Y_m-Y_n)\le d_m\)，而 \(d_m\ll \log^2 m\)。因此在 \([N,2N]\) 内所有这类下标在模某个 \(O(\log^2 N)\) 的二次幂下互不相同。
