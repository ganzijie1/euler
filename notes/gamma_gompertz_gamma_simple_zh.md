# 欧拉常数逼近矩阵的单根性与本原高度下界

取[移位矩阵](gamma_gompertz_gamma_spectrum_zh.md)的 \(A,B,k\)，以 \(f_n\) 表示 \(\det(A-XB)\) 清分母并约去公因子后的本原整数多项式。则充分大时全部根互异，并且
\[
 \liminf\frac{\log H(f_n)}{n^{3/2}}
 \ge \frac12\int_0^8\left(\int_t^8\frac{\sqrt{64-z^2}}{16\pi}\,dz\right)^2dt.
\]

## 严格协方差

令 \(P=x^k S,\ \deg S<n,\ \mathcal Q(P^2)=1\)。相应的概率测度为
\(d\nu=P^2 e^{-1-x}I_0(2\sqrt x)\,dx\)。令 \(r(x)=2eK_0(2\sqrt x)/I_0(2\sqrt x)\)。有
\[
 -\operatorname{Cov}_\nu(x,r(x))
 =\frac12\iint (x-y)(r(y)-r(x))\,d\nu(x)d\nu(y)
 \ge \exp(-(4\sqrt5+o(1))\sqrt n).
\]
证明如下。由[右端尾部估计](gamma_gompertz_hankel_zh.md)在次数 \(n+k-1\) 的应用，区间 \([0,5n]\) 外的质量以及一阶矩均为指数小量。对后者可在该估计中多取一次 \(x\) 的矩。密度上界为 \(O(n^2)\)，因为对任意 \(x\ge0\)，在 \([x,x+1]\) 上把多项式用平移 Legendre 基展开，得
\(|P(x)|^2\le(n+k)^2\int_x^{x+1}P(y)^2dy\)，且该区间权重至少为左端权重的 \(1/e\)。故 \(x,y\le5n,\ |x-y|\ge n^{-3}\) 的联合概率趋于 1。其上由[导数公式](gamma_gompertz_spectrum_zh.md)，
\(-r'(t)\ge e/(5n\exp(4\sqrt{5n}))\) 对两点之间的 \(t\) 成立，得证。

加入紧区间修正后，对应的交叉矩为
\[
 e^{-1}\operatorname{Cov}_\nu(x,r)
 -\mathcal T(xP^2)+\mathcal T(P^2)\int x\,d\nu.
\]
前篇证明了 \(\mathcal T(P^2)\le e^{-14\sqrt n}\)，且 \(0\le\mathcal T(xP^2)\le\mathcal T(P^2)\)，故该式严格为负。若 \(S\) 为广义特征向量且次数小于 \(n-1\)，则用 \(S,xS\) 分别测试特征方程会令此式为零，矛盾。故每个特征向量均有次数 \(n-1\)，重根会给出两个独立向量，消去最高项即矛盾。

## 判别式

令 \(a_n\) 为首项系数，\(z_j=-\log(\lambda_j-\gamma)/\sqrt n\)。由整数判别式非零，
\[
 (2n-2)\log|a_n|\ge -2\sum_{i<j}\log|\lambda_i-\lambda_j|
 \ge 2\sqrt n\sum_{i<j}\min(z_i,z_j).
\]
使用前篇的有界性和弱收敛，右端除以 \(n^{5/2}\) 后的下界趋于两个独立极限变量较小者的均值，得到开头的结论。该下界仍小于判断本原多项式在 \(\gamma\) 处是否趋零所需的 \(32/(3\pi)\)。
