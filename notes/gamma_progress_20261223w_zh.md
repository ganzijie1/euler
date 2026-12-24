# 欧拉常数研究进展｜Gregory 末段修正与中点赋值

本轮没有证明欧拉常数无理。最完整的推导是对消去对数所需次数的上下界，另有可回代的有限例子。结果均为研究草稿，尚未独立审稿。

## 末段修正

给定 \(E(X)=\sum_{a=1}^N c_a X^a=X(1-X)^r G(X)\ne0\)，取整系数并要求 \(\sum c_a\log a=0\)。令 \(D=N-1-r\)，要求 \(P(t)=t^{D+1}G(1-1/t)\) 在单位区间绝对值不超过 1。记满足条件的最小 \(D\) 为 \(D_{\min}\)，则
\[
 \frac1{\log4}-o(1)\le
 \frac{D_{\min}\log N}{N(\log\log N)^2}
 \le\frac1{\log2}+o(1).
\]
[下界与上界](gamma_gregory_lateexact_zh.md)从固定整数根和模素数根的叠加得到最高系数的整除性，再利用切比雪夫界和格体积。更强常数的一次尝试被[精确检验](check_gamma_gregory_lateexact.py)否定，现有证明保留了检验通过的降阶乘公式。[格的余体积](gamma_gregory_latevolume_zh.md)还给出指定支撑下首项理想的平均增长。

上述小向量具有零质量，不能直接产生非零的欧拉常数系数。若 Gregory 截断和也是整数且积分足够小，则截断和只能取 0。这说明为何小向量的数量尚不能证明无理性。

## 素数约束与中点

[首项理想](gamma_gregory_supportjet_zh.md)在指定支撑下有大素数公式。加入全部对数等式后出现 19 和 59 两组冲突。在额外保留至少两维自由度的范围内，[有限提升程序](check_gamma_gregory_lifts.py)通过了 347 组检查。尚缺任意长度的证明和实数高度控制。

[二次幂附近的赋值](gamma_gregory_dyadicval_zh.md)与[高赋值计数](gamma_gregory_sublevel_zh.md)给出了中点整除约束。允许二重零点时，[完整有理数验证](gamma_gregory_midzero_zh.md)在 \(N=80\) 得到
\[
 0<173087298271460747-299865905927878248\,\gamma
 <5.87\cdot10^{-14}.
\]
要证明无理性仍需要一系列严格正且趋零的整数线性式。另一方向的[整数权重与分母向量](gamma_progress_20261223v_zh.md)也保留这一困难。
