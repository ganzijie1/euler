# 同时消去正负两个方向的差分

令 \(d_n(r)=n![z^n]e^z D_r(z)\)，其中 \(D_r\) 为[平方根分支乘积](gamma_ein_branch_coeff_zh.md)。定义
\[
 m=n-2k,\quad N=n-k,\quad
 C_{n,k}(r)=\sum_{j=0}^k(-1)^j\binom kj d_{n-2j}(r)
 =m![z^m]e^z(\partial^2+2\partial)^k D_r(z).
\]
末式由 \((\partial^2-1)^k\) 作用于 \(e^z D_r\) 得到。\(k\ge1\) 时这关于 \(r\) 是仿射式。取 \(k=\sqrt{N/8}+O(1)\)。令其唯一根为 \(\rho_{n,k}\)，则
\[
 \gamma-\rho_{n,k}\sim (-1)^{k+1}
 \sqrt{3\sqrt2\,\pi}\ e^{1/8}N^{-1/4}e^{-\sqrt{2N}}.
\]

## 正负两弧

记 \(P=4\cdot2^k k!m!/(N+1)!\)，\(c=k/\sqrt N\)。先证
\[
 C_{n,k}(\gamma)=(-1)^{k+1}P(e^{-c^2/2}+o(1)).
\]
在半径 \(N\) 的圆上积分，取正负实轴附近各半角 \(1/4\) 的弧，弧上偏角为 \(\theta\)。正弧对 \(D_\gamma\) 使用[临界差分](gamma_ein_critical_zh.md)的局部圆，半径 \(\sigma=N\cos\theta-4\sqrt N\)。在该局部圆内
\[
 D_\gamma(\zeta)=-4/\zeta-12/\zeta^2+O(N^{-3/2}).
\]
负弧则将指数提出，写 \(E(\zeta)=e^{2\zeta}D_\gamma(\zeta)\)。在相同半径的局部圆上
\[
 E(\zeta)=1/\zeta^2+O(N^{-3/2}).
\]
因为 \(\Re\zeta\le-4\sqrt N\)，\(f(\pm\sqrt\zeta)\) 乘 \(e^\zeta\) 为指数小量。对 \(e^\zeta f(\zeta)\) 用定义积分，在 \([1/2,1]\) 上分部积分并对其余部分粗估，得 \(1/\zeta+O(|\zeta|^{-2})\)。负弧的算子变为 \(e^{-z}(\partial^2-2\partial)^k E(z)\)。

展开算子取导数阶 \(k+l,\ 0\le l\le k\)，其系数绝对值为 \(2^{k-l}\binom kl\)。两弧余项求导后总和至多
\[
 O\left(N^{-3/2}2^k k!\sigma^{-k}\right)
 \sum_{l=0}^k\frac{(k^2/\sigma)^l}{l!}.
\]
因 \(\sigma^{-k}\le N^{-k}e^{O(1+k\theta^2)}\)，角积分中的 \(e^{N(\cos\theta-1)}\) 足以给出 \(O(P/\sqrt N)\) 的余项。其余弧用半径 1 求导，因 \(e^z D_\gamma(z)\) 增长至多 \(e^{|\Re z|+O(\sqrt N+\log N)}\)，各粗界包括阶乘损失后仍指数小。两弧的主 Laurent 项可分别补至整圆。二次倒数项相对一次项的绝对值和为 \(O(k/N)\)，由逐项多出 \((k+l+1)/(N+l+2)\) 得到。正弧的 \(-4/z\) 项除以 \((-1)^{k+1}P\) 后为
\[
 \sum_{l=0}^k(-1)^l2^{-l}\binom kl
 \frac{(k+l)!}{k!}\frac{(N+1)!}{(N+l+1)!}
 =e^{-c^2/2}+o(1),
\]
每项绝对值至多 \((k^2/N)^l/l!\)。

## 斜率

斜率来自 \(2f(z)+2\sum_{j\ge1} z^j/(j(2j)!)\)。前项按积分式的贡献至多
\[
 2\int_0^1 t^{k-1}(2-t)^k(1-t)^m\,dt
 \le 2^{k+1}(k-1)!m!/N!=O(NP).
\]
后项先算 \(l=0\)，除以 \(P\) 后第 \(j\) 项为
\[
 \frac{(N+1)!}{2(N-j)!}\frac{\binom jk}{j(2j)!},\qquad k\le j\le N.
\]
对同一 \(j\)，全部 \(l\) 的合计相对该项的倍数为
\[
 \sum_{l=0}^{\min(k,j-k)}2^{-l}\binom kl
 \frac{(j-k)!}{(j-k-l)!}\frac{(N-j)!}{(N-j+l)!}.
\]
当 \(j/\sqrt N\to u> \lim c\) 时，它等于 \(e^{c(u-c)/2}+o(1)\)，由指数级数控制。对 \(j\le N/2\) 总倍数至多 \(e^{kj/N}\)，故 \(j\) 超过足够大常数乘 \(\sqrt N\) 后的几何尾估计仍有效。对 \(j>N/2\) 粗估倍数 \(e^{O(k\log N)}\) 也可，因原项为 \(e^{-\Omega(N\log N)}\)。

最后沿用[平方根阶的离散高斯计算](gamma_ein_critical_zh.md)，现在 \(t=\sqrt N\)，指数函数换为
\[
 g_c(u)=2u-u\log(4u)-(u-c)\log(u-c)-c\log c.
\]
最大点 \(\lambda\) 满足 \(4\lambda(\lambda-c)=1\)。有
\[
 C_{n,k}'(r)/P\sim
 \frac{\sqrt t\exp(-\lambda^2/2+c(\lambda-c)/2)}
 {4\sqrt{\pi\lambda c(2\lambda-c)}}\,\exp(tg_c(\lambda)).
\]
当 \(c=1/\sqrt8+O(1/t)\)，有 \(\lambda=1/\sqrt2+O(1/t)\)，且 \(g_c(\lambda)=\sqrt2+O(1/t^2)\)，因为该处对两个自变量的一阶导数均为零。代回即得有理根的误差公式。

[数值复核](verify_gamma_ein_step_two.py)采用独立于斜率求和的七分量递推，按 \(N=8k^2\) 计算 \(k=3,4,7,10,15,20,25,30\)。初次复核发现斜率中 \(l=0\) 的项漏掉因子 2，现已改正。修正后在 \(k=10,20,30\) 时，实际有向误差与首项的比值分别约为 \(1.00493,1.000785,1.000227\)。220 位与 300 位计算所得的比值相差均小于 \(10^{-60}\)。
