# 按素数大小观察对数矩的导数

沿用[素数方向](gamma_cm_dickmandiscretejet_zh.md)，令
\[
 \mu_N(Y)=\frac1{\log N}\sum_r(\log r)\delta_rY_N\,\delta_{\log r/\log N},
\]
其中最后一个符号为点质量。则有有限符号测度的弱收敛
\[
 \mu_N(Y)\ \longrightarrow\ \delta_1-\mathbf1_{[0,1]}(t)\,dt .
\]

## 求导校验及极限

把所有素数对数同时按相同比例缩放，\(J_N\) 是二次齐次式，故
\(\sum_r(\log r)\delta_r J_N=2J_N\)。
[复算程序](verify_gamma_dickmanprimegradient.py)检查此式及直接求导。求导中若把
\(\log(b/(r^h j))\) 错写为 \(\log(b/j)\)，就会丢掉含 D 的项，破坏该等式。由于 \(J_N/(PL)\) 为零次齐次，\(\mu_N(Y)\) 的总质量为 \(-(P+L)/(2\log N)\)。

来自 \(-\Delta F(N/r^h)\) 的部分，\(h\ge2\) 由绝对收敛可忽略。固定 \(\epsilon>0\)，对 \(r\le N^{1-\epsilon}\)，有 \(\Delta F(N/r)=PL+o(1)\) 一致成立。用
\(\sum_{r\le X}(\log r)/r=\log X+O(1)\)
可得该段极限为负的 Lebesgue 测度。其余至 \(plN\) 的总变差为 \(O(\epsilon)+o(1)\)。

含 D 的部分，\(h\ge2\) 同样可以忽略。由 \(D(r/N)=O(r/N)\)，一次幂的总变差至多
\[
 \frac{C}{N\log N}\sum_{r\le plN}\log^2 r=O(1),
\]
这里用 Chebyshev 估计。限制到 \(r\le N^{1-\epsilon}\) 时此上界趋零。故这部分只能在 1 集中。固定素数项及端点项归一后均趋零，于是总质量确定该点质量为 1。

## 匹配同一极限的零序列

取 \(N=2^k\)，仍记 \(A_N=\log(N!)/N\)。令
\[
 Z_N=k(A_{2N}-A_N)-A_N-1
\]
并把 k 看作整数系数。由 Stirling 公式 \(Z_N\to0\)。由 Legendre 公式，
\(0\le\delta_r(A_{2N}-A_N)=v_r\binom{2N}N/(2N)\le\log(2N)/(2N\log r)\)。
所以这一项乘 k 后在每个固定 \(\ell^s,\ s>1\) 中趋于零。它对 \(\mu_N\) 的贡献非负，总质量趋于 1，在 \(r\le N^{1-\epsilon}\) 上趋于零。另一方面 \(A_N\) 贡献的测度趋向单位区间的均匀分布，因为对 \(r\le N\)，
\(\delta_r A_N=1/(r-1)+O(\log N/(N\log r))\)，归一后的总误差为 \(o(1)\)。

故 \(\mu_N(Z)\) 与 \(\mu_N(Y)\) 有相同弱极限，素数梯度在每个 \(\ell^s,\ s>1\) 中也有相同极限。两种控制同时施加仍无法识别常数项的有理性。
