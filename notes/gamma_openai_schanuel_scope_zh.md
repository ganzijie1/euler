# OpenAI 的 Schanuel 证明与 Euler 常数的范围差异

OpenAI 的 Schanuel 预印本把每个参数写成

  z_j = integral from 1 to exp(z_j) of du/u

并研究代数端点、Kummer 覆盖、回路周期以及路径的平移和缩放。固定线检验由这些普通相对上同调对象给出。

该预印本没有出现 Gamma 函数、Euler--Mascheroni 常数、E_1(1) 或积分 exp(-xy)。因此它的定理不能直接作用于

  gamma = integral from 0 to 1 integral from 0 to 1 exp(-xy) dx dy
        - integral from 1 to infinity integral from 1 to infinity exp(-xy) dx dy.

要把这条思路用于 gamma，必须把 Kummer 路径对象扩展为带不规则连接 exp(-xy) 的快速衰减上同调，并证明同样的 2-adic 算术轨道估计。这个扩展正是指数周期猜想在 M(gamma) 上的专门形式。
