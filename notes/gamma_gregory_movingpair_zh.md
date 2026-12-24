# 两个不同移动下标的最高层抵消很少同时出现

接续[移动下标分母](gamma_gregory_movingden_zh.md)。以下改进适用于 \(k=\lfloor N/p\rfloor\) 的全部中等素数范围，包括 \(p<\sqrt N\)。

## 公因数的统一估计

固定 \(\epsilon,\delta>0\)，设 \(N^\epsilon\le P\le N^{1/2-\epsilon}\)。存在 \(\sigma>0\)，使
\[
 \#\{P<p\le2P:\gcd(k,p-1)\ge P^\delta\}\ll P^{1-\sigma}.
\]
事实上可以计入所有整数 p。对每个符合条件的公因子 d，写 \(p=qd+1\)。必要条件为
\[
 \{N/(d(qd+1))\}<1/d .
\]
固定 q，把 d 分到 \(D\le d<2D\) 的区间，其中 \(D\gg P^\delta,\ qD\asymp P\)。对 \(f(x)=N/(x(qx+1))\)，各固定阶 j 有
\[
 |f^{(j)}(x)|\asymp_j T D^{-j},\qquad T=N/(DP).
\]
按乘积求导各项同号即可。因 \(N/P^2\) 至少为 P 的固定正次幂，T 在 D 的两个固定正次幂之间。用[高阶导数估计](gamma_gregory_primephase_zh.md)于 \(s f(x)\)，在 \(1\le s\le D\) 一致有和式 \(O(D^{1-\eta})\)。取 \(H=\lfloor D^{1/2}\rfloor\)，Fejér 核
\[
 K_H(y)=H^{-1}\left|\sum_{j=0}^{H-1}e^{2\pi i j y}\right|^2
\]
在所需小区间至少为 \(cH\)。展开可知计数至多 \(O(D/H+D^{1-\eta})\)。对 \(q\ll P/D\) 以及所有 D 求和即得。

## 移动底数

对任意不同的正整数 \(u,v\le N^A\)，其中 A 固定，有
\[
 \sum_{\substack{N^\epsilon<p\le N^{1/2-\epsilon}\\u^k\equiv v^k\bmod p}}\frac{\log p}p=o(1)
\]
且对 u,v 一致。先略去整除 uv 的素数。取 \(\delta=1/4\)，略去上述大公因数后，余下的 p 必须整除
\(\prod_{j\le P^{1/4}}(u^j-v^j)\)，绝对值对数至多 \(O_A(P^{1/2}\log N)\)。对二倍区间求和即可。对 \(N^{1/2+\epsilon}<p\le N\) 已有[按商分组的同一结论](gamma_gregory_movingden_zh.md)。

因此即使两个底数随 N 变化，非进位的两项差也有完整的 \(3/4\) 下界
\[
 \log\operatorname{den}(A_N(u)-A_N(v))\ge (3/4-o(1))N\log N.
\]
这里 \(A_N(x)\) 的参数允许超过 N，系数块同余仍成立。证明将 \(M_t=u^t-v^t\) 代入[不进位公式](gamma_gregory_digit_zh.md)，与 \(u^k-v^k\) 在单位上同余，再用[两段素数的统计](gamma_gregory_threequarters_zh.md)。

## 三项逼近的例外个数

对上文的 \(B_N(m)\)，若
\[
 \log\operatorname{den} B_N(m)\le(3/4-\eta)N\log N,
\]
则这类 m 至多 \(\lfloor5/(12\eta)\rfloor\) 个（充分大的 N，固定 \(0<\eta<3/4\)）。取小素数段不进位的好素数以及大素数段不进位的好素数，权重之和为 \((3/4-2\epsilon-o(1))\log N\)，此处用作下界。对两个不同 m 同时损失的素数，消去公共的常数项就有 \(m^k\equiv (m')^k\)，故交集权重一致是 \(o(1)\)。

另外 \(p>N^{2/3+\epsilon}\) 的损失对每个 m 一致为 \(o(1)\)。按 k 分组，抵消素数必须整除
\(2^{dk}-d(2^k-1)m^k\)。在给定范围 \(m\ge N/4,\ 2^d\le3N/4\)，当 \(k\ge2\) 且 \(m\ge N/4\) 时，不能只靠大小排除两个指数项相等。用算术条件，若相等则奇数 \(2^k-1\) 整除二的幂，故 \(k=1\)。对 \(k=1\)，充分大时 \(dm>2^d\)。故各组损失素数对数和为 \(O(k\log N)\)，乘以 \((k+1)/N\) 后求和即得。

这段保留的公共权重至少 \((1/3-\epsilon-o(1))\log N\)。因此若有 s 个例外，损失并集给出
\(s(\eta-2\epsilon-o(1))\le 5/12+O(\epsilon)+o(1)\)，从而得到结论。
