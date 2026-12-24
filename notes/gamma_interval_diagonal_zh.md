# 起点为平方量级时调和和分母的逐点渐近式

给定 \(0<c<C\)，对所有 \(cN^2\le a\le CN^2\) 的整数起点，一致有
\[
 \log\operatorname{den}(H_{a+N}-H_a)=N\big(\log(a/N)+1+\gamma\big)+o(N).
\]
特别是 \(\gamma=\lim_{N\to\infty}\big(N^{-1}\log\operatorname{den}(H_{N^2+N}-H_{N^2})-\log N-1\big)\)。

[约分引理](gamma_interval_loss_zh.md)允许把既约分母换成最小公倍数。由[重复因子公式](gamma_interval_average_zh.md)，只需对 \(x=a,a+N\) 证明
\[
 \sum_{h\le N}\Lambda(h)(\{x/h\}-1/2)=o(N).
\]
这里给出带幂次节省的初等指数和推导。使用[二阶导数估计](https://spectrum.library.concordia.ca/id/eprint/978881/4/ChicheLapierre_MSc_F2014.pdf#page=40)，在长度至多 \(Y\) 的区间上，若 \(|g''|\asymp\lambda\)，则 \(\sum e(g)\ll Y\sqrt\lambda+1/\sqrt\lambda\)，其中 \(e(t)=\exp(2\pi it)\)。

## 分解

略去 \(h<N^{23/24}\) 的贡献，其余按二倍区间 \(P<h\le2P\) 分开，允许截短。对 \(1\le k\le N^{1/24}\) 估计
\[
 S=\sum_{h\asymp P}\Lambda(h)e(kx/h).
\]
取 \(U=\lfloor N^{1/6}\rfloor\)，用下标 \(\le,>\) 表示按 \(U\) 截断。由 \(\mu*1=\mathbf1_{\{1\}},\ \Lambda*1=\log\) 直接有
\[
 \Lambda=\Lambda_\le+\mu_\le*\log
 -\mu_\le*\Lambda_\le*1+(\mu_>*1)*\Lambda_>.
\]
首项在范围内为零。中间两项固定小因子 \(d\le U^2\)，系数绝对值至多 \(1+\log d\)。对长变量 \(y\asymp P/d\) 的相位 \(kx/(dy)\)，二阶导数大小为 \(kN^2d^2/P^3\) 的常数倍。通过分部求和吸收对数，得到合计
\[
 \ll (\log N)^2 U^2\left(\frac{\sqrt k N}{\sqrt P}+\frac{P^{3/2}}{N}\right)\ll N^{7/8}(\log N)^2 .
\]

## 双线性项

按两个因子的二倍区间继续划分，记长变量为 \(u\asymp X\)，短变量 \(v\asymp Y\)，\(XY\asymp P,\ X\ge Y\gg U\)。系数分别为 \(a_u,b_v\)，由约数界均为 \(N^{o(1)}\)。将短变量划成长 \(H=\lfloor N^{1/8}\rfloor\) 的块。每块先在长变量上用柯西不等式，再展开短变量的平方。相距 \(1\le j<H\) 的两个短变量给相位
\[
 g(u)=kx(1/v-1/(v+j))/u,\qquad
 |g''(u)|\asymp kN^2j/(P^2 X).
\]
乘积条件限制的长变量仍为一个区间。此导数在常数倍意义下介于 \(1/X\) 和 \(N^{-11/48}\) 之间，因为 \(X\gg N^{23/48}\)。故非对角长和为 \(O(XN^{-11/96})\)。对角和至多 \(O(X)\)。每块的双线性和绝对值至多
\[
 N^{o(1)}XH(H^{-1}+N^{-11/96})^{1/2}.
\]
加总得 \(S\ll N^{1-11/192+o(1)}\)。

## 还原取整误差

由带非负权重的 Erdős–Turán 不等式，截到 \(K=\lfloor N^{1/24}\rfloor\)，每段的分布误差至多为常数乘
\[
 K^{-1}\sum_{h\asymp P}\Lambda(h)+\sum_{k=1}^K |S(k)|/k.
\]
对区间指示函数的估计积分即给小数部分均值偏差。加总后得 \(O(N^{23/24})\)，由重复因子公式即有更精确的
\[
 \log D(a,N)=N\log a-N\sum_{h\le N}\frac{\Lambda(h)}h+\psi(N)+O_{c,C}(N^{23/24}).
\]
最后用素数定理和带常数项的公式得到开头的结论。仍需独立审阅。

[整数检验](../check_gamma_interval.py)直接计算乘积、导数与最大公因数，再用素数幂计数和有限域上的倒数和复核。对 \(2\le N\le100\) 各取三个起点，另取五个平方起点。\(N=10000\) 时 \(\log D(N^2,N)/N-\log N-1\) 约为 0.576443，\(\log(J/D)\) 约为 11.162。
