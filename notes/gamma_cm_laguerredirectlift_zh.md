# 直接逼近欧拉常数时的第二层素数条件

沿用[正矩公式](gamma_positive_laguerre_zh.md)的 \(p_n,Q_n\)，固定奇素数 \(\ell\)，写 \(n=d\ell+r,\ 1\le d<\ell,\ 0\le r\le\ell-2\)。令
\[
 V_0=0,\quad V_1=2,\qquad
 V_j=2jV_{j-1}-(j-1)^2V_{j-2}+2Q_{j-1}-2(j-1)Q_{j-2}.
\]
若 \(H_d\not\equiv0\bmod\ell\)，且既约分母 \(\operatorname{den}(p_n/Q_n)\) 不含 \(\ell\)，则
\[
 Q_r\equiv0\pmod\ell,\qquad
 p_r+2H_d(Q_r/\ell+dV_r)\equiv0\pmod\ell.
\]
第一条由[调和数约分公式](gamma_cm_laguerrepairedfull_zh.md)的同样展开得到 \(\ell p_n\equiv 2H_dQ_r\)。第二条涉及 \(Q_r\) 模 \(\ell^2\) 的取值。

## 分块递推

设 \(a=d\ell\)，定义 \(F_0(t)=1,\ F_1(t)=2(t+1)\)，用
\[
 F_j(t)=2(t+j)F_{j-1}(t)-(t+j-1)^2F_{j-2}(t)
\]
递推。于是 \(F_r(0)=Q_r,\ F'_r(0)=V_r\)。由 [\(p_j\) 的求和式](gamma_cm_laguerrepairedfull_zh.md) 有 \(p_{a-1}=1/a^2+O_\ell(1/\ell)\)，其中 \(O_\ell(1/\ell)\) 指赋值至少为 \(-1\)。又 \(p_a=2H_d/\ell+O_\ell(1)\)。对 \(j=1\) 的递推，\(-a^2p_{a-1}\equiv-1\pmod\ell\)，对应 \(p_1-2p_0-1/4=-1\)。其后各步的非齐次项均可模 \(\ell\) 代入。由归纳得
\[
 p_{a+r}\equiv F_r(a)p_a+p_r-Q_r\pmod\ell .
\]
若 \(Q_r\equiv0\)，代入 \(F_r(a)\equiv Q_r+d\ell V_r\bmod\ell^2\) 即得 \(p_n\bmod\ell\) 的公式。由于 \(Q_n\equiv Q_r\bmod\ell\)，必要条件得证。

同理 \(Q_n\equiv F_r(a)Q_a\bmod\ell^2\)，所以当 \(Q_r/\ell+dV_r\not\equiv0\bmod\ell\) 时 \(v_\ell(Q_n)=1\)，第二条也是消去该素数的充分条件。

[精确分数检验](verify_gamma_laguerredirectlift.py)覆盖 \(n\le600\) 且 \(Q_r\equiv0\) 的 331 个位置（含调和和可能为零的情形），其中 9 个位置 \(p_n\) 的分子被该素数整除。
