# 去掉修正项后的前向差分分母

令 \(c_n=\Delta^n(p_k-1/(k+1)^2)|_{k=0}\)，保留[差分记号](gamma_positive_difference_zh.md)中的 \(b_n\)。将 \(c_n/b_n\) 写成既约分数 \(A_n/B_n\)。对任意固定 \(\eta<1/12\)，有
\[
 \#\{n\le X:\log B_n<\eta n\log n\}=o(X).
\]
因此在自然密度为一的下标上，去掉修正项仍不足以通过这组差分得到趋零的整数线性形式。实误差的主项不受修正项 \(O(\log n/n)\) 影响。

## 分母的卷积表达式

\(p_k-1/(k+1)^2-2H_k Q_k\) 是整数，因为 \(i!H_i\) 及 \(i!\binom ki(H_k-H_{k-i})\) 都是整数。Newton 展开 \(Q_k=\sum_j\binom kj b_j\) 给出
\[
 c_n\equiv 2\sum_{j=0}^{n-1}(-1)^{n-j-1}\frac{b_j}{n-j}\pmod{\mathbb Z}.
\]
这里使用 \(\binom nj\Delta^{n-j} H_j=(-1)^{n-j-1}/(n-j)\) 对 \(j<n\) 成立，可由调和数积分求得。

这里省去的 \(j=n\) 项 \(2b_n H_n\) 为整数。由覆盖计数
\[
 b_n=\sum_{\lceil n/2\rceil\le i\le n}
 i!\binom{n}{n-i,n-i,2i-n}.
\]
每个素数幂 \(q=p^a\le n\) 在 Legendre 公式中至少贡献一次。若 \(q\le i\) 看阶乘，若 \(i<q\) 则多项式系数下方的三个整数均小于 \(q\)。因此 \(\operatorname{lcm}(1,\ldots,n)\mid b_n\)。

## 单个素数

在 \(X/2<n\le X\) 中均匀取整数，固定 \(0<\delta<1/4\)，取 \(X^\delta<p<X^{1/2-\delta}\) 的素数。令 \(r=n\bmod p\)，若 \(p\nmid b_r\)，则除去概率 \(O_\delta(1/p+p/X)\) 的情形，有 \(v_p(c_n)<0\)。

事实上卷积中 \(j=r\) 项赋值为负。其他可能有负赋值的项需 \(j=r+kp,\ k\ge1\)。因 \(v_p(b_j)\ge\lfloor k/2\rfloor\) 且 \(v_p(n-j)\le1/\delta\)，只需考虑 \(k\le 2/\delta+2\)。又 \(p\mid b_j\)，故还必须 \(p^2\mid n-r-kp\)，即 \(\lfloor n/p\rfloor\equiv k\bmod p\)，得到所述概率界。

## 同时使用多个素数

由 \(Q\) 的生成函数可得
\[
 F(z)=\sum b_n z^n/n!=\frac{\exp(z/(1-z)-z)}{1-z},\qquad
 (1-z)^2 F'=(1+z-z^2)F .
\]
故 \(b_{k+1}=(2k+1)b_k+(2k-k^2)b_{k-1}-k(k-1)b_{k-2}\)。模 \(p\) 的前 \(p\) 项中不可能连续三项为零，否则逆推至 \(b_0=1\)。令 \(I_p(n)\) 为 \(p\nmid b_r\) 的指示函数，其完整周期均值 \(\mu_p\ge1/3-O(1/p)\)。

对 \(w_p=\log p/p\)，由中国剩余定理，异素数的居中乘积平均为 \(O(pq/X)\)，因为每个完整周期均值为零。于是
\[
 \mathbb E\left(\sum_p w_p(I_p-\mu_p)\right)^2
 \ll \sum_p w_p^2+X^{-1}\left(\sum_p\log p\right)^2=o(1).
\]
上节例外的加权和期望同样为 \(o(1)\)。由素数定理与切比雪夫不等式，在例外比例趋零之外，
\[
 \sum_{v_p(c_n)<0} w_p\ \ge\
 \left(\tfrac13(\tfrac12-2\delta)-o(1)\right)\log X
\]
其中只取所设范围内的素数。每个这样的素数在 \(B_n\) 中至少贡献 \(v_p(b_n)\ge n/(2p)-1\) 次。乘以 \(\log p\) 求和，取充分小的固定 \(\delta\)，再合并二进区间即得结论。

[整数脚本](verify_gamma_positive_difference.py)核验了卷积恒等式及部分素数处的赋值。

## 加强到任意 \(\eta<1/2\)

模 \(p\) 前 \(p\) 项中，零项个数为 \(O(p^{3/4})\)。为证之，将 \(b_{t+s}\) 由递推表示成 \(b_t,b_{t+1},b_{t+2}\) 的线性组合，记后两项系数为 \(u_s(t),v_s(t)\)。有
\[
 u_1=1,\quad v_1=0,\quad u_2=0,\quad v_2=1.
\]
当 \(s\ge3\)，\(u_s,v_s\) 的最高次项分别是 \(-(s-2)t^{s-1},(s-1)t^{s-2}\)。这是因为按所给次数取系数，递推前两项给出 \(2w_{s-1}-w_{s-2}\)，第三项次数低一阶，初始 \(s=3\) 直接计算。

若 \(b_t,b_{t+a},b_{t+b}\) 均为零且 \(0<a<b,\ t+b<p\)，则 \(u_a v_b-u_b v_a=0\)，否则有连续三零。该行列式在 \(t^{a+b-3}\) 处系数为 \(b-a\)，包括 \(a=1,2\)，所以每对间隔至多给出 \(a+b-3\) 个起点。取 \(H=\lfloor p^{1/4}\rfloor\)，间隔 \(b\le H\) 给出 \(O(H^3)\) 个三元组。其余连续三个零项的首尾距离超过 \(H\)，每段间距计入至多两次，因此至多 \(2p/H\) 组。得到零项数上界。

于是可以直接使用 \(X^\delta<p<X^{1-\delta}\)。对均匀取的 \(n\)，\(p\mid b_r\) 的概率为 \(O(p^{-1/4}+p/X)\)，单素数估计中其他例外界不变。故失去的权重期望为
\[
 O_\delta\left(\sum_{X^\delta<p<X^{1-\delta}}\frac{\log p}{p}(p^{-1/4}+p/X)\right)=o(1).
\]
由 Markov 不等式，在密度一的下标上保留 \((1-2\delta+o(1))\log X\) 的权重，遂得任意 \(\eta<1/2\)。
