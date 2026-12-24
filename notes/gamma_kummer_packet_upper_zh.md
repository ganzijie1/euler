# 高度指数超过一半时的同分支逼近

固定 \(c\in\mathbb R\)。对每个充分大的 \(N\)，存在代数整数 \(u\ne0\)，令 \(z=3u^N\)，则
\[
 h(z)=O(1),\qquad
 \frac{\#\{\sigma:|\sigma(u)-\exp((c/2-\log 3)/N)|<2/N^2\}}
 {[\mathbb Q(u):\mathbb Q]}
 \gg N^{-1/2}/\log N .
\]
特别地，这些嵌入上的 \(2\log\sigma(z)=c+O_c(N^{-1})\)，取邻近正实轴的分支。若 \(N\asymp k\)，对每个固定 \(\alpha>1/2\) 满足 \(1+h(z)+\log k\le\delta k^\alpha\)，其中 \(\delta\) 为上述比例。结合[同分支下界](gamma_kummer_packet_zh.md)，得到这一特定逼近问题的高度指数门槛。这里不要求 \(u\) 的次数有界，也没有控制扩域后的全部算术轨道。

## 重新分配单位圆上的测度

记 \(w=\exp((c/2-\log 3)/N)\)，\(r=N^{-1/2}\)，\(\rho=N^{-2}\)。从单位圆概率测度 \(\mu_0\) 取出以 1 为中心、角度 \(|\theta|\le r/4\) 的弧段测度 \(\nu\)，质量 \(a=r/(4\pi)\)。每个弧段点 \(x\) 满足 \(|x-w|\le r/2\)。在圆盘 \(B(w,r)\) 内把 \(\nu\) 移到圆周上，具体地，每个 \(x\) 按其调和测度分布。所得测度记为 \(\nu'\)。由 Poisson 核，\(\nu'\) 相对该圆周均匀概率测度 \(\lambda_r\) 的密度至少为 \(a/3\)。令 \(\lambda_\rho\) 为同心小圆的均匀概率测度，取
\[
 \mu=\mu_0-\nu+\nu'+b(\lambda_\rho-\lambda_r),
 \qquad b=\frac{a}{100\log N}.
\]
这是共轭不变的非负紧支撑概率测度，且 \(\int\log^+|x|\,d\mu(x)\ll ar=O(N^{-1})\)。

## 验证整多项式条件

对任意复数 \(z_0\)，\(\int\log|z_0-x|d\mu_0(x)=\log^+|z_0|\)。圆盘外，修改不影响该值。圆盘内写 \(y=(z_0-w)/r,\ t=(x-w)/r\)。把 \(x\) 移到圆周造成的增加量为
\[
 \log\left|\frac{1-\bar t y}{y-t}\right|
 =-\tfrac12\log\left(1-\frac{(1-|y|^2)(1-|t|^2)}{|1-\bar t y|^2}\right)
 \ge (1-|y|^2)/6 .
\]
这个等式来自对数核的 Poisson 积分。移入小圆的损失为 \(b\min(\log(r/\rho),-\log|y|)\)。当 \(|y|\le1/2\) 时，损失至多 \(3a/200\)，增加量至少 \(a/8\)。当 \(|y|>1/2\) 时，用 \(-\log|y|\le2(1-|y|^2)\) 即可。故 \(\int\log|z_0-x|\,d\mu(x)\ge0\)。因式分解后，对每个非零整系数多项式 \(Q\)，\(\int\log|Q|\,d\mu\ge0\)。

## 取代数整数

由 [Smith 与 Orloski–Sardari 的刻画，见 Burgos Gil 等定理 1.1](https://www.maia.ub.edu/~sombra/publications/Strong_duality/Strong_duality.pdf#page=6)，\(\mu\) 是代数整数全体共轭的均匀测度的极限，支撑可取在同一个紧集内。对每个固定 \(N\)，取逼近充分好的一项，令开圆盘 \(B(w,2\rho)\) 的质量至少为 \(b/2\)，且 \(\int\log^+|x|\) 至多比目标值大 \(1/N\)。由于是代数整数，后者即 \(h(u)\)，从而 \(h(z)\le\log3+Nh(u)=O(1)\)。

这个结论允许指定 \(c\) 为有理数。要将普通纤维的逼近用于欧拉常数，仍须解释指数核提供了哪些额外相容性。
