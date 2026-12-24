# 分开两个 Euler 截断后对最低次数的限制

沿用[有限变换](gamma_cotangent_euler_zh.md)和[大素数条件](gamma_cotangent_logmass_zh.md)的记号。用 \(H\) 项逼近 \(\eta'(0)\)，用 \(2D\) 项逼近每个 \(\eta'(-d)\)。设 \(P\) 是次数至多 \(D\) 的整数值奇多项式，\(2A\) 是非零整数，且
\[
 -A\log 2+2A\sum_{i\le H} e_{H,i}\log i
 -\sum_{i\le 2D} e_{2D,i}P(i)\log i=0.
\]
若 \(0.045D\le H\le(1.5-\delta)D\)，固定 \(\delta>0\)，则
\[
 \max\left\{|A|r'_H(0),\ \sum_d |b_d\eta(-d)|3^{-d}\right\}
\]
随 \(D\) 至少指数增长。这里 \(r_L=\eta-E_L\)。这限制了逐项估计的方法。带符号余项的实际大小仍需另行分析。

## 最低次数的代价

反设存在子列使上式至多 \(\exp(o(D))\)，并取子列使 \(H/D\to h\)。由积分在 \([\log H,\log H+1]\) 的贡献，
\(r'_H(0)\gg 2^{-H}/(H\log H)\)，故 \(\log|2A|\le(h\log2+o(1))D\)。每个固定次数的系数均至多 \(\exp(o(D))\)。

记最低次数为 \(d\)。每个素数 \(\max(D,H)<q\le2D\) 都给出 \(P(q)=0\)。因 \(P\) 为奇多项式且系数在 \(q\) 处整，\(v_q(b_d)\ge2\)。另一方面
\[
 v_p(b_d)\ge-\sum_{a\ge1}\min(d,\lfloor D/p^a\rfloor).
\]
事实上，展开 \(\binom Xk=(-1)^{k-1}(X/k)\prod_{i<k}(1-X/i)\)，每项分母为 \(d\) 个不同整数的乘积，再用整数值多项式的二项式展开。对固定 \(d\)，分母上界的对数为 \(\sum_{j=1}^d\psi(D/j)=(H_d+o(1))D\)。由 \(2(2-\max(1,h))>1\)，排除 \(d=1\)。

若 \(h\le1\)，考虑固定的 \(d\le27\) 及
\(\max(H,D/(d+1))<q\le D\)。令 \(m=\lfloor2D/q\rfloor,\ t=\lfloor D/q\rfloor\le d\)。所有系数的赋值至少为 \(-t\)。对数消元给出
\[
 0=\sum_{j=1}^m e_{2D,jq}P(jq),\qquad
 \sum_{j=1}^m e_{2D,jq}j^d\equiv
 2^{-m}\sum_{j=1}^m(-1)^{j-1}j^d\sum_{i=j}^m\binom mi\pmod q.
\]
同余来自[二项式分块](gamma_cotangent_cutoff_zh.md)。右边在 \(2\le m\le2d+1\) 都是非零有理数，见[精确计算](../check_gamma_cotangent_split.py)，故充分大时是单位。除以 \(q^d\) 后其余次数至少多两次幂，得 \(v_q(b_d)\ge2-t\)。相对于分母界，这些素数又各贡献两次。故
\[
 H_d\ge4-2\max(h,1/(d+1)).
\]
经有限核验 \(H_d<4-2/(d+1)\)，于是 \(h\ge 2-H_d/2\)。

## 主系数的代价

只要最低次数至少为固定的 \(k\)，对 \(D/k<q\le H\)，有
\(v_q(P(jq))\ge k-\lfloor D/q\rfloor\)。
上式对数消元中 \(2A\) 的乘数 \(\sum_j e_{H,jq}\) 模 \(q\) 为 \(1/2\)，由同样的二项式分块得到。故
\[
 h\log2\ge\sum_{i=1}^{k-1}(h-1/i)_+.
\]
当 \(h\ge1\) 取 \(k=3\) 即矛盾。当 \(h<1\)，上节排除 \(d=3\)。取 \(k=\min(d,29)\)，由上节给出的界和调和数的单调性，\(h\ge\max(0.045,2-H_{k-2}/2)\)。[精确计算](../check_gamma_cotangent_split.py)逐一验证在此下端点右边已大于 \(0.694h\)，且后续斜率至少为 1。矛盾。
