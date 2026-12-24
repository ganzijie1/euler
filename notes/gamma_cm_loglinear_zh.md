# 两个伸缩给出线性尺度的有限节点估计

在[有限节点估计](gamma_cm_logfinite_zh.md)的设置中取 \(H=\lfloor N/64\rfloor\)，允许 \(2\le m\le\epsilon H/\log H\)。有绝对常数 \(c,\epsilon>0\) 使
\[
 |g(j)-g(2)\log j/\log 2|\le e^{-cH},\qquad 1\le j\le H.
\]

## 两个近似周期

用前文的 \(G\)，对 \(k=2,3\)，在 \(H\le x\le 8H\) 的每个中心考虑
\[
 G(kz)-G(z)-g(k).
\]
它在 \(|z-x|\le H/4\) 上全纯，模至多 \(e^{C\epsilon H}\)（对充分大的 \(N\)）。这里 \(g(2),g(3)\) 也有此界，可由大整数节点处的差读出。圆盘内整数点都是零点。取最近的 \(\lfloor H/1000\rfloor\) 个整数，用圆周上的 Cauchy 插值余项，在 \(|z-x|\le H/1000\) 上得到 \(e^{-c_0H}\) 的界，因为每个距离比至多 \(1/50\)，且可先固定充分小的 \(\epsilon\)。

置 \(a=\log 2,\ b=\log 3,\ f(u)=G(He^u)-u g(2)/a\)。在 \(0\le\Re u\le 3a,\ |\Im u|\le\rho\) 上取充分小的绝对常数 \(\rho>0\)。于是
\[
 f(u+a)-f(u)=O(\eta),\qquad
 f(u+b)-f(u)=g(3)-b g(2)/a+O(\eta),\quad \eta=e^{-c_0H}.
\]
沿实轴对第二式在 \([0,a]\) 积分，用第一式将平移后的积分逐段移回，得常数项也是 \(O(\eta)\)。

## 控制全部频率

在 \([0,a]\) 上取 Fourier 系数 \(F_n\)。将实轴上的函数按周期 \(a\) 重复，平移 \(b\) 后逐点差至多 \(O(\eta)\)，端点任取一侧。故
\[
 |F_n|\,|e^{2\pi i n b/a}-1|\ll\eta .
\]
对 \(n>0\)，取最接近 \(nb/a\) 的整数 \(q\)。由 \(|3^n-2^q|\ge1\) 和中值定理，第二因子至少为 \(c_1 3^{-n}\)。因此对 \(0<|n|\le\delta H\)，固定充分小的 \(\delta>0\) 后，系数一致指数小。

对其余频率把积分路径沿虚轴移至 \(-\mathrm{sgn}(n)\rho\) 的高度。两条竖边合并时只出现第一式的误差，故
\[
 |F_n|\ll e^{C'\epsilon H-2\pi\rho|n|/a}+\eta/|n|.
\]
把 \(\epsilon\) 进一步减小后，Parseval 给出 \(\|f-F_0\|_{L^2[0,a]}\le e^{-c_2 H}\)，其中 \(c_2\) 可与缩小后的 \(\epsilon\) 无关。Cauchy 导数界给出 \(\|f'\|_\infty\le e^{C''\epsilon H}\)，在端点附近可直接用 \(G\) 在稍大复邻域内的原始上界。若最大偏差为 \(M\)，至少有长度 \(\gg\min(1,M e^{-C''\epsilon H})\) 的区间偏差不小于 \(M/2\)。再次缩小 \(\epsilon\) 得一致指数小。由第一式推广到 \([0,2a]\)。

因此 \(G(x)-g(2)\log x/a\) 在 \([H,4H]\) 上与常数相差指数小。对 \(j<H\) 取 \(k=\lceil H/j\rceil\)，比较 \(jk,(j+1)k\)，再将差相加即得结论。

## 正核边界

在[统一逼近](gamma_cm_loguniform_zh.md)中用这里的 \(H\)，取 \(m=\lfloor\epsilon H/\log H\rfloor\)。原证明只需 \(H\) 以下的指数小误差和 \(m\log H\le\epsilon H\)，故
\[
 \gamma-C/N\le\xi_{m,N}<\gamma .
\]
另一方面 \(\xi_{m,N}\le \xi_m\)，由[边界方程](gamma_cm_boundary_zh.md)知 \(\gamma-\xi_m\sim1/(m\log m)\)。所以此选参下误差恰为 \(\Theta(1/N)\)。该论证不依赖 Schanuel，未控制取得内部有理点的分母。
