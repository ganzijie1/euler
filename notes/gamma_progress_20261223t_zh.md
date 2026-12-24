# 欧拉常数研究复核｜有限分母下界和相邻次数判据

本次没有得到 \(\gamma\) 无理性的完整证明。以下把可由程序复算的部分和需要独立审查的研究推导分开。

## 已完成的整数检验

若正整数 \(v\) 满足 \(\gamma=u/v\)，则
\[
 v\ge2^{48168057}>10^{14500029}.
\]
[完整证书说明](gamma_fourteen_half_million_bound_zh.md)给出相邻分数的构造、二进制区间及误差界。实际命令为 `python notes/verify_gamma_million_bessel.py 14500000`，退出码为零。使用 [Brent–McMillan 公式及误差分析](https://arxiv.org/pdf/1312.0039#page=1)。本次完整规模使用整数计算，额外以 Arb 在 \(4200,12000,67000,120000\) 个二进制位上分别核对向下取整的结果，四次均一致。[派生数值检查](../check_gamma_period_finite.py)由位数核验十进制指数与区间端点。

## 尚待复核的证明路线

设 \(m_N\) 是 \(\int_0^\infty e^{-t}|P(t)|dt\) 的最小值，其中
\[
 P(t)=\sum_{j=0}^N\big(c_j+b_j(\log t-H_j)\big)t^j/j!,\quad
 c_j,b_j\in\mathbb Z,\quad 1\le\sum b_j\le e^{\sqrt N}.
\]
[相邻次数判据](gamma_period_shifted_plateau_zh.md)的推导给出
\[
 \gamma\notin\mathbb Q \iff m_N=m_{N+1}\ \text{发生无穷多次}.
\]
有理假设会令每个充分高次的最优函数都变号，从而卷积严格降低绝对值积分。无理时，连分数与[整数基正性构造](gamma_period_shifted_positive_zh.md)共同给出任意长的常值区间。基于本次整数检验与正性构造，有一个长度 \(185139897\) 的有限区间。它只用了一组相邻分数，不能推出无穷多个区间。

## Schanuel 思路的缺口

[周期轨道适用范围](gamma_openai_period_scope_zh.md)解释了普通周期比较与欧拉常数所需指数周期比较的区别。[变化素数的反例](gamma_period_moving_prime_zh.md)显示对逼近项逐个作对数平移会丢失极限中的关系。单独针对欧拉常数的平移仍缺少关系保持性证明。[尺度零点](gamma_period_log_scalezeros_zh.md)给出另一个条件性方向，但没有证明存在所需的代数倍率零点对。

[前一阶段](gamma_progress_20261223s_zh.md)记录了移位格、素数幂跳点和绝对值积分尺度的推导。
