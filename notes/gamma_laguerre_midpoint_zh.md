# 左右特征根中点的二阶偏差

沿用[调和数矩阵的局部计数](gamma_laguerre_inertia_zh.md)，固定正整数 \(j\)。本页推导
\[
 \frac{t_{n,j}^++t_{n,j}^-}{2}
 =\gamma-\frac{j^2\pi^2}{4n}+o(1/n).
\]

## 变权的影响

令 \(m=n+2\)，记 \(K^c\) 为次数小于 \(m\)、权
\(w_c=e^{-x}(\log x-\log c)/(x-c)\)
的再生核。由[单根判据](gamma_laguerre_simple_zh.md)，在 \(c=\exp(t-\gamma)\ne1\) 时，\(K^c(1,c)=0\) 等价于 \(t\) 是特征根。以下先把权固定为 \(w_1\)。令 \(w=w_1\)。

需用到 \(K^1(1,1)\sim e\sqrt m/\pi\) 以及 \(K^1(1,x)^2w(x)dx/K^1(1,1)\) 集中于 1。给出一个直接证明。取普通 Laguerre 的再生核 \(D_l(1,x)=\sum_{i<l} L_i(1)L_i(x)\)。令 \(U_+\) 为 \(m\le l<m+H\) 上的平均，\(U_-\) 为 \(m-H\le l<m\) 上的平均，\(H=\lfloor m^{9/10}\rfloor\)。由[余弦展开](https://dlmf.nist.gov/18.15#E14)得
\[
 U_\pm(1)\sim\int U_\pm^2e^{-x}dx\sim e\sqrt m/\pi .
\]
确实 \(L_i(1)^2\) 主项为 \(e\cos^2(2\sqrt i-\pi/4)/(\pi\sqrt i)\)，振荡部分的和为 \(O(\log m)\)，可用与积分比较得到，平均窗内的截断损失为 \(O(H/\sqrt m)\)。

并且
\[
 \int(x-1)^2U_\pm(x)^2e^{-x}dx=o(\sqrt m).
\]
由 Christoffel–Darboux 公式，乘 \(x-1\) 后窗口两端仅有 \(O(1)\) 个大小 \(O(m^{3/4}/H)\) 的系数。内部 \(O(H)\) 项是相邻两次公式的差，大小 \(O(m^{1/4}/H)\)，因 \(L_{i+1}(1)-L_{i-1}(1)=O(i^{-3/4})\)。

在 \(L^2(w)\) 中 \(U_+/\psi\) 表示求值泛函，投影到次数小于 \(m\) 的多项式空间便是 \(K^1(1,\cdot)\)。由 \(1/\psi\le(1+x)/2\) 及上述集中估计，其平方范数至多 \((1+o(1))e\sqrt m/\pi\)。另一边用 \(xU_-\) 作试验多项式，由 \(x^2\psi\le(x+x^2)/2\) 得相同的平方范数上界，且在 1 处取值渐近于 \(e\sqrt m/\pi\)。故投影前后平方范数都渐近于此数，其差为 \(o(\sqrt m)\)。这同时证明了集中性，因为投影前的平方质量在 1 的固定邻域外为 \(o(\sqrt m)\)。同一上界以靠近 1 的 \(c\) 代替求值点可得 \(K^1(c,c)=O(\sqrt m)\)，余弦展开在固定小邻域上一致。

令 \(\rho=w_c/w\)。由割线积分公式，当 \(|c-1|=O(m^{-1/2})\) 时 \(\rho=1+O(m^{-1/2})\) 对全部 \(x>0\) 一致，且 1 附近有 \(|\rho(x)-\rho(1)|\ll m^{-1/2}|x-1|\)。因此若 \(K^c(1,c)=0\)，则
\[
 K^1(1,c)=\int K^1(1,x)K^c(c,x)(\rho(x)-\rho(1))w(x)dx=o(1).
\]
此处第一核乘权差后的二范数为 \(o(m^{-1/4})\)，第二核二范数为 \(O(m^{1/4})\)。

## 微分系统与相位

采用[常数变基](gamma_laguerre_ladder_zh.md)的 \(E_m\)。对 \(u=\sqrt m(x-1)\)，去迹后的向量满足
\[
 Z'=\left(E_m(1)+\frac{u}{\sqrt m}
 \begin{pmatrix}0&-1\\0&0\end{pmatrix}+o(m^{-1/2})\right)Z
\]
在固定紧区间上一致。\(E_m(1)\) 的对角元为零，因此可用趋于单位阵的实常数对角矩阵变基，把它变为 \(\omega_m\bigl(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\bigr)\)，\(\omega_m=\sqrt{\det E_m(1)}\to1\)，误差形式不变。写 \(Z=r(\cos\theta,-\sin\theta)^\top\)，得到
\[
 \theta'(u)=\omega_m-\frac u{\sqrt m}\sin^2\theta(u)+o(m^{-1/2}),\qquad
 r(u)/r(0)=1+O(m^{-1/2}).
\]

由 Christoffel–Darboux 公式，\(K^1(1,x)/K^1(1,1)\) 恰为
\[
 g_m(u)\frac{r(u)}{r(0)}
 \frac{\sin(\theta(u)-\theta(0))}{u\,\theta'(0)},
\]
其中 \(g_m\) 是去迹时除掉的标量与中心值的比，因原系统迹除以 \(x\) 在 1 附近一致有界，\(g_m=1+O(m^{-1/2})\)。所有常数变基行列式已被分母消去。因此真实根处 \(u_\pm=\sqrt m(c_\pm-1)\to\pm j\pi\) 满足
\(\theta(u_\pm)-\theta(0)=\pm j\pi+o(m^{-1/2})\)。

置 \(L=j\pi\)。积分给
\[
 \omega_m u_\pm=\pm L+\frac1{\sqrt m}
 \int_0^{\pm L}s\sin^2(\theta(0)+s)\,ds+o(m^{-1/2}).
\]
两个积分的和恰为 \(L^2/2\)，因为 \(\int_0^L s\cos(2s)ds=0\)。故
\((u_++u_-)/2=L^2/(4\sqrt m)+o(m^{-1/2})\)。最后取
\(t^\pm=\gamma+\log(1+u_\pm/\sqrt m)\)，二次项贡献 \(-L^2/(2m)\)，得到所述中点公式。

[浮点检查](../check_gamma_laguerre_inertia.py)取 \(n=64,256,1024,2048\)，第一个中点偏差与 \(-\pi^2/(4n)\) 之比分别约为 \(0.8558,0.9288,0.9831,1.0076\)。最后一组前四个比值介于 1.007 和 1.017 之间。

令 \(m_{n,j}=(t_{n,j}^++t_{n,j}^-)/2\)。于是 \((4m_{n,1}-m_{n,2})/3=\gamma+o(1/n)\)。两倍素数幂维数上，\(p^a\) 乘这个线性组合后实误差趋于零，但组合仍是代数数，且其他素数的分母和其余共轭尚未受控。

## 非对称三点消元

前文积分有精确表达式。对任意固定非零整数 \(j\)，令 \(\tau_j=t_{n,|j|}^{\operatorname{sgn}j}\)。有
\[
 \int_0^{j\pi}s\sin^2(\theta(0)+s)\,ds
 =\frac{j^2\pi^2}4-\frac{j\pi}4\sin(2\theta(0)).
\]
因此存在与 \(j\) 无关的实数列 \(a_n\sim\pi/\sqrt n\)，满足
\[
 \tau_j=\gamma+j a_n-\frac{j^2\pi^2}{4n}+o(1/n).
\]
可取 \(a_n=\pi/(\sqrt m\,\omega_m)-\pi\sin(2\theta(0))/(4m\omega_m)\)。于是
\[
 \xi_n=\frac{3\tau_1+\tau_{-1}-\tau_2}3=\gamma+o(1/n).
\]
在[局部二次剩余](gamma_laguerre_local_zh.md)的维数上，非对称权重还能保证此数本身无理。
