# 在相邻幂次的系数中加入整系数多项式

沿用[相邻幂次](gamma_ein_trace_lattice_zh.md)的记号。取整数 \(b\to\infty\)，设
\[
 a=b-1,\quad\alpha=a/b,\quad x=2^b,\quad y=2^{b-1},\quad
 n=x+\alpha y,\quad K=2\lfloor n/(2b)\rfloor,\quad d=aK.
\]
令 \(P(w)=(\sum_{i=0}^a2^{a-i}w^i)^K=\sum p_iw^i\)，令 \(M=bx+ay+d/2+j\)，其中 \(0\le j<b\)。定义
\[
 S_j=\sum_{au+bv+i=M}\frac{p_i}{u!v!},\quad
 R_j=S_j^{-1}\sum_{au+bv+i=M}\frac{p_i(bH_u-aH_v)}{u!v!}.
\]
下述推导给出
\[
 \log\max_j(\pm(R_j-\gamma))=-\frac{n}{2b}\big(\log b+1+2\log(2\pi)+o(1)\big)
\]
对两种符号各自成立。由于 \(b\sim\log n/\log2\)，与未加权时相比，误差负对数增大了一个量级。

## 圆周积分

在原来的 Cauchy 积分中乘以 \(P\)，取半径 2。在 \(\theta=(2\pi l+t)/b,\ |t|\le\pi\) 上，
\[
 \frac{P(2e^{i\theta})}{P(2)}=e^{id\theta/2}
 \left(\frac{\sin(t/2)}{b\sin((2\pi l+t)/(2b))}\right)^K.
\]
这里利用 \(K\) 为偶数。括号记作 \(U_l(t)\)，实轴上模长至多 1。总指数除去 \(2^{-M}P(2)\) 后的积分核为
\[
 e^{-2\pi i l(n+j/b)}e^{-ijt/b}e^{F_l(t)}U_l(t)^K,\quad
 F_l(t)=xe^{it}+ye^{i(\alpha t-2\pi l/b)}-int.
\]
其中 \(n\) 一般不为整数，故常相位须保留。分子误差的额外因子在两个辐角都小时为 \(-2\pi i l+O(e^{-c n})\)，其余部分总损失为指数级，见前文。主分支对分母用高斯积分，有
\[
 S_j=\frac{2^{-M}P(2)e^{x+y}}{b\sqrt{2\pi Q}}(1+o(1)),\quad
 Q=x+\alpha^2y+K(1-b^{-2})/12.
\]
这里 \(l=0\) 时 \(\log U_0\) 在零点附近有一致有界的三阶导数，远处由 \(x(1-\cos t)\) 控制。下面的估计保证其余分支可忽略。

## 非主分支的最大项

记 \(N=n/b,\ s=t\sqrt b\)。对固定非零 \(l\) 和远离零的实紧区间，取 \(G_l=F_l+K\log(\pm U_l)\)，选符号使真数在该区间为正。则
\[
 \frac{\Re G_l(s/\sqrt b)-x-y}N+\frac{K}{2N}\log b
 =-\frac{s^2}{2}+\log\frac{|s|}{2\pi|l|}
 +b^{-1/2}\left(2\pi l\,y/n-\frac1{2\pi l}\right)s+O(b^{-1}).
\]
展开可逐项求导。在复邻域内减去常相位 \(i\Im F_l(0)\) 后，归一化的解析函数与首项的解析延拓相差 \(O(b^{-1/2})\)，由指数函数与正弦函数的 Taylor 展开即可得。

取居中的 \(b\) 个剩余类。由正弦下界，对所有非零分支有 \(|U_l|\le C |t|/|l|\)。同时 \(x(1-\cos t)\ge c n t^2\)。所以上式左边不超过
\[
 -c s^2+(K/N)\log(C|s|/|l|).
\]
故只须保留有限个 \(l\) 和固定的 \(0<\eta\le |s|\le A\)，外部可取得任意固定的归一化损失。首项只在 \(|l|=1,\ |s|=1\) 取全局最大值。对 \(l=1\)，一次修正的系数趋于 \(2\pi/3-1/(2\pi)>0\)，正峰高于负峰，差为 \((4\pi/3-1/\pi+o(1))N/\sqrt b\)。峰位置的偏移只改变 \(O(N/b)\) 的实部。

令 \(z\) 为 \(G_1'(z)=0\) 且 \(z\sqrt b=1+O(b^{-1/2})\) 的根。存在唯一性由归一化导数趋向 \(-s+1/s\) 且在 1 有单零点得到。复驻点相对实峰的实部损失同样是 \(O(N/b)\)。在 \(s=1\) 的固定小邻域内平移路径通过驻点，竖边损失至少 \(c'N\)，横向二阶导数实部小于 \(-c'N\)，三阶导数为 \(O(N)\)，均以 \(s\) 为变量。在半径 \(N^{-2/5}\) 内积分并用高斯上界控制其余部分。负分支取共轭，得到
\[
 R_j-\gamma=\Im\left(Ae^{-ij(2\pi+z)/b}\right)+o(|A|),\qquad
 A=4\pi\sqrt{\frac{Q}{-G_1''(z)}}\exp(G_1(z)-x-y-2\pi i n).
\]
这里二阶导数改回对 \(t\) 求导，平方根取实部为正的分支。因为 \(z=o(1)\)，所有偏移在一周上渐近均布，故得到开头的两侧估计。

## 清分母的代价

取 \(m=\lfloor M/a\rfloor,\ L_m=\operatorname{lcm}(1,\dots,m)\)，则 \(D_j=L_m m!S_j\) 为可用的整数分母。由 \(P(2)=2^d b^K\)、Stirling 公式和素数定理，
\[
 \log D_j/n=1+\log 3+\log 2+o(1).
\]
具体地，\(m=n+(3/2+o(1))n/b\)，故 \(\log(m!)/n=\log n-1+(3/2)\log2+o(1)\)。半径及多项式给出 \(-\log x+(\log2)/2+o(1)\)，再加 \((x+y)/n\to1\) 和 \(\log L_m/n\to1\)。因此两侧极值处的 \(|D_j(R_j-\gamma)|\) 都指数增长。这里没有得到最简分母的下界。

[精确有理系数和高精度比较](verify_gamma_ein_filter.py)在 \(b=5,\dots,8\) 未见两种符号，在 \(b=9,10\) 观察到两种符号。补入 \(e^{-2\pi in}\) 后，后两组的最大预测偏差除以 \(|A|\) 约为 0.000800 和 0.000414。数值只用于检验渐近推导。

## 两个有限区间的整数验证

[有理区间程序](certify_gamma_ein_filter.py)用 \(m_0=1024\) 计算
\[
 \gamma=H_{m_0}-\log m_0-\frac1{2m_0}
 +2\int_0^\infty\frac{t\,dt}{(m_0^2+t^2)(e^{2\pi t}-1)}.
\]
由 Binet 公式的导数可得此式。有限几何级数展开给出前 99 项 \(B_{2k}/(2k m_0^{2k})\)，余项严格介于第 100 项和零之间。对 \(\log 2=2\operatorname{arctanh}(1/3)\) 取 320 项后用几何级数界定尾项。所得区间宽度小于 \(10^{-307}\)。将每个最简分数 \(p_j/q_j\) 与两端点交叉相乘，得到

| \(b\) | 小于 \(\gamma\) | 大于 \(\gamma\) | 最小分母位数 | \(\lfloor\log_{10}\min_j \lvert q_j\gamma-p_j\rvert\rfloor\) |
|---|---|---|---|---|
|9|5|4|1035|911|
|10|5|5|2074|1848|

这些不等式只针对表内两组。
