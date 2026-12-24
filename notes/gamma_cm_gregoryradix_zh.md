# 精确的相邻分母比

取 \(n=N-1\)，沿用[统一排序](gamma_cm_gregoryhalf_zh.md)。对 \(0\le r\le n\) 记
\[
 T_r=\sum_{i=\max(1,r)}^n B_{i-r}/i,\quad
 D_r=\operatorname{lcm}_{r\le i\le n}\operatorname{den}(T_i),\quad
 D_{n+1}=1,\quad b_r=D_r/D_{r+1}.
\]
\(T_r\) 是 \(C(1-z)=z^r\) 的截断和。若已达到 \(D_r S\in\mathbb Z\)，加上一个从 \(dz^r\) 起始的整系数多项式的截断和的 \(c\) 倍，则要达到 \(D_{r+1}S_{\rm new}\in\mathbb Z\)，只须
\[
 D_r S+c d D_r T_r\equiv0\bmod b_r .
\]
\(D_rT_r\) 与 \(b_r\) 互素。当 \(d=1\) 可取 \(0\le c<b_r\)。一般情形先将旧式乘 \(\gcd(d,b_r)\) 就能求解。此规则不需要最大位置唯一。

## 每步的大小

由 \(AB=1\) 有 \(\sum_{j=0}^{n-r}T_{r+j}/(j+1)=1/r\)，在 \(r=0\) 时右端改成零。因此
\[
 b_r\mid\operatorname{lcm}(1,\ldots,n-r+1,\max(1,r)).
\]
记 \(d=n-r\)。先忽略 \(p\le Y\)，其中 \(Y\ge2\log_2 N+2\)，这些素数贡献的对数总和为 \(O(Y\log N)\)。对 \(p>Y\) 且 \(p\mid b_r\)，考虑 \(\max_{r\le i\le n,\,i>0}(i+(p-1)v_p(i))\)。

若最大位置唯一为 \(i\)，则 \(i-r=h(p-1)\) 必须成立。否则取 \(s=r+((i-r)\bmod(p-1))\)，有 \(r<s\le i\)，由[最大赋值规则](gamma_cm_gregoryhalf_zh.md)，\(T_s\) 已达到 \(T_r\) 所允许的最大分母指数。如果 \(p\nmid i\)，必有 \(i=n\)，且 \(d<p\)，由整除式只有 \(p\mid r\) 或 \(p=d+1\) 可行。否则 \(p\mid r-h,\ 0\le h\le d/(p-1)\)。

若有并列，两个被 \(p\) 整除的位置不可能并列，因为赋值差绝对值小于 \(p\)。故 \(p\nmid n\)，且另一个位置为 \(n-e(p-1)\)，其中 \(1\le e\le\log_2 N\)，于是 \(p\mid n+e\)。

当 \(r>d/(Y-1)\) 时，以上非零整数的乘积给出
\[
 \log b_r\ll (Y+d/Y)\log N+\log^2 N .
\]
这里 \(p>Y\) 可能有高次幂。若 \(p\le\sqrt{d+1}\) 可把它放入小素数部分，若 \(p>\sqrt{d+1}\) 则除一次外的幂全由 \(r\) 提供。故上式取 \(Y\ge\sqrt{d+1}\) 时成立。

当 \(r\) 很小时要另加 \(h=r\) 的情况，最大位置为 \(i=rp\)。对 \(p>2\sqrt N\) 它必须是最大 \(p\) 倍数，故 \(n/(r+1)<p\le n/r\)。对 \(r=0\) 不存在此项。特别地
\[
 \log b_0=O(\sqrt N\log N),\qquad
 \max_{r\ge1}\log b_r\le (1/2+o(1))N
\]
由素数定理可见。

