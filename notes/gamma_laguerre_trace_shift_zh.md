# 移动乘法因子后的有理迹及指数积分余项

将[矩阵](gamma_laguerre_pencil_zh.md)中的乘法因子 \(x-1\) 改为 \(x+z\)，\(z>0\)。保留 \(\log x+\gamma-t\) 因子，取维数 \(n\)。各矩阵元在 \(z,t\) 上为有理系数多项式。令 \(\mathcal T_n(z)\) 为全部广义特征根之和。写
\[
 w_k(z)=\binom nk z^k/k!,\quad F_n=\sum_{k=0}^n w_k=L_n(-z),\quad
 U_n=\sum w_k H_k,\quad V_n=\sum w_k H_{n-k}.
\]
有
\[
 \mathcal T_n(z)=n(H_n-1)+H_n-U_n/F_n .
\]
事实上在标准 Laguerre 基下，变换后的常数矩阵为 \(T R-n e_{n-1}R_{n,*}\)，\(T\) 为乘 \(x+z\) 的压缩。三项递推给 \(T^{-1}e_{n-1}=(L_i(-z))_{i<n}/(nF_n)\)。故迹为 \(\sum_{i<n}H_i+\sum_{i<n}L_i(-z)/((n-i)F_n)\)。比较系数或对 \(L_n^{(\alpha)}(-z)\) 求参数导数即得。

## 余项

对 \(z>0\)，
\[
 2U_n-V_n-(\log z+\gamma)F_n
 =G_n(z)-n!\sum_{j=0}^\infty
 \frac{(-1)^j j! z^{n+1+j}}{((n+1+j)!)^2},
\quad
 G_n(z)=e^{-z}\int_0^\infty\frac{e^{-t}t^n}{(t+z)^{n+1}}\,dt .
\]

令 \(\mathcal D=z\partial_z^2+(1+z)\partial_z-n\)。由 \((k+1)^2 w_{k+1}/z=(n-k)w_k\) 可知 \(\mathcal DF_n=0\)，而
\(\mathcal D(2U_n-V_n)=2F_n'+F_n-z^n/n!\)。左侧余项经 \(\mathcal D\) 后为 \(-z^n/n!\)，与右侧级数的负值经 \(\mathcal D\) 后相同。又
\[
 G_n(z)=\int_1^\infty e^{-zu}(1-1/u)^n\,du/u .
\]
直接对 \(e^{-zu}(u-1)(1-1/u)^n\) 分部积分可核对 \(\mathcal D G_n=0\)。在零点 \(G_n-G_0\to-H_n\)，由 \(u\mapsto 1/u\) 及支配收敛得到。故两边之差为趋于零的齐次解，必恒零，因为 \(F_n,G_n\) 构成一组基。

当 \(z=1\) 时 \(n!F_n=Q_n\)，且 \(n!(2U_n-V_n)=p_n-1/(n+1)^2\)，正好回到[前面的正积分公式](gamma_positive_laguerre_zh.md)。

## 唯一变号点

记 \(T_n(z)\) 为 \(G_n\) 后面被减去的级数。由两次 beta 积分，
\[
 T_n(z)=\frac{z^{n+1}}{n!}\int_0^1\int_0^1(1-u)^n(1-v)^n e^{-zuv}\,du\,dv.
\]
这是正的严格增函数，可把 \(zu\) 换作积分变量验证。\(G_n\) 正且严格递减，从无穷大降到零。故有唯一 \(\rho_n>0\) 使 \(G_n=T_n\)。于是
\[
 R_n(z)=(2U_n(z)-V_n(z))/F_n(z)
\]
在 \(z<\rho_n\) 时严格大于 \(\gamma+\log z\)，在 \(z>\rho_n\) 时严格小于它。

令 \(w\) 为 \(1+w+2\log w=0\) 的唯一正根，\(\lambda_0=w^2/(1+w)\)。有
\[
 \rho_n=\lambda_0 n+\frac{w^2}{(1+w)^2}\log n+O(1),
\quad \lambda_0=0.15441111937\ldots
\]

对 \(\lambda\) 在正紧区间内，取 \(u>1\) 满足 \(\lambda u(u-1)=1\)。由上面的积分表示，记 \(g(\lambda)=\lambda u-\log(1-1/u)\)，则
\[
 G_n(\lambda n)\asymp n^{-1/2}e^{-ng(\lambda)},\qquad
 T_n(\lambda n)\asymp n^{-3/2}e^{n(1+\log\lambda)}.
\]
第一式使用唯一非退化极小点 \(u\) 的拉普拉斯估计，第二式的双积分上界为 \((n+1)^{-2}\)，在 \([0,1/n]^2\) 上得到同阶下界。\(g+1+\log\lambda\) 严格递增，且令 \(w=1/(u-1)\) 后等于 \(1+w+2\log w\)。其在零点处的导数为 \(u+1/\lambda=(1+w)^2/w^2\)，比较两式的对数给出变号点展开。
