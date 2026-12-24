# 九组等距端点的共同分母

采用[固定尺度笔记](gamma_cm_projectmeasure_zh.md)所用的 E 函数线性独立性度量。扩展到负实端点时用实部，明确记
\[
 G(t)=e^t(\operatorname{Ein}(t)-\gamma-\log|t|)\qquad(t\ne0).
\]
以下九组有序对均满足 \(y_i-x_i=30\)：
\[
 (2,32),\ (6,36),\ (-3,27),\ (-5,25),
 (-32,-2),\ (-36,-6),\ (-27,3),\ (-25,5),\ (-15,15).
\]
若 \(\gamma\) 有理，对每个 \(\epsilon>0\)，这 18 个值的共同分母为 B 的有理逼近必满足
\[
 \max_i\big\{|G(x_i)-a_i/B|,\ |G(y_i)-b_i/B|\big\}
 \gg_\epsilon B^{-22/9-\epsilon}
\]
对所有整数 \(a_i,b_i\) 和 \(B\ge1\) 成立。与逐对使用三个 E 函数值所得指数 3 相比，指数降至 \(2+4/9\)。这些端点含有负数，不能直接用正半轴的实积分估计。

## 两个模条件

选整数 \(r_i,s_i\) 满足 \(r_i\log|x_i|+s_i\log|y_i|=0\)，依次取
\[
 (5,-1),(2,-1),(3,-1),(2,-1),
 (1,-5),(1,-2),(1,-3),(1,-2),(1,-1).
\]
记 \(E=e^{30}\)，则
\[
 Z_i=r_i E G(x_i)+s_iG(y_i)
 = e^{y_i}(r_i\operatorname{Ein}(x_i)+s_i\operatorname{Ein}(y_i)-(r_i+s_i)\gamma).
\]
若 \(\gamma\) 有理，\(1,E,Z_1,\ldots,Z_9\) 是有理系数 E 函数在 1 的值，且线性无关。每个端点只在一对出现，故可用[端点独立性](gamma_ein_value_orbit_zh.md)对指数域比较系数。

令左侧最大逼近误差为 \(\delta\)，只需考虑 \(\delta<1\)。在边长为 \(\lceil B^{2/9}\rceil\) 的整点盒中按以下两个剩余类分类，取两个同类点之差得到非零整数向量 h：
\[
 B\mid \sum h_i r_i a_i,\qquad B\mid\sum h_i s_i b_i,\qquad
 \max |h_i|\le\lceil B^{2/9}\rceil .
\]
将两商记为 U,V，则 \(|U|,|V|\ll B^{2/9}\)，且
\[
 B^{-(2/9)(10+\eta)}\ll_\eta
 \left|\sum h_i Z_i-UE-V\right|\ll B^{2/9}\delta .
\]
左边由[线性独立性度量定理 1](https://hexagonmath.org/pdf/2612.00136v1#page=3)得到。合并即证。此法适用于 h 组等距且绝对值乘法相关的互不重复端点，一般指数为 \(2+4/h\)。
[公式检验](verify_gamma_cm_ninepairs.py) 用精确有理数核对各对的间距和幂关系，并用主支指数积分实部和独立级数计算两侧，105 位工作精度下最大绝对差约为 \(1.37\cdot10^{-90}\)。


