# 有理仿射参数下的常数域

令 \(f(z)=\psi(z)+\gamma\)，只允许非常数的有理仿射参数 \(az+b\)，其中 \(a,b\in\mathbb Q\)。从这些参数下的 \(\Gamma\) 函数值、\(f\) 函数值及 \(f\) 的任意阶导数出发，在 \(\overline{\mathbb Q}(z)\) 上作有限次四则运算。若结果 \(V\) 是射影直线上正则奇点线性微分系统的分量，则
\[
 V\in\overline{\mathbb Q}(\pi,\sqrt{2\pi},\log p:p\in S)(z)
\]
其中 \(S\) 为有限素数集。输入没有 \(\Gamma\) 时可以去掉 \(\sqrt{2\pi}\)。这个描述不需要预设任何数值代数独立性。

## 换元

原函数单值亚纯，由[正则奇点限制](gamma_quadrature_regular_zh.md)得 \(V\in\mathbb C(z)\)。取 \(z=Nt\) 使斜率化为整数。由反射公式
\[
 f(1-u)-f(u)=\pi\cot(\pi u),\qquad
 \Gamma(u)\Gamma(1-u)=\pi/\sin(\pi u)
\]
可化成正斜率。用乘法公式与整数移位化成斜率 1，并把各平移量 \(\alpha\) 取为模 1 不同的有理数。若使用 \(\Gamma'/\Gamma=\psi\)，则会引入额外常数 \(-\gamma\)。因此本结论中 \(\Gamma\) 仅指函数值，任意阶导数只对 \(f\) 开放。若开放 \(\Gamma'\)，则 \(\gamma=f-\Gamma'/\Gamma\) 已直接出现在输入域中，需要把它加入输出常数域。

记上面显示的常数域为 \(K\)。经整理得到
\[
 V\in K(t)(w,\ p^t,\ Z_\alpha,\ Y_{\alpha j}),
 \quad w=e^{\pi i t},\quad Z_\alpha=\Gamma(t+\alpha),\quad
 Y_{\alpha j}=f^{(j)}(t+\alpha).
\]
其中 \(p\) 只需取乘法公式中整数的素因子，\(p^\alpha\) 及相位 \(e^{\pi i\alpha}\) 都为代数数。

## 平移差分证明代数独立

\(w\) 在 \(\mathbb C(t)\) 上超越，由虚轴上的指数增长可知。令 \(B=\mathbb C(w)(t)\)，取 \(\sigma:t\mapsto t+2\)，固定 \(w\)。这时
\[
 \sigma Z_\alpha=(t+\alpha)(t+\alpha+1)Z_\alpha,\qquad
 \sigma p^t=p^2p^t,\qquad \sigma Y_{\alpha j}=Y_{\alpha j}+r_{\alpha j},
\]
其中 \(r_{\alpha j}=(-1)^j j!((t+\alpha)^{-j-1}+(t+\alpha+1)^{-j-1})\)。

在 \(B\) 中有两条初等事实。若 \(h\ne0\) 且
\[
 \sigma h/h=\prod p^{2e_p}\prod_\alpha((t+\alpha)(t+\alpha+1))^{d_\alpha}
\]
指数为整数，则在每条 \(2\mathbb Z\) 轨道上左侧的零极点阶数和为零。右侧各个一次因子分属不同轨道，故 \(d_\alpha=0\)。在无穷远取极限得全部 \(e_p=0\)。此时 \(h\) 为 \(\mathbb C(w)\) 中的常数。其次，若 \(\sigma h-h=\sum c_{\alpha j}r_{\alpha j}\)，\(c_{\alpha j}\in\mathbb C(w)\)，沿每条轨道把每种负幂的 Laurent 系数分别求和，左侧均为零，故全部 \(c_{\alpha j}=0\)。

假如有非零多项式关系，取总次数优先的单项式序下首项最小的一条，将首项系数归一。平移后除以首项的乘法因子，再与原式相减。因各变量只乘一个因子或加常数，首项严格下降，故差为零多项式。把关系按乘法变量 \(Z_\alpha,p^t\) 的指数向量分组，各组的最高 \(Y\) 次数系数满足上述乘法方程，故只能有一个指数向量。消去该单项式后得到一个在平移下不变的 \(Y\) 多项式，最高次齐次部分 \(P_d\) 的系数属于 \(\mathbb C(w)\)。若 \(d>0\)，比较 \(d-1\) 次项，得到
\[
 \sigma(P_{d-1})-P_{d-1}=-\sum_{\alpha,j} r_{\alpha j}
 \frac{\partial P_d}{\partial Y_{\alpha j}}
\]
其中左侧仅对系数作平移。逐系数用加法方程的结论得 \(P_d\) 所有偏导均为零，矛盾。若 \(d=0\) 则原式是非零单项式，不能为关系。证毕。

因此 \(V\) 在 \(K(t)\) 上的上述有理式若属于 \(\mathbb C(t)\)，比较分子分母的对应非零系数就得到 \(V\in K(t)\)。换回 \(z\) 即得结论。

## 放宽到任意有理系数线性微分方程

令 \(V\) 满足 \(\mathbb C(t)\) 上有限阶齐次线性微分方程，允许不规则奇点。则在前述输入限制下
\[
 V=\sum_{\nu} A_\nu(t) e^{\nu t},\qquad A_\nu\in K(t),\quad
 \nu\in\pi i\mathbb Z+\sum_{p\in S}\mathbb Z\log p
\]
为有限和。

先用已证的代数独立性，把所有函数当作有理式变量。若实际出现 \(Y_{\alpha j}\)，选最大的导数阶 \(j\)。方程最高阶设为 \(d\ge1\)。在 \(V^{(d)}\) 中 \(Y_{\alpha,j+d}\) 的系数等于 \(\partial V/\partial Y_{\alpha j}\)，低阶导数均不含这个变量。由 \(Z_\alpha'=(Y_{\alpha0}-\gamma)Z_\alpha\) 可知来自 \(Z_\alpha\) 的导数只到 \(d-1\) 阶。于是该偏导为零，与选取矛盾。消去所有 \(Y\) 后，用 \(Y_{\alpha,d-1}\) 的系数 \(Z_\alpha\partial V/\partial Z_\alpha\) 同理消去 \(Z_\alpha\)。

剩余有理式以 \(w,p^t\) 为变量，系数可取 \(K(t)\)，由未微分的原表达式消去无关变量即知。在这些变量的 Laurent 多项式环上考虑导子 \(\partial\)，各单项式微分时乘上相应的频率。若有非单位不可约分母因子 \(P\)，且 \(P\nmid\partial P\)，则每次微分都使该因子的极阶恰好增加 1，微分方程最高阶项无法消去。若 \(P\mid\partial P\)，将 \(P\) 的某一项系数归一为 1。因微分不增加单项式支撑，商只能是系数域中的元素。这可对每个坐标分别比较最大和最小指数得到。比较任意两项系数，其比 \(h(t)\) 满足 \(h'/h\) 等于两个不同频率之差。频率各异由素数分解唯一性及实虚部分解可知。有理函数的对数导数在无穷远趋于零，故不可能有两项。单项式为单位，仍矛盾。由此得证。

所以在这些输入中，即使允许不规则奇点，保留下来的非有理函数也只能由普通指数与有理函数组合得到。若把 \(\Gamma'\) 一并加入输入，论证仍适用，只是系数域改为 \(K(\gamma)\)。
