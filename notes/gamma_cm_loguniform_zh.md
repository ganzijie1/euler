# 正核的统一逼近

设 \(H=\lfloor\sqrt{N/8}\rfloor,\ m=\lfloor \epsilon H/\log H\rfloor\)，\(\epsilon>0\) 为充分小的固定常数。存在绝对常数 \(C\)，使[有理正核](gamma_cm_logcone_zh.md)中下标不超过 \(N\) 的边界满足
\[
 \gamma-C/\sqrt N\le\xi_{m,N}<\gamma .
\]
不需采用 Schanuel 结论。

## 三个测量方向

令 \(P\) 为关于 \(X=e^{-t}\) 的多项式，\(d\sigma=t^{m-1}e^{-t}dt/m!\)。考虑三个实数
\[
 B=\int P\,d\sigma,\quad L=H\int (t-1)P\,d\sigma,\quad
 Z=H^2\int\phi(t)P\,d\sigma,\qquad \phi(t)=(t-1)\log t .
\]
对满足全部素数约束的 \(P\)，有 \(L=H(A-B)\) 和 \(Z=H^2((H_m-\gamma)A-(H_{m-1}-\gamma)B)\)。

设 \(\lambda A+\mu B\) 为有限矩锥的归一化非负对偶，先令 \(|\lambda|+|\mu|=1\)。由[有限对偶估计](gamma_cm_logfinite_zh.md)及 \(m\log N\ll\epsilon H\)，存在正测度 \(\nu\) 和常数 \(c\) 使
\[
 \int P\,d\nu=uB+vL+wZ+O(\|P\|_1e^{-c_0H})
\]
对任意次数小于 \(H\) 的多项式成立，\(\|P\|_1\) 为系数绝对值和。这里 \(u,v,w\) 由
\[
 u+vH(t-1)+wH^2\phi(t)=
 \lambda t+\mu+mc(\phi(t)-(H_m-\gamma)t+H_{m-1}-\gamma)
\]
确定。由反解知 \(|u|+|v|+|w|\gg1/(H^2\log H)\)。故可再除以这个和，使三个系数的绝对值和为 1，误差只增一个多项式因子，同时 \(\nu\) 仍为正。对满足全部素数约束的目标矩有 \(uB+vL+wZ\) 等于同一正因子倍的对偶值。

## 有限分辨率的测试多项式

用[此前的 Jackson 核](gamma_cm_lograte_zh.md)，取 \(d=\lfloor\delta H\rfloor\)，先取固定的充分小 \(\delta>0\)，再将 \(\epsilon\) 取得足够小。令 \(X=(1+\cos\theta)/2\)，对每个固定实数 \(s\) 取
\[
 P_s=m!e^m X^{m-1}\big[J_d(\theta-\theta_s)+J_d(\theta+\theta_s)\big],
 \quad e^{-(1+s/H)}=(1+\cos\theta_s)/2 .
\]
这是次数小于 \(H\) 的非负多项式，系数和至多 \(\exp(m\log m+O(m+d))\)，因此误差趋零。它在 \(d\sigma\) 下给出 Jackson 核乘以密度
\[
 R_m(t)=t^{m-1}e^{-m(t-1)} .
\]
在 \(t=1+z/H\) 且 \(z\) 有界时此密度一致趋于 1，且对 \(m\ge2\) 有 \(R_m\le R_2\)，因为 \(\log t\le t-1\)。

于是对每个固定 \(s\)，当 \(N\) 趋于无穷时，三个矩趋于
\[
 (B,L,Z)\longrightarrow C_0(1,s,s^2+V)
\]
其中 \(C_0,V>0\) 不依赖于 \(s\)。具体地，设 \(b=(d\theta/dt)|_{t=1}>0\)，在 \(z=H(t-1)\) 坐标中极限密度为
\(\delta(\sin(\delta b(z-s)/2)/(\delta b(z-s)/2))^4\)。其总质量和归一化方差给出上述常数。支配收敛可在 \(1/2<t<2\) 上用 \(O_s((1+|z|)^{-4})\) 估计密度，在外部用 \(O(d^{-3})\) 乘以 \(R_2\)，即使乘上 \(H^2\phi(t)\) 后贡献也趋零。

## 确定目标斜率

取 \(y=\gamma-C_1/H\)，令 \(A=m(H_{m-1}-y),\ B=A+1\)。则
\[
 (1,L/B,Z/B)\to (1,-1/\epsilon,C_1/\epsilon).
\]
选 \(C_1\) 使 \(C_1/\epsilon>1/\epsilon^2+V\)。若无穷多次目标不在矩锥内部，可取非正于目标的归一化对偶，并令 \(u,v,w\) 沿子列收敛。由测试多项式，极限泛函在整个抛物线 \((1,s,s^2+V)\) 上非负。极限目标严格处于它的凸包的相对内部，故非零泛函在该点严格为正（若恒为零则三系数皆零）。这与非正矛盾。最后由矩锥内部的有理逼近得出上确界下界。

