# 仅用小素数的显式端点逼近

沿用[矩行列式](gamma_gregory_threshold_zh.md)。令 \(m=\lfloor n/\log n\rfloor,\ l=n-m\)，对充分大整数 \(n\) 置
\[
 P(x)=x\frac{1-T_m(2x-1)}{2m^2(1-x)}
 \frac1{(l+1)^2}\sum_{j=0}^l(2j+1)P_j(2x-1).
\]
这里 \(T_m\) 和 \(P_j\) 分别是 Chebyshev 和 Legendre 多项式。令
\[
 B_n=\sum_{k=0}^{2n}[x^k]P(x)^2\,s_k.
\]
则
\[
 0<\gamma-B_n\sim\frac1{4n^2\log^2 n},\qquad
 \log\operatorname{den} B_n\le 2n\log n+O(n).
\]
分母只含不超过 \(2n+1\) 的素数。

## 实数估计

\(P\) 次数至多 \(n\)，且 \(P(1)=1\)，故 \(\gamma-B_n=\int P^2d\nu\) 有原来的下界。最后一个因子关于均匀测度的平方积分为 \(1/(l+1)^2\)。中间因子绝对值至多 \(\min(1,1/(m^2(1-x)))\)，由正弦倍角公式得到。又 \(x^2 W(x)\) 有界，因 \(g(y)\le C/y\)，故 \(h(x)\ll1/x\)，且右端附近 \(W\) 有界。取 \(\delta=(\log n)^6/n^2\)。在左区间 \([0,1-\delta]\) 上，中间因子模为 \(O((\log n)^{-4})\)。在剩余区间 \(W\le (1+o(1))/(4\log^2 n)\)，得到上界。

## 分母

移位 Legendre 多项式系数为整数，由 Rodrigues 公式立即看出。故 \(2m^2(l+1)^2P\) 有整系数。对 \(k\le 2n\) 各 \(s_k\) 的公共分母可取
\[
 \operatorname{lcm}(1,\ldots,2n)\prod_{p\le2n+1}p^{\lfloor 2n/(p-1)\rfloor}.
\]
与 \((2n)!\) 比较，指数差由每个 \(p\) 的进位项 \(O(\log(2n+1)/\log p)\) 控制，故得所述对数上界。

## 进一步去掉辅助截断

直接取
\[
 Q_n(x)=\frac{x}{n^2}\sum_{j=0}^{n-1}(2j+1)P_j(2x-1)
 =\frac{x(P_n(2x-1)-P_{n-1}(2x-1))}{2n(x-1)},
\quad
 A_n=\sum_k [x^k]Q_n^2\,s_k .
\]
则同样有 \(\gamma-A_n\sim 1/(4n^2\log^2 n)\)。

为证明左侧积分小，记 \(t=2x-1=\cos\theta\)。当 \(x\le1/2\)，直接用 \(1-t\ge1\) 和两个 Legendre 多项式的平方积分，得这一段 \(O(n^{-3})\)。在 \(1/2\le x\le1-\delta\)，置 \(y=\sqrt{\sin\theta}\,P_n(\cos\theta)\)，由 Legendre 方程
\[
 y''+\lambda y=0,\qquad
 \lambda=(n+1/2)^2+1/(4\sin^2\theta).
\]
在 \(0<\theta\le\pi/2\)，\(y^2+(y')^2/\lambda\) 递增。在 \(\pi/2\) 处利用 \(P_{2k}(0)=(-1)^k\binom{2k}k/4^k,\ P_n'(0)=nP_{n-1}(0)\)，得该量为 \(O(1/n)\)。因当前 \(n\sin\theta\gg1\)，得
\[
 |P_n(t)|\ll(n\sin\theta)^{-1/2},\quad
 |P'_n(t)|\ll\sqrt n\,(\sin\theta)^{-3/2}.
\]
由 \(P_{n-1}(t)=tP_n(t)+(1-t^2)P'_n(t)/n\)，故两多项式之差为 \(O(n^{-1/2}(1-x)^{1/4})\)。中段积分至多 \(O(n^{-3}/\sqrt\delta)\)，满足要求。右段和先前相同。

对 \(n=2^a\)，有精确等式
\[
 v_2(A_n)=-2n-3a-1 .
\]
事实上 \(nQ_n\) 是整系数多项式，因为移位 Legendre 多项式模 2 均为 1。首项系数为 \(\binom{2n-1}{n-1}\)，在该情形为奇数。又 \(v_2(H_j)=-j-v_2(j)\)，所以在 \(n^2 A_n\) 中，\(H_{2n}\) 唯一达到最大分母指数 \(2n+a+1\)。故这一子列仍有指数增长的分母。
