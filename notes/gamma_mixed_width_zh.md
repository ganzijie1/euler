# 整数矩阵判据的分辨率为双对数除以对数平方

对[去掉辅助参数的两组矩阵](gamma_mixed_pair_zh.md)，令 \(I_N\) 为使两矩阵同时正定的实参数区间，矩阵大小为 \(N+1\)。以下推导待复核。两个端点到 \(\gamma\) 的距离均为
\[
 \asymp \frac{\log\log N}{(\log N)^2}.
\]
这说明直接扩大此类行列式的阶数以排除邻近有理数代价很大。

## 化为偶多项式

两个距离分别是
\[
 \min_{\deg P\le N,\ P\ne0}
 \frac{\int_0^\infty w(x)P(x)^2 dx}{\int_0^\infty e^{-x}P(x)^2 dx},
 \qquad w=c|_{r=\gamma}\ \text{或}\ 32h-c|_{r=\gamma}.
\]
置 \(x=t^2,\ Q(t)=P(t^2)\)，分子分母在全实轴的权重分别为 \(a(t)=|t|w(t^2),\ b(t)=|t|e^{-t^2}\)。
由 \(A-e^{-x}=2x+O(x^2)\)，\(c|_{r=\gamma}\sim2x\log(1/x)\)，\(h\sim x\log(1/x)\)，有
\[
 a(t)\asymp |t|^3\log(e/|t|)\quad (0<|t|\le1).
\]
无穷远处 \(a(t)\) 是 \(e^{-2|t|}\) 乘上至多多项式量级的正因子，其倒因子也至多多项式增长。

## 比较权

对 \(\rho(t)=1/\cosh(\pi t)\)，定义
\[
 \sum_{j\ge0}p_j(t)z^j=(1+z^2)^{-1/2}\exp(2t\arctan z).
\]
由 \(\int_{\mathbb R}e^{ut}\rho(t)dt=1/\cos(u/2)\)（代换 \(v=e^{2\pi t}\) 后用 Beta 积分），两个生成函数的积分为 \(1/(1-zw)\)，故 \(p_j\) 正交归一。求导得
\(2tp_j=(j+1)p_{j+1}+jp_{j-1}\)，且 \(p_{2j}(0)=(-1)^j\binom{2j}j/4^j\)。

有一致估计 \(\sup_{|t|\le1}|p_j(t)|\ll(j+1)^{-1/2}\)。
事实上生成函数为 \((1+iz)^{-1/2-it}(1-iz)^{-1/2+it}\)。在半径 \(1-1/j\) 的圆上，其导数的绝对值积分为 \(O(\sqrt j)\)，因为两个奇点分离，各自附近只需积分 \((1/j+|\theta-\theta_0|)^{-3/2}\)。用导数的 Cauchy 系数公式除以 \(j\) 即得。

因此令 \(L=\log(N+2)\)，对次数至多 \(2N\) 的多项式，
\[
 \sup_{|t|\le1}|Q(t)|^2\ll L\int Q^2\rho.
\]
取 \(\delta=c_0/L\)，常数充分小，区间 \(|t|\ge\delta\) 承担至少一半的平方范数。其上
\(a\gg\delta^3\log(1/\delta)\rho\)，且
\(a\gg\delta^2\log(1/\delta)b\)。
内区间的分母积分至多 \(O(\delta)\int Q^2\rho\)，故总比值至少为 \(\gg\log L/L^2\)。

## 匹配上界

换用较慢衰减的概率权 \(d\mu(t)=\rho(t/\pi)dt/\pi\)，记 \(u_j=p_j(t/\pi)\)。
取非零光滑函数 \(\phi\)，支集包含于 \((1/4,3/4)\)，令
\[
 f_j=\phi((\log j)/L)\quad(j\ge1),\quad f_0=0,\qquad
 Q=\sum_j v_j f_j u_{2j},\qquad v_j=p_{2j}(0).
\]
对充分大 \(N\)，次数不超过 \(2N\)。因 \(v_j^2\asymp1/j\)，有 \(\|Q\|_\mu^2\asymp L\)。
三项递推及 \((2j+2)v_{j+1}=-(2j+1)v_j\) 给出
\[
 [u_{2j}](2t/\pi)^2 Q
 = v_j\big[(2j+1)^2(f_j-f_{j+1})+(2j)^2(f_j-f_{j-1})\big].
\]
取 \(f(x)=\phi(\log x/L)\)，括号内为
\(-4jf'(j)-4j^2 f''(j)+O(1/(jL))\)，
即 \(-4\phi''(\log j/L)/L^2+O(1/(jL))\)。
故 \(\int t^4 Q^2 d\mu\ll L^{-4}\|Q\|_\mu^2\)。

取足够大的常数 \(C\)，则 \(|t|>C/L\) 上的平方质量至多四分之一。由前述一致估计（换尺度后仍成立），足够小的 \(c>0\) 使 \(|t|<c/L\) 上质量也至多四分之一。中间区间给出分母下界 \(\gg L^{-1}\|Q\|_\mu^2\)。

另一方面，\(a(t)/(d\mu/dt)\ll |t|^3\log(e+1/|t|)\)，这是因为比较权在无穷远按 \(e^{-|t|}\) 衰减。内区间 \(|t|\le1/L\) 上该比值为 \(O(L^{-3}\log L)\)，外区间用四阶矩和 Hölder 不等式也得到分子至多 \(O(L^{-3}\log L)\|Q\|_\mu^2\)。相除得到同阶上界。

由此若参数与 \(\gamma\) 相距 \(\varepsilon\downarrow0\)，首次被排除的次数 \(N_*\) 满足
\[
 \log N_*\asymp \sqrt{\frac{\log(1/\varepsilon)}{\varepsilon}}.
\]
结论只适用于这里的两个固定矩阵族。
