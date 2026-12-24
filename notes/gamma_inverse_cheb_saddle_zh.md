# 对数个相邻平移中的有向调和值

沿用[有向积分公式](gamma_inverse_cheb_signed_zh.md)与[平移和](gamma_inverse_cheb_sum_zh.md)的条件。再假定 \(R\) 的根全为实数且在 \([0,1]\) 中，包括两个端点。本文使用的[次数 500 多项式](gamma_inverse_cheb_filter_zh.md)满足该条件。设 \(n=d+1,\ \alpha=a/k,\ \eta=n/k\)，则 \(\eta\asymp1/\log d\)。

在相邻不同根之间的各个区间 \(I_b\) 上，记
\[
 \phi_b(t)=\log |R(t)|+\alpha\log t,\qquad
 h_{b,\pm}(t)=\phi_b(t)-\eta\log(2\pi\mp\mathrm i\log(1/t)).
\]
在实极大点 \(x_b\) 附近取解析延拓，记 \(h_{b,\pm}\) 在附近的临界点为 \(z_{b,\pm}\)，令
\[
 H=\max_{b,\pm}\Re h_{b,\pm}(z_{b,\pm}).
\]
则存在只依赖固定参数的常数 \(C_1\)，使
\[
 \log\max_{0\le j\le C_1\log d}|A(Z_j)|
 =\log(d!)+kH+O(\log^2 d).
\]
这比绝对积分给出的上界更精细。下面给出局部化及线性组合的细节。

## 临界点

因为 \(\phi_b''\) 为严格负的若干平方倒数之和，每段只有一个极大点。当 \(\alpha\) 遍历固定紧区间 \([0,C]\)，这些点和边界有一致正距离，二阶导数绝对值一致远离零。由解析隐函数定理及一阶展开，
\[
 z_{b,\pm}=x_b+\eta\frac{(\log(2\pi\mp\mathrm i\log(1/t)))'(x_b)}
 {\phi_b''(x_b)}+O(\eta^2).
\]
分子的虚部绝对值一致远离零。因此所有临界点的两两距离至少为 \(c\eta\)。用解析变量 \(s\) 写
\[
 t=T_\lambda(s),\qquad
 h_\lambda(T_\lambda(s))=h_\lambda(z_\lambda)-s^2,\qquad T_\lambda(0)=z_\lambda ,
\]
这里 \(\lambda=(b,\pm)\)。可直接对 \((h_\lambda(z_\lambda)-h_\lambda(t))/(t-z_\lambda)^2\) 取解析平方根后求逆，平方根选在 \(\eta=0\) 时为正的分支。所有坐标和逆坐标在统一小邻域内全纯，导数绝对值有一致正上下界。这来自固定参数的紧性。

## 局部积分

记 \(Q=t^aU\)。在有向积分公式中允许乘一个复多项式 \(L(t)\)，这对应对不同平移取线性组合。把结果除以 \(2d!\)，得到
\[
 \sum_\lambda c_\lambda e^{k h_\lambda(z_\lambda)}
 \int_{-\epsilon}^{\epsilon} e^{-ks^2}L(T_\lambda(s))V_\lambda(s)\,ds
 +O(\|L\|_1 e^{kH-cd}),
 \qquad V_\lambda(s)=U(T_\lambda(s))T_\lambda'(s)/T_\lambda(s),
\]
其中 \(c_\lambda=\pm1/(2\mathrm i)\)，\(\epsilon,c>0\) 固定，\(\|L\|_1\) 指系数绝对值和。这里 \(V_\lambda\) 在统一复邻域上为 \(d^{O(1)}\) 以内。说明误差如下。

先去掉 0、1 两端的小区间，沿用[端点估计](gamma_inverse_cheb_sum_zh.md)，损失至多 \(\|L\|_1 e^{k\max_b\phi_b(x_b)-c'k}\)。其余部分在各极大点固定邻域以外也有同样的指数间隙。对 \(m\ge3\) 的奇数项，在紧区间上半径比一致小于 1，所得损失至多 \(e^{-c''d}\) 乘以第一项去掉相位后的上界。该上界的指数为 \(kH+O(k\eta^2+\log d)\)，因实部最大点与复临界点都距 \(x_b\) 至多 \(O(\eta)\)，且 \(k\eta^2=o(d)\)。最后对 \(m=1\) 在各邻域中把实路径改为 \(T_\lambda([-\epsilon,\epsilon])\)。两端用从 \(\eta=0\) 时对应实端点出发的短线段相连。由连续性线段上实部至少损失固定的 \(\epsilon^2/2\)，所有路径都在单位圆内部，因而 \(|L|\le\|L\|_1\)。这给出了所写公式，取 \(L=t^j\) 也证明了上界。

## 用多项式分离共轭临界点

选取达到 \(H\) 的一个指标 \(\mu\)。设 \(m=\lceil D\log d\rceil\)，其中 \(D\) 是待定的大常数。在 \(z_\mu\) 处规定 \(L\) 的前 \(m\) 个 Taylor 系数，使
\[
 L(T_\mu(s))=\overline{V_\mu(\bar s)}+O(s^m).
\]
此处只要求展开系数相同。对其余 \(z_\lambda\) 令 \(L\) 消失至少 \(m\) 阶。具体地，写
\[
 B(t)=\prod_{\lambda\ne\mu}(t-z_\lambda)^m.
\]
用 \(T_\mu\) 的逆坐标 \(s_\mu(t)\)，将
\(\overline{V_\mu(\overline{s_\mu(t)})}/B(t)\)
在 \(z_\mu\) 处截断到 \(m-1\) 次，再乘回 \(B\)。所得 \(L\) 次数为 \(O(m)\)，且
\[
 \|L\|_1\le d^{O(1)}\exp(O(m\log\log d)).
\]
这是在半径 \(c\eta/3\) 上作 Cauchy 估计的结果，因与其他临界点的距离至少为 \(c\eta/2\)。把 \((t-z_\mu)^j\) 展开为普通幂仅增加 \(2^j\) 以内的因子。

在每条局部路径上，将 \(L(T_\lambda(s))\) 减去其目标函数（其余路径取零），差在零处消失 \(m\) 阶。由固定小圆上的最大模估计，在缩小的实区间上其模至多
\(d^{O(1)}\exp(O(m\log\log d))(C'|s|)^m\)。
外侧尾部有高斯指数衰减。故全部积分的替换误差除去 \(e^{kH}\) 后至多
\[
 d^{O(1)}\exp(O(m\log\log d))(C''m/k)^{m/2}+e^{-\Omega(d)}
 =\exp(-(D/2+o(1))\log^2d).
\]

剩余的唯一局部积分为
\[
 \int_{-\epsilon}^{\epsilon} e^{-ks^2}|V_\mu(s)|^2\,ds .
\]
在 \(|s|\le k^{-1/2}\) 上，\(T_\mu(s)\) 位于固定的单位圆内部，且距 0、1 有正距离。用[Blaschke 因子估计](gamma_inverse_cheb_sum_zh.md)的同一证明，除去距 \(O(\log d)\) 个零点小于 \(d^{-3}\) 的部分，仍有 \(|U(T_\mu(s))|\ge e^{-C_2\log^2 d}\)。由于 \(T_\mu\) 的局部逆一致 Lipschitz，删去的长度为 \(O(d^{-3}\log d)\)。于是该积分至少为 \(e^{-C_3\log^2d}\)，其中 \(C_3\) 与 \(D\) 无关。取 \(D>2C_3+2\) 即可保证误差小于主项的一半。最后除以 \(\|L\|_1\) 得到所求下界。

平移会改变调和值的分母同余。这里证明的是一批平移中的最大值估计，不能直接套用于由消分母步骤唯一指定的权重。
