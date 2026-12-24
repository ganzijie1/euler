# 多尺度整数修正所需绝对积分的指数阶

沿用[多尺度有理修正](gamma_bt_binetjoint_zh.md)的假设与输出格。固定 \(2\le k\le m\)，若 \(y\in (u_k/v_k)\mathbb Z,\ |y|\le1\)，则保持前 \(k-1\) 行为零、使第 \(k\) 行等于 \(y\) 的整数修正可达到
\[
 \|K_z\|_*\le e^{C_m d/\log d}|y|+e^{-4d\log d},\qquad
 \log(1+\|z\|_1)=O_m(d^{3/2}\log d).
\]
仍要求零质量、零对数和、前 \(d\) 个倒数矩为零，支撑在 \([c_m N,N]\)。由[伸缩上界](gamma_bt_binetscalegap_zh.md)，若 \(e^{-3d\log d}\le |y|\le1\)，最小绝对积分与 \(|y|\) 之比的对数为 \(\Theta_m(d/\log d)\)。

## 将集中多项式写成差分

取[集中多项式](gamma_bt_binetwindow_zh.md)的 \(P,q,I_s\)。取 \(\ell=\lceil d^{3/2}\rceil,\ a\asymp_m d^2\)，并设
\[
 D(X)=\prod_{n=a}^{a+\ell}(1-X/n),\quad
 E(X)=\sum_{h=0}^{\lfloor\ell/8\rfloor}[X^h]D(X)\,X^h,\quad
 R(X)=-P(X/\mathrm i)E(X)/X.
\]
因 \(P\) 为偶多项式且在零点有高阶零点，\(R\) 为实多项式，被 \(X^{d+1}\) 整除，次数至多 \(\ell/6\) 对充分大 \(d\) 成立。令
\[
 W=\frac{(-1)^\ell\prod_{n=a}^{a+\ell}n}{\ell!}
 \Delta^\ell[R(n)e_n]_{n=a}.
\]
对任意 \(t>0\)，由 \(t^2/(n^2+t^2)=t\Im(1/(n-\mathrm it))\)，经多项式除法得到
\[
 K_W(t)=t\Im(R(\mathrm it)/D(\mathrm it))
       =P(t)\Re(E(\mathrm it)/D(\mathrm it)).
\]
权重的质量及所需倒数矩为零。对数和将在下一步消去。

对 \(t\le\ell\)，用 \(|D(\mathrm it)|\ge1\) 和
\[
 |[X^h]D(X)|t^h\le\binom{\ell+1}h(t/a)^h
\]
求和，得到 \(|1-E(\mathrm it)/D(\mathrm it)|\le e^{-c\ell\log d}\)。对全部实 \(t\)，分子绝对值至多 \(\prod(1+|t|/n)\)，故商的模至多 \(2^{(\ell+1)/2}\)。又由集中多项式的右尾估计与归一化，\(t\ge\ell\) 时 \(P(t)\le e^{t+O(d)}\)。相乘并积分得到
\[
 \int_0^\infty |K_W(t)-P(t)|\,d\rho(t)\le e^{-c\ell}.
\]
对 \(t\) 换成 \(t/s,\ s\ge1\) 此误差界仍成立。

## 分开各尺度

令 \(\delta_h\) 将权重下标乘以正整数 \(h\)。取 \(h_b=M^b,\ 0\le b<k\)，其中 \(M\) 为充分大的固定整数，取 \(a\) 足够小使 \(2h_{k-1}(a+\ell)\le N_0\)，\(N_0\) 见多尺度修正。用列
\[
 W_b=(\delta_{h_b}-\delta_{2h_b})W.
\]
因 \(W\) 质量为零，对数和消失。各列绝对积分至多 3。第 \(j\) 行取负号后为
\[
 I_{jh_b}-I_{2jh_b}+O(e^{-c\ell})
 = I_{jh_b}(1+O(e^{-c' q})).
\]
这里集中多项式取固定 \(L=2mM^{m-1}\)。令该矩阵为 \(B\)。每项绝对值在 \(e^{-O_m(q)}\) 与 2 之间。相邻两行的比 \(B_{j+1,b}/B_{j,b}\) 在 \(e^{-C_3h_bq}\) 与 \(e^{-c_3h_bq}\) 之间，其中常数绝对。取 \(M>2C_3/c_3\)。行列式展开中，将较大的列下标分配给较小的行下标所对应的反序排列占优。确实，若相邻两行分到递增的列下标，则交换后该项绝对值至少增大 \(e^{c_3 q}\) 倍。迭代至反序排列，其他 \((k!-1)\) 项之和为主项的 \(o(1)\)。

由余子式公式，逆矩阵范数至多 \(e^{O_m(q)}\)，故可用实系数精确实现 \((0,\ldots,0,y)\)，绝对积分至多 \(e^{O_m(q)}|y|\)。

## 取整

将实解按各列中的 \(R(n)\) 展开成下列整数列的实线性组合
\[
 \Delta^\ell[n^r(e_{h_b n}-e_{2h_b n})]_{n=a},
 \qquad d+1\le r\le \ell/6.
\]
每列单独满足全部齐次约束。由上述简单极点公式，其绝对积分至多
\[
 \frac{4\ell!}{\prod_{n=a}^{a+\ell}n}
 \int_0^\infty\frac{t^r}{e^{2\pi t}-1}\,dt
 \le e^{-c\ell\log d}.
\]
末式因 \(\log(\ell!/a^\ell)\le-(1/2)\ell\log d+O_m(\ell)\)，而 \(\log(r!)\le(1/4)\ell\log d+O(\ell)\)。实系数的对数高度上界为 \(O_m(\ell\log d)\)，由 \(P\) 的系数界及 \(\prod(1+1/n)\) 得出，这里高度仅指 \(\log(1+|c|)\)。

按[逐行复原](gamma_bt_binetjoint_zh.md)将所有系数取到最近的 \(B_0^k\) 倍数，\(B_0=P_0\prod_{j=1}^k u_j\) 为该篇的整数。取整产生的总绝对积分至多 \(e^{-c'\ell\log d}\)，再用同一篇的 \(k\) 步格修正即可。此过程把各行恢复到指定的精确值。所用整数列本身的对数高度为 \(O_m(\ell\log d)\)，得结论。
