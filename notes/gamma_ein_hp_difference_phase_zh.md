# 振荡区中的曲线周期与差分

取固定实代数数 \(c>1/4\)，令 \(k=cn^2+O(1)\) 为整数。令 \(S\) 为固定的有限素数集，\(n_S=\prod_{p\in S}p^{v_p(n)}\)。对某个固定 \(\delta>0\)，限制为 \(n_S\ge n^\delta\)。借助 [OpenAI 的曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)，以下推导给出
\[
 \log|B_{n,k}-\gamma|=\log(k!)-n\log n-\tfrac n2\log c+O_{c,\delta}(\log n).
\]
这里采用[正积分与修正项](gamma_ein_hp_differences_zh.md)的记号。该结论尤其适用于所有二幂下标。

## 先积分两个边界变量

先记 \(c'=k/n^2,\ r=\sqrt{c'}\)。在修正项的双重积分内，对每个 \(x=uv>0\) 分别取圆周半径 \(nr\sqrt x\)。这样
\[
 e^z(1-x/z)^k
 =\exp\left(2inr\sqrt x\sin t-\frac{x}2 e^{-2it}+O_c(1/n)\right),
 \quad z=nr\sqrt x\,e^{it}.
\]
余项及其任意固定阶 \(t\) 导数一致为 \(O_c(1/n)\)。在积分中提出 \((nr)^{-n}\)，剩余 \(x^{n/2}\) 使两个边界变量集中在 1。写 \(u=e^{-a/n},v=e^{-b/n}\)，再提出相位 \(\exp(in(2r\sin t-t))\) 与 \(n^{-2}\)。留下的主振幅为
\[
 H(t)=\frac{\exp(-e^{-2it}/2)}{(1/2+ir\sin t)^2}.
\]
确实，边界积分为 \(\int_{a,b\ge0}e^{-(a+b)(1/2+ir\sin t)}da\,db\)。将 \(\sqrt{x}=\exp(-(a+b)/(2n))\) 展开到一次即可。余项对任意固定阶 \(t\) 导数都由 \(1/n\) 乘关于 \(a+b\) 的多项式再乘 \(e^{-(a+b)/2}\) 控制。由此
\[
 C_k=\frac{(nr)^{-n}}{2\pi n^2}
 \int_{-\pi}^\pi e^{in(2r\sin t-t)}(H(t)+O_c(1/n))\,dt .
\]

令 \(\tau=\sqrt{4c-1},\ \theta=\arctan\tau,\ \zeta=(1+i\tau)/2\)。相位有两个非退化驻点，先以 \(c'\) 定义参数时驻点为 \(\pm\theta'\)，二阶导数为 \(\mp\tau'\)。振幅在正驻点为 \(\exp(-e^{-2i\theta'}/2)/(\zeta')^2\)。圆周上作驻相展开，两项互为共轭。再用 \(c'=c+O(n^{-2})\) 换回固定参数，得
\[
 C_k=\frac{2e^{-\cos(2\theta)/2}}{c\sqrt{2\pi\tau}}\,
 n^{-n-5/2} c^{-n/2}
 \left(\cos(n\alpha+\beta)+O_c(n^{-1})\right)
\]
其中
\[
 \alpha=\tau-\theta,\qquad
 \beta=\tfrac12\sin(2\theta)-2\theta-\pi/4.
\]

## 排除近零

因为 \(e^{i\theta}=(1+i\tau)/(2\sqrt c)\) 为代数数，\(i\theta\) 为代数端点间 \(dz/z\) 的积分。故 \(\alpha,\beta,\pi\) 都在曲线周期域中。且 \(\alpha/\pi\) 无理，否则 \(e^{i\tau}=e^{i\theta}e^{i\alpha}\) 代数，违反 Lindemann 定理。

选整数 \(m\) 使 \(n\alpha+\beta-(m+1/2)\pi\) 绝对值最小。对整数向量 \((n,m,1)\)，无穷处取三个独立线性型
\[
 X,\qquad Z,\qquad \alpha X-\pi Y+(\beta-\pi/2)Z,
\]
在 \(S\) 中每个有限位取坐标型。所有绝对值之积至多
\[
 \frac n{n_S}|n\alpha+\beta-(m+1/2)\pi|.
\]
若 \(|\cos(n\alpha+\beta)|<n^{-1+\delta/2}\) 在无穷多个下标成立，乘积为 \(O(n^{-\delta/2})\)，高度为 \(\asymp n\)。由篇首子空间定理，有无穷多个点位于同一个真有理子空间。除以 \(n\) 取极限得 \(\alpha/\pi\) 有理，或关系只含末坐标，均矛盾。故振荡项压住驻相余项。

正积分 \(D_k\) 的实轴估计仍有效，且
\[
 \log(|C_k|/D_k)=n(1+\tfrac12\log c)+O(\log n).
\]
由于 \(c>1/4\)，主项为正。结合 \(1\le k!A_k\le e^{n/(k+1)}\) 即得结论。
