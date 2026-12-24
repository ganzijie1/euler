# 对数增长的幂次与相邻误差

这里推导的是 [HP 求和式](gamma_ein_hp_growing_power_zh.md) 的变参数估计，取 \(K=1\)。令
\[
 R_{n,a}=aH_n-z_{a,n}(1),\quad a/\log n\longrightarrow\alpha\in(0,\infty),
 \quad t=(1+e^{-1/\alpha})^{-1}.
\]
每对相邻下标使用同一整数 \(a\)。则
\[
 \log\max_{h=0,1}|R_{n+h,a}-\gamma|
 =-(C(\alpha)+o(1))n/\log n,\qquad
 C(\alpha)=2\pi^2t(1-t)/\alpha.
\]
这只控制每对中较大的误差。下文还给出相邻有理数分母乘积的界。

## 复鞍点

沿用前文的 \(F,f=\log F\)，在 \(-1<\Re z<n+1\) 取实轴实值分支。导数和除以权重和恰为 \(R_{n,a}-\gamma\)。实最大点 \(x\) 满足 \(x/n\to t\)，由前文的一阶导数公式即可得出。取固定 \(0<\delta<\min(t,1-t)/3\)，两竖边取离 \(\delta n,(1-\delta)n\) 最近的半整数。令
\[
 D=-f''(x)\sim a/(nt(1-t)),\qquad g(z)=f(z)+2\pi i z.
\]
在两竖边间由多伽马级数得 \(f'''=O_\delta(a/n^2)\)。由
\(g'(x+w)=2\pi i-Dw+O_\delta(a|w|^2/n^2)\)，
在以 \(2\pi i/D\) 为中心、半径 \(A n/a^2\) 的圆上取充分大的固定 \(A\)，Rouché 定理给出唯一根对应的鞍点
\[
 z_*=x+2\pi i/D+O(n/a^2),\qquad
 g(z_*)=f(x)+2\pi i x-2\pi^2/D+O(n/a^2).
\]

把围道上边取在 \(Y=\Im z_*\)，下边取共轭。竖边和被舍去的整数项合计为 \(O(\exp(f(x)-c_\delta an))\)，因纵向增长至多 \(\exp(O(n/a))\)。在上边全段
\(\Re g''\le-c_\delta a/n\)，由实轴估计和三阶导数界可知。在离鞍点 \(\sqrt{n/a}\log n\) 内，二阶展开余项为 \(O(\log^3 n/\sqrt{na})\)，外段由严格凹性控制。故从左往右积分有
\[
 \int e^{g(u+iY)}du=e^{g(z_*)}\sqrt{2\pi/D}(1+o(1)),
\]
其中用到 \(-g''(z_*)/D=1+O(1/a)\)。绝对值积分也为同阶。实轴同样展开，格距经缩放为 \(\sqrt D\to0\)，得 \(\sum F(j)\sim e^{f(x)}\sqrt{2\pi/D}\)。

因上边核为 \(-4\pi^2 e^{2\pi i z}(1+O(e^{-2\pi Y}))\)，正向围道上边从右往左，合并下边并除以 \(2\pi i\) 得
\[
 R_{n,a}-\gamma=4\pi e^{\Re g(z_*)-f(x)}
 \big(\sin(\Im g(z_*))+o(1)\big).
\]
括号内是加性误差，不能在正弦接近零时直接取对数。

## 相位与分母

固定幂次，把 \(n\) 暂延拓至 \([n,n+2]\) 的实参数 \(s\)，以 \(\Gamma(s+1)\) 代替阶乘。根为单根，前面估计一致。记 \(\phi=\Im g(z_*), L=\Re g(z_*)-f(x)\)。驻点处链式求导给
\[
 \phi'=-a\Im\psi(s+1-z_*)=2\pi t+o(1),\quad
 L'=a(\psi(s+1-x)-\Re\psi(s+1-z_*))=O(1/a).
\]
这里在 \(s+1-x\) 展开，实位移 \(O(n/a^2)\)，虚位移 \(Y\sim2\pi nt(1-t)/a\)。因 \(1/2<t<1\)，连续两项正弦的最大绝对值至少为 \((|\sin(2\pi t)|-o(1))/2\)。结合 \(L\sim-C(\alpha)n/\log n\) 得结论。

再看连续两个一阶差分。除以 \(4\pi e^{L(n)}\) 后它们分别为
\(2\sin(\pi t)\cos(\phi(n)+(2h+1)\pi t)+o(1)\)，其中 \(h=0,1\)。同一论证给出至少一个非零差分。写 \(d_j=\operatorname{den}(R_{j,a})\)，由有理数间距得
\[
 \max_{h=0,1}\log(d_{n+h}d_{n+h+1})\ge(C(\alpha)-o(1))n/\log n .
\]
若 \(\gamma\) 有理，则任意相邻两项中至少一个满足 \(\log d_j\ge(C(\alpha)-o(1))n/\log n\)，由非零误差至少为 \(1/(d_j\operatorname{den}(\gamma))\) 得到。

置 \(u=1/\alpha\)，有 \(C=\pi^2u/(2\cosh^2(u/2))\)。最大点唯一，由 \(u\tanh(u/2)=1\) 给出，\(\alpha\approx0.64791823,\ C\approx4.41904830\)。权重和的对数为 \((\alpha\log(1+e^{1/\alpha})+o(1))n\log n\)，由 Stirling 展开取最大项可得。要靠分母上界推出无理性，仍需解释极大规模的约分。

## 同一 n 的三个有理数从两侧逼近

设 \(t>2/3\)，包含前面最大点。按[整数列公式](gamma_ein_hp_tensor_zh.md)取
\[
 R_h=aH_n-Y_h/X_h,\qquad h_r=\lfloor ra/(3t)\rfloor,\quad r=0,1,2.
\]
三阶数均小于 \(a\)。令 \(U_n=\min_r R_{h_r}\)，\(V_n=\max_r R_{h_r}\)。则对每个充分大的 \(n\) 都有
\[
 U_n<\gamma<V_n,\qquad
 \frac{1}{3}-o(1)\le\frac{\gamma-U_n}{V_n-U_n}\le\frac{2}{3}+o(1).
\]
并且 \(\log(V_n-U_n)\sim-C(\alpha)n/\log n\)。这里 \(U_n,V_n\) 均通过有理数比较得到，无须知道 \(\gamma\) 的数值。

证明时在围道公式中插入 \((n-z)^h/(n-x)^h\)。在鞍点附近宽 \(\sqrt{n/a}\log n\) 的窗口，该因子与鞍点处之比为 \(1+o(1)\)，因 \(h=O(\log n)\)。全水平边上其模至多 \(\exp(O(a))\)，外段的 \(\exp(-c\log^2 n)\) 衰减足够。分母在实轴同理。复鞍点处有
\[
 h\log((n-z_*)/(n-x))=-2\pi i t h/a+o(1).
\]
导数项来自 \(((n-z)^h)'=-h(n-z)^{h-1}\)，恰好给所需的负号。于是
\[
 R_{h_r}-\gamma=4\pi e^{L(n)}
   \big(\sin(\phi(n)-2\pi r/3)+o(1)\big).
\]
三个正弦之和为零，最大值和最小值的绝对值均在 \([1/2,1]\) 内，得证。

因此有一个充分条件，只需验证无穷多个下标上
\[
 (V_n-U_n)\min(\operatorname{den}U_n,\operatorname{den}V_n)\to0 .
\]
若 \(\gamma=u/v\)，两端到它的距离分别至少是各自分母乘 \(v\) 的倒数，故不可能满足该条件。这个判据只涉及有理运算。另由有理间距，两端分母之积至少是区间长度的倒数，因此不可能要求两端分母同时小于长度倒数的平方根。

## 通过 Farey 邻分数降低分母的极限

记 \(U=U_n,V=V_n,w=V-U\)，令 \(m\) 是闭区间内有理数的最小正分母。外部有理数的最优代价定义为
\[
 J=\inf_{q\ge1,\ p\in\mathbb Z,\ p/q\notin[U,V]}
      \max(|qU-p|,|qV-p|).
\]
有简单的双边估计
\[
 1/m\le J\le 1/m+2\sqrt w.
\]
下界用区间内的既约数 \(b/m\)，因为 \(|qb-mp|\ge1\)。上界取中点和 \(N=\lfloor1/\sqrt w\rfloor\)。Dirichlet 抽屉法给出 \(q\le N\) 且 \(|q(U+V)/2-p|\le1/(N+1)\)。若在外，代价至多 \(3\sqrt w/2\)。否则 \(m\le N\)，取离 \(b/m\) 较近的一端，距离 \(d\le w/2\)，沿该方向取 \(|mp-qb|=1\) 的邻分数。令 \(1\le q\le m\) 为相应剩余类的最小正代表。因为 \(1/(mq)\ge w>d\)，此数严格在外，代价至多 \(1/m+mw\)，证毕。

若 \(\gamma=u/v\) 既约，充分大下标有 \(m=v\)，于是 \(J\to1/v\)。若无理，任意有限分母范围在有界区间内仅有有限个候选，故 \(m\to\infty\)，从而 \(J\to0\)。所以替换端点可以精确刻画难点。要使代价趋零，需要证明区间内最小分母趋向无穷，单凭区间宽度无法保证。

[有限样本程序](verify_gamma_hp_bracket.py)使用 \(t_n=(1+n^{-1/a})^{-1}\) 代替极限 \(t\)，仍有 \(t_n\to t\)。八组样本均用 Arb 验证内点条件。得到候选 \(p/m\) 后，取 \(1\le q<m,\ pq\equiv1\bmod m,\ h=(pq-1)/m\)，以整数运算验证
\[
 h/q<U\le p/m\le V<(p-h)/(m-q).
\]
左右两分数的交叉积差为 1，因此其间任意有理数的分母至少为 \(q+(m-q)=m\)。这给出独立于连分数选取算法的最小性证书。\(n=10000,a=6\) 时得到 \(\log_{10}m\approx1074.927\)，仅用于检验方法。
