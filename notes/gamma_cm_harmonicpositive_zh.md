# 用整系数正多项式构造调和数上界

令 \(P(x)=\sum_{j=1}^N w_jx^j,\ P(1)=1,\ \sum w_j\log j=0,\ P\ge0\) 于 \([0,1]\)。此处不施加倒数矩条件。记 \(T=\sum w_jH_j\)。对充分大的 N，有
\[
 c\frac{\log N}{N^2}\le\inf_P(T-\gamma)
 \le C\frac{\log^2 N}{N^2}.
\]
下界适用于实系数，上界可取整系数。T 仍为有理数，未控制其约分后分母。

## 下界

调和数积分与 Frullani 公式给出
\[
 E=T-\gamma=\int_0^1\frac{P(x)}x
 \left(\frac1{-\log x}-\frac{x}{1-x}\right)dx,\qquad
 \int_0^1\frac{x-P(x)}{x(-\log x)}\,dx=0.
\]
第一式括号内严格正，在 1 处极限为 \(1/2\)，且除以 x 后有正下界。因此 \(\int P\ll E\)。由 Markov 导数界在最大值附近取长 \(\gg N^{-2}\) 的区间得 \(\|P\|_\infty\ll N^2 E\)，从而 \(\|P'\|_\infty\ll N^4E\)。

令 \(\eta=N^{-2}\)。第二式在 \([1-\eta,1]\) 的贡献绝对值至多 \(O((1+N^4E)\eta)\)。在余下区间，x 项贡献 \(2\log N+O(1)\)，P 项至多 \(O(E/\eta)\)，因为 \(1-x(-\log x)/(1-x)\gg1-x\)。合并得下界。

## 保持对数关系

取 a 为不超过 \(N/4\) 的最大二次幂，\(a=2^r\)。取 \(K=2^k\) 为不超过 \(a^2/(20\log a)\) 的最大二次幂。对充分大的 a 有 \(K>2a\)。若 Q 是整系数多项式且 \(Q(0)=0,\ Q(1)=r,\ \deg Q\le2a\)，则
\[
 P=x^a+Q(x)-Q(x^2)
\]
自动满足质量与对数条件。取 \(\epsilon=C_0/a\)，其中 \(C_0\) 为充分大的绝对常数。先用高次实多项式
\[
 Q_*=(k-\epsilon)x^K+\epsilon x^a-\sum_{j=r}^{k-1}x^{2^j}.
\]
它在 1 处等于 r，且
\[
 P_*=x^K+(k-\epsilon)x^K(1-x^K)+\epsilon x^a(1-x^a).
\]
最后一项用于吸收取整误差。

## 降次与向上取整

用 a 次多项式 h 逼近 \(x^{-a}Q_*\)。对每个单项式 \(x^l\)，令 \(x=(1+\cos\theta)/2\)，利用
\[
 x^l=4^{-l}\sum_{j=-l}^l\binom{2l}{l+j}\cos(j\theta).
\]
将 \(|j|>a\) 的余弦换成 1，保持端点 1。尾部权重至多 \(2\exp(-a^2/l)\)，可由 \(2l\) 个独立对称符号的指数矩估计得到。又 \(1-\cos(j\theta)\le2j^2(1-x)\)。因 \(l\le K\) 且系数绝对值之和为 \(O(k)\)，有
\[
 |h(x)-x^{-a}Q_*(x)|\le a^{-10}(1-x)
\]
对充分大的 a 成立。

在基 \(x^i(1-x)^{a-i}\ (0\le i\le a)\) 上把 h 的系数逐一向上取整，得到 \(\tilde h=h+u\)。最后一个系数 r 已为整数。令 \(Q=x^a\tilde h\)。于是
\[
 0\le u(x)\le(1-x)^a+\sum_{i=1}^{a-1}x^i(1-x)^{a-i}
 \le (1-x)^a+C\min(1/a,1-x).
\]
末步分别使用内部二项式系数至少为 a，以及提出 \(1-x\) 后用二项式展开。因 \(1-x^a\gg\min(1,a(1-x))\)，有
\[
 x^{2a}u(x^2)\ll a^{-1}x^a(1-x^a).
\]
其中首项用 \(x^a(1-x^2)^a\le (\,\max_{[0,1]}x(1-x^2)\,)^{a-1}(1-x^2)\)。故选定足够大的 \(C_0\)，所有负向误差均由 \(P_*\) 的最后一项吸收，得到 \(P\ge x^K\)。

## 积分上界

括号内的核有界，所以
\[
 E\ll \int_0^1 P(x)\frac{dx}x
 \ll (k+1)/K+\epsilon/a+a^{-2}\ll (\log N)^2/N^2 .
\]
这里上取整带来的正向误差用 \(\int x^{a-1}u(x)\,dx=O(a^{-2})\)，由前述估计和 \(x(1-x)\le1/4\) 即得。事实上取整导致的两项在 \(dx/x\) 下积分完全抵消一半，即 \(\int (Q(x)-Q(x^2))dx/x=\frac12\int Q(x)dx/x\)。

## 改进到匹配的上界

可以使上界也为 \(C\log N/N^2\)。保留上面的参数，令 \(d=\lfloor a/4\rfloor\)，定义非负多项式
\[
 J(x)=\left(\frac{1-T_d(2x-1)}{2d^2(1-x)}\right)^3,\qquad
 F(x)=\frac{\int_0^x J(v)\,dv}{\int_0^1 J(v)\,dv}.
\]
这里 \(T_d\) 是 Chebyshev 多项式。以 \(x=\cos^2(\theta/2)\) 代入，J 为 \((\sin(d\theta/2)/(d\sin(\theta/2)))^6\)，故
\[
 0\le J(x)\le\min(1,d^{-6}(1-x)^{-3}),\qquad
 J(x)\gg1\quad(1-x\le1/(16d^2)).
\]
因此 \(\int J\gg d^{-2}\)，而 \(\int(1-x)J(x)\,dx\ll d^{-4}\)，从而 \(\int_0^1F\ll a^{-2}\)。令 \(G=x^a F(x)\)，则 G 单调递增，\(G(1)=1,\ \deg F\le a\)。

将 \(Q_*\) 中的 \((k-\epsilon)x^K\) 换为 \((k-\epsilon)G\)。对应的 \(P_*\) 为
\[
 x^K+(k-\epsilon)(G(x)-G(x^2))+\epsilon x^a(1-x^a).
\]
因为 F 无需降次，之前的降次估计与上取整操作原样成立。正性仍由最后一项吸收误差得到。积分上界变为
\[
 E\ll 1/K+k\int_0^1 x^{a-1} F(x)\,dx+a^{-2}
 \ll \frac{\log N}{N^2}.
\]
结合下界，整系数类和实系数类的最小误差具有相同的数量级。

