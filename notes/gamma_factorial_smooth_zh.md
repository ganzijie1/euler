# 用高阶差分把对数中的素数限制到任意小的固定幂

固定 \(0<\epsilon<1,\ K>0\)。对 \(2\le m\le 3n\) 可以显式选取整数 \(b_i\)，使
\[
 \log m=\sum_{2\le i\le n^\epsilon} b_i\log i+O_{\epsilon,K}(n^{-K}),
 \qquad\sum|b_i|\ll_{\epsilon,K}1.
\]
这是逐个对数的局部恒等式加余差。所有因子均为正整数。

## 单步

取整数 \(k\ge 2K/\epsilon+2\)，\(\sigma=1/(2k)\)。对 \(m>n^\epsilon\)，取 \(k\) 个互素整数 \(a_i\asymp_k m^\sigma\)，可对前 \(k\) 个素数分别取刚超过 \(m^\sigma\) 的幂。置 \(A_i=\prod_{s\le i}a_s,\ A_0=1\)，取 \(1\le h_i\le A_i\)，使
\[
 h_i\equiv0\pmod{A_{i-1}},\qquad h_i\equiv-m\pmod{a_i}.
\]
对非空子集 \(S\)，令 \(M_S=m+\sum_{i\in S}h_i\)，则 \(a_{\min S}\mid M_S\)。由 \(k\) 次差分的积分公式，
\[
 \left|\log m-\sum_{S\ne\varnothing}(-1)^{|S|-1}\log M_S\right|
 \le (k-1)!\frac{\prod h_i}{m^k}
 \ll_k m^{-k/2}.
\]
右边每个 \(M_S\) 拆成 \(a_{\min S}\) 与商，二者均至多 \(m^{1-\sigma/2}\)（充分大时）。每步产生的对数数目至多 \(2^{k+1}\)。重复固定次数直到达标，误差累积仍为 \(O_{\epsilon,K}(n^{-K})\)。

## 应用

对[单位分数的两个乘积](gamma_factorial_egypt_zh.md)，用 \(K=4\) 得到素因子全不超过 \(n^\epsilon\) 的正有理数 \(\widetilde R_n^\pm\)，仍从上下夹住 \(e^\gamma\)。原始指数绝对值和为 \(O(n\log n)\)，总对数误差只增加 \(O_{\epsilon}(n^{-3}\log n)\)。高度估计仍为对数高度 \(O_\epsilon(n\log^2 n)\)，仅凭素因子变小还不能导出无理性。

[球算术检验](../check_gamma_factorial_smooth.py)对 \(2\le k\le8\) 的 140 组单步构造验证了整除性、误差符号和乘积上界。
