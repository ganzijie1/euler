# 多尺度联合的多项式下界

沿用[归一化误差与相邻项比值](gamma_orbit_q_two_zh.md) \(X_N,Z_N\)，置
\[
 \rho=-\phi(r),\qquad \sigma=\phi(1-r)-\phi(r).
\]
则在[阶乘增长半径](gamma_orbit_q_gevrey_zh.md)的意义下
\[
 R(\widehat X)=\rho,\qquad R(\widehat Z)=\sigma .
\]
因此固定任意有限个不同的非负整数 \(h\)，所有 \(X_{2^h N},Z_{2^h N}\) 一起满足多项式下界。即对固定总次数和固定高度指数 \(A\)，存在 \(C\) 使每个非零整系数多项式在这些数处的绝对值至少为 \(N^{-C}\)，条件是系数至多 \(N^A\) 且 \(N=2^k\) 足够大。

## 反函数的解析区域

令 \(\ell=1-r\)，则 \(0<\rho<0.005,\ 0.25<\sigma<0.28<2\pi a\)，其中 \(a=1/16\)。反函数分支满足
\[
 w\exp((w-1)^2/(2a))=\exp((\phi(r)-\tau)/a),\qquad
 \frac{dw}{d\tau}=-\frac{w}{(w-r)(w-\ell)}.
\]
沿 \(0<|\tau|<\sigma\) 内任何有限分段光滑路径都能继续下去。因为到达临界点只可能在 \(2\pi\mathrm ia\mathbb Z\) 或 \(-\sigma+2\pi\mathrm ia\mathbb Z\) 上。沿固定路径，指数方程排除了接近这两个临界点，微分方程的右端在无穷远趋于零，故不可能有限长度逃到无穷远。绕零一周交换两个分支。于是两支导数之差乘上 \(\sqrt\tau\)，以及两支各自乘以 \(w\) 再取导数因子之差乘上 \(\sqrt\tau\)，都在整个圆盘内解析。

这说明 \(R(\widehat A_0),R(\widehat A_1)\ge\sigma\)，因而 \(R(\widehat Z)\ge\sigma\)。若 \(R(\widehat Z)>\sigma\)，则[第二变量的原函数级数](gamma_orbit_q_two_zh.md)依旧沿 \((-\sigma,0)\) 一致有界。确实存在 \(u>\sigma\) 使 \(|z_j|\le Cj!/u^j\)，而原函数估计给出主控级数 \(C'\sum j(\sigma/u)^j\)。局部延拓时可用长度小于 \(u\) 的路径。左端仍发散，故 \(R(\widehat Z)=\sigma\)。

## 第一变量的积分

取[高斯误差的辅助积分](gamma_orbit_q_signed_zh.md)中的 \(W=1\)。振幅在 \(w\) 平面上的极点为
\[
 (w-1)^2=2(\phi(r)-\tau-2\pi\mathrm ia j),\qquad j\in\mathbb Z .
\]
在 \(|\tau|<\rho\) 内极点不合并，且积分端点处 \(z(w,\tau)=w\)，故端点不会遇到极点。沿任意紧路径，端点有界，编号绝对值趋无穷时极点一致逃离有界集。积分路径可随参数连续变形以避开极点。具体地可将参数路径分为小段，在每段只需为有限个移动极点及端点取互不相交的小圆盘，在盘内局部移动路径。所得积分给出解析延拓。绕零小圈时积分反号，因此 \(B_1(\tau)/\sqrt\tau\) 在圆盘中单值解析。结合负实轴上 \(-\rho\) 处发散，得 \(R(\widehat E)=\rho\)。由 \(\widehat X=\widehat E/\widehat A_0\) 及半径子域性质，得 \(R(\widehat X)=\rho\)。

## 半径分离

有 \(\sigma/\rho\notin\mathbb Q\)。否则令该比值为 \(b\in\mathbb Q\)，代入定义即
\[
 0=r^2+(b-1)\ell^2+2a(\log\ell+(b-1)\log r).
\]
由于 \(b>1\)，可推出非零代数数的指数等于代数数 \(\ell r^{b-1}\)，与 Hermite–Lindemann 定理矛盾。

尺度乘以 \(2^h\) 时，形式展开变量改为 \(x/2^h\)，半径乘以 \(2^h\)。上述全部半径两两不同。按半径从大到小加入形式展开。每次新展开都在前面所有展开及 \(\mathbb C(x)\) 生成的域上超越，因为可在两个相邻半径中间选取相对代数闭的半径子域。故全体展开代数独立。[子空间引理](gamma_orbit_q_subspace_zh.md)作用于有限个单项式即得所称下界。
