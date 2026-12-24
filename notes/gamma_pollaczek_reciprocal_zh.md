# 固定整数与素数倒数乘积的小数部分

对任意固定 \(1/2<\alpha<\beta<1\) 与区间 \(I\subset[0,1]\)，有
\[
 \sum_{\substack{x^\alpha<p\le x^\beta\\ \{x/p\}\in I}}\frac{\log p}{p}
 =(|I|(\beta-\alpha)+o(1))\log x.
\]
这里 \(x\) 可沿任意趋于无穷的实数列取值。以下给出所需范围的推导。

## 指数和

记 \(e(t)=\exp(2\pi it)\)，固定非零整数 \(b\)，取 \(P\asymp x^\theta,\ \alpha\le\theta\le\beta\) 和 \(P<Q\le 2P\)。写 \(F=|b|x/P\)，有某个固定小量 \(0<\delta<1/20\) 使得 \(P^{4\delta}<F<P^{1-4\delta}\)。我们证明
\[
 \sum_{P<s\le Q}\Lambda(s)e(bx/s)\ll P^{1-c}
\]
对某个 \(c>0\) 成立。使用经典二阶导数估计，区间长至多 \(M\) 且 \(|f''|\asymp T/M^2\) 时，指数和为 \(O(\sqrt T+M/\sqrt T)\)。本处的相位均为常数除以变量。该界也可在 \(1<T<M^2\) 时把导数距整数小于 \(\sqrt T/M\) 的段直接计数，其余段用单调一阶导数估计得到，两端范围直接用平凡界。

取 \(U=P^{1/5}\)，以星号表示 Dirichlet 卷积。由 \(\Lambda*1=\log\) 与 \(\mu*1=\mathbf 1_{s=1}\) 得
\[
 \Lambda=\mu_{\le U}*\log-\mu_{\le U}*1*\Lambda_{\le U}
 +\Lambda_{\le U}+(\mu_{>U}*1)*\Lambda_{>U}.
\]
前两项固定短因子 \(d\le U^2\)，对 \(s=dm\) 的 \(m\asymp P/d\) 使用二阶导数估计。分部求和去掉可能的对数权，合计至多
\[
 P^{o(1)}(U^2\sqrt F+P/\sqrt F).
\]
这里因子系数由约数界控制。第三项为零。

最后一项作二进分组，交换变量使 \(m\asymp M,\ l\asymp L,\ M\ge L\gg U,\ ML\asymp P\)，权重分别为 \(A_m,B_l\ll P^{o(1)}\)。用 Cauchy 不等式去掉 \(A_m\)，对内层 \(l\) 作长度 \(H=\lfloor LP^{-\delta}\rfloor\) 的移位平均。具体地，记 \(u_{ml}=B_l e(bx/(ml))\)，组外及乘积不在指定区间内时补零。把内和写作 \(H^{-1}\sum_l\sum_{a=1}^H u_{m,l+a}\)，再用 Cauchy 不等式并展开平方，得
\[
 \frac{|S|^2}{(ML)^2}\ll P^{o(1)}\left(
 \frac1H+\frac1{HL}\sum_{h=1}^{H-1}\sum_l
 \frac1M\left|\sum_m e\left(\frac{bx}m\left(\frac1{l+h}-\frac1l\right)\right)\right|\right).
\]
内层区间为两组乘积约束的交。二阶导数参数为 \(T\asymp Fh/L\)，故右端至多
\[
 P^{o(1)}\left(H^{-1}+\frac{\sqrt F}{M}
 +\sqrt{\frac L{FH}}\right).
\]
因 \(M\gg\sqrt P\)，三项均有固定幂次节省。合并所有分组即得指数和估计。

## 加权分布

高次素数幂贡献至多 \(O(\sqrt P\log^2 P)\)。分部求和加上 \(1/p\) 并对所有分组相加，非零固定频率的贡献为 \(o(1)\)。零频率由素数定理给出 \((\beta-\alpha+o(1))\log x\)。对区间指示函数用三角多项式上下逼近，即得结论。
