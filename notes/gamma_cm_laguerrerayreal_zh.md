# 平移系数的实端极限

沿用[一阶系数](gamma_cm_laguerrerayshift_zh.md)的有理数 \(c_r\)。定义
\[
 F=\operatorname{PV}\int_0^\infty\frac{e^{-u}}{1-u}\,du,\qquad
 S=-\int_0^\infty e^{-u}\frac{\log|1-u|}{u}\,du .
\]
则
\[
 \lim_{r\to\infty}\left(-2-2S+c_r+2\frac{P_r}{Q_r}F\right)
 =-\frac{\pi^2}3 .
\]
以下先保留每个 r 的完整表达，再取实极限。

## 阶乘尾项

记 \(H_r^{(2)}=\sum_{k=1}^r k^{-2}\)。由[调和数分离](gamma_cm_laguerreray_zh.md)，
\[
 D_{r,p}=-2H_r^{(2)}+\chi'(r).
\]
这是把 \(H_{t+r}\) 写成 \(H_t+\sum_{j=1}^r1/(t+j)\) 后逐项展开。解析级数在每个整数剩余类收敛，Q 在 r 处非零。令 \(\chi_{\le r}\) 是定义 \(\chi\) 时把 Q 和 K 的级数都截到 r 得到的函数。超过 r 的项在 r 至少有二重零点，只有 Q 的二阶导数受影响。因此
\[
 D_{r,p}=-2H_r^{(2)}+\chi_{\le r}'(r)-\frac{2}{Q_r}T_{r,p},
 \qquad T_{r,p}=\sum_{j\ge0}\frac{(r!)^2(j!)^2}{(r+j+1)!}.
\]

定义 \(I_{a,p}=\sum_{j\ge0}j!/(j+a+1)\)。用 beta 积分的有理数恒等式及移项，有
\[
 T_{r,p}=r!\sum_{a=0}^r(-1)^a\binom ra I_{a,p},\quad
 I_{0,p}=S_p,\qquad (a+1)I_{a+1,p}+I_{a,p}=F_p+1/(a+1).
\]
最后一个等式来自把 \((a+1)/(j+a+2)\) 改写成 \(1-(j+1)/(j+a+2)\)。故右侧是 \(1,S_p,F_p\) 的有理线性组合。由前文跨素数的独立性，该组合的三个系数与 \(D_{r,p}\) 的原公式逐个相同。

## 实端的同一递推

沿射线 \(L=e^{i\pi/4}\mathbb R_+\) 令
\[
 B(t)=\Re\int_L\frac{e^{-u}}{1-tu}\,du,\qquad
 I_a=\int_0^1 t^a B(t)\,dt .
\]
在 \(0\le t\le1\) 上分母模至少 \(1/\sqrt2\)，所以 B 一致有界。转动路径并在极点上方绕过，得 \(B(1)=F\)。先作 t 积分再转动路径，得 \(I_0=S\)，对数奇点的小圆弧积分趋零。分部积分有
\(t^2 B'(t)+(t-1)B(t)=-1\)。对 \(t^{a+2}B(t)\) 求导积分得到
\((a+1)I_{a+1}+I_a=F+1/(a+1)\)。
故原公式换为 F、S 后保持等式，只需将尾项换为
\[
 T_r=r!\int_0^1(1-t)^r B(t)\,dt=O(r!/(r+1)).
\]
由于 \(Q_r\ge r!\)，除以 \(Q_r\) 后趋零。

## 截断部分的导数

令 k 取 \(0,\ldots,r\)，概率为 \(w_k(r)/Q_r\)。写
\(j=r-k,\ d_k=2(H_r-H_j),\ b_k=2(H_r^{(2)}-H_j^{(2)})\)。
由权重的对数导数为 \(d_k\)、二阶对数导数为 \(-b_k\)，
\[
 \chi_{\le r}'(r)=
 -\frac{2/(r+1)^3+\mathbb E(d_k)/(r+1)^2}{Q_r}
 +\mathbb E b_k-\operatorname{Var}(d_k)-\operatorname{Cov}(H_k,d_k).
\]
j 的权重正比于 \(\binom rj/j!\)，相邻比为 \((r-j)/(j+1)^2\)。对固定 \(0<\epsilon<1/2\)，在 \(|j/\sqrt r-1|>\epsilon\) 的部分，质量至多 \(O_\epsilon(e^{-c_\epsilon\sqrt r})\)，因为从偏差 \(\epsilon/2\) 到 \(\epsilon\) 的相邻比在远离峰值的方向一致小于 1。故 \(b_k\) 期望趋零，而 \(d_k-\log r\) 与 \(H_k-\log r-\gamma\) 在均方下趋零。确实，区间内前者绝对值至多 \(O(\epsilon)+o(1)\)，后者为 \(o(1)\)，区间外对数增长由尾界吸收。先令 r 趋于无穷再令 \(\epsilon\) 趋零。
所以截断导数趋零。结合 \(H_r^{(2)}\to\pi^2/6\) 得证。

这个实极限给出
\[
 \lim c_r=2+2S-2GF-\pi^2/3 .
\]
它消去了 \(\gamma\) 的显式一次项，仍需研究保留常数项的比较。
