# 有限阶 Gamma 递推对一次对数矩的指数约束

设 \(\nu\) 是 \((0,\infty)\) 上的概率测度，整数 \(m\ge2\)，\(b\in\mathbb R\)。假设 \(0\le j\le 2m\) 上有
\[
 \int t^j d\nu=j!,\qquad \int t^j\log t\,d\nu=j!(H_j-b).
\]
则
\[
 |b-\gamma|\le\exp\{-(4\log(1+\sqrt e)-1+o(1))m\}.
\]
这是待复核的推导。它只使用正性和两组矩。对 \(d\mu=e^{-t}dt\)，右边目标常数为 \(\gamma\)。

## 积分变换

令 \(\sigma=\nu-\mu\)，\(D(s)=\int(t+s)^{-1}d\sigma(t)\)，\(s>0\)。对次数至多 \(2m\) 的多项式 \(P\) 有
\[
 (b-\gamma)\int P\,d\mu=\int_0^\infty P(-s)D(s)\,ds.
\]
事实上对数写成 \(\int_0^\infty((1+s)^{-1}-(t+s)^{-1})ds\)，用绝对可积性换序后，除法余式为 \(P(-s)\)，多项式项全由矩条件消去。

普通 Laguerre 多项式 \(L_m\) 关于 \(\mu\) 的平方范数为一。以 \(L_m(t)^2\) 作同一除法得
\[
 L_m(-s)^2 D(s)=\int\frac{L_m(t)^2}{t+s}d\sigma(t),\qquad
 |D(s)|\le\frac1{sL_m(-s)^2}.
\]
最后一步用到两种正测度的积分各在 \([0,1/s]\) 中。

## 选择多项式

记 \(a_1<\cdots<a_m\) 为 \(L_m\) 的正根。由 \(L_m(0)=1\) 和首项可知 \(\prod a_i=m!\)，令 \(a=a_m,\ g=((m!)/a)^{1/(m-1)}\)。定义
\[
 P(t)=\frac t2\left\{\prod_{i<m}(1+\sqrt{t/a_i})^4+
 \prod_{i<m}(1-\sqrt{t/a_i})^4\right\}.
\]
根号的奇次项全部消去，故次数为 \(2m-1\)。取 \(t=-s\)，由复模有
\[
 |P(-s)|\le s\prod_{i<m}(1+s/a_i)^2,\qquad
 \int_0^\infty |P(-s)D(s)|\,ds\le \int_0^\infty(1+s/a)^{-2}ds=a.
\]
在正轴上，由 \(u\mapsto\log(1+e^u)\) 的凸性得
\[
 P(t)\ge\tfrac t2(1+\sqrt{t/g})^{4(m-1)} .
\]
只积 \(t\in[m,m+1]\) 得到显式上界
\[
 |b-\gamma|\le \frac{2ae^{m+1}}{m}(1+\sqrt{m/g})^{-4(m-1)}.
\]
又 \(a\ge(m!)^{1/m}\)，\(a\le\sum a_i=m^2\)，故 \(g\sim m/e\)。代入即得所述估计。若改为区间 \([xm,xm+1]\)，任意固定 \(x>0\)，指数常数可换为 \(4\log(1+\sqrt{ex})-x\)。
