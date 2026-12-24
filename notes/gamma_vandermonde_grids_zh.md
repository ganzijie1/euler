# 用范德蒙德行列式控制多网格整数求导权重

令 \(d\ge4\) 为偶数，\(M=\operatorname{lcm}(1,\ldots,d)\)。给定 \(2\le k\le\sqrt{2d\log d}\)，令 \(J=\operatorname{lcm}(1,\ldots,k)\)。存在支撑于 \([-d,d]\) 有理数的有限整数权重 \(a_x\)，满足
\[
 \sum_x a_x f(x)=f'(0)\quad(\deg f\le d),\qquad
 \operatorname{den}(x)\le Jd,\qquad
 \log\sum_x|a_x|=O(k+d\log k/k).
\]
取 \(k\asymp\sqrt{d\log d}\)，分母与权重总量均在 \(\exp(O(\sqrt{d\log d}))\) 以内。取 \(k\asymp\log d\) 时，单点分母是多项式大小，权重总量为 \(\exp(O(d\log\log d/\log d))\)。

## 同时在多个单位根处消失

令 \(a=(d+1)/\binom k2\)。构造
\[
 H(X)=\prod_{j=1}^{k-1}(1-X^j)^{b_j},\qquad \sum b_j=d+1
\]
使所有 \(b_j\) 都是非负整数，\(\log\|H\|_1=O(k+d\log k/k)\)。这里范数是系数绝对值之和。

先取实权重 \(a(k-j)\)。\(V(X)=\prod(1-X^j)^{k-j}\) 乘单项式和符号便是节点 \(1,X,\ldots,X^{k-1}\) 的范德蒙德行列式，故单位圆上 \(|V|\le k!\)，闭圆盘内也成立。

将每个实权重独立随机取上下相邻整数，保持期望。在半径 \(\rho=1-1/(4dk)\) 上等距取 \(4dk\) 个点。对每个点，\(|\log|1-X^j||=O(\log d)\)。由 Hoeffding 不等式和并集界，可同时使所有点的对数偏差绝对值为 \(O(\sqrt{k\log d}\log d)\)，总次数权重之差为 \(O(\sqrt{k\log d})\)。增减相同差额的因子使 \(\sum b_j=d+1\)，保持前一误差阶。这个误差是 \(O(k+d\log k/k)\)，可按 \(k\le\sqrt d\) 和 \(k>\sqrt d\) 分别验证。次数小于 \(4dk\)，离散 Fourier 反演及 \(\rho^{-4dk}=O(1)\) 给出所需系数界。

## 跨网格取整

记 \(F(X)=\sum_{i=-d/2}^{d/2} f_iX^i\) 为[中心求导公式](gamma_grid_derivative_zh.md)在步长 1 上的 Laurent 多项式，故 \(F(e^z)=z+O(z^{d+1})\)，\(MF\) 系数为整数，\(\|F\|_1=O(\log d)\)。用[分母拆分](gamma_split_grids_zh.md)中的 \(c_0,c_p,P_p\)。对每个 \(p\) 写
\[
 G_p(X)=c_pM\left(F(X^J)-P_p^{-1}F(X^{JP_p})\right)/H(X).
\]
这是有理系数 Laurent 多项式，因为 \(H\) 的根都是 \(J\) 次单位根，分子在每个根至少消失 \(d+1\) 阶。记 \([G_p]\) 为逐系数取最近整数。选取步长 \(1/(JP_p)\) 的整数权重多项式
\[
 C_p(X)=c_pM F(X^J)-H(X)[G_p](X).
\]
另加步长 \(1/J\) 的 \(c_0 M F(X^J)\)。把相同位置合并，所得指数和为
\[
 \sum_x a_x e^{xz}
 = F(e^z)+\sum_p H(e^{z/(JP_p)})(G_p-[G_p])(e^{z/(JP_p)}).
\]
第一项的系数来自 \(c_0M+\sum c_pM/P_p=1\)。这说明求导精确到 \(d\) 次。每个 \(G_p\) 的指数范围包含于 \([-dJP_p/2,dJP_p/2-\deg H]\)，零多项式时无需此界。因此合并后总权重至多 \(O(\log d)+O(d^3 J)\|H\|_1\)。由 \(\log J=O(k)\) 得结论。

## Gamma 乘积的主项

取整数 \(T\ge d^2,\ m=d/2\)，合并后的整数权重给出
\[
 B=\prod_x \Gamma(1+x/T)^{-Ta_x},\qquad
 \log B-\gamma=(-1)^{m+1}\frac{(m!)^2\zeta(d+1)}{(d+1)T^d}\,(1+O(1/m)).
\]
中心项 \(F\) 的贡献由[原双边界](gamma_grid_derivative_zh.md)给出。其余每个移位的 \(H\) 对 \(\phi(x)=-T\log\Gamma(1+x/T)\) 的作用是 \(d+1\) 阶混合差分，绝对值至多
\[
 \max_{|x|\le m}|\phi^{(d+1)}(x)|\left(\frac{k}{JP_p}\right)^{d+1}
 \ll d!\,T^{-d}\left(\frac{k}{JP_p}\right)^{d+1}.
\]
这里使用对数 Gamma 的高阶导数级数。全部移位的总系数绝对值至多 \(O(d^3J)\)。因 \(J\ge k,\ P_p>\sqrt d,\ d!/(m!)^2\le 2^d\)，误差相对于中心主项是 \(\exp(-\tfrac12 d\log d+O(d))\) 以内。

例如取 \(k=\lceil\sqrt{d\log d}\rceil,\ T=\lceil e^k\rceil\)。所有 Gamma 自变量的分母及指数绝对值之和都至多 \(\exp(O(k))\)，而
\[
 \log|\log B-\gamma|=-(1+o(1))dk .
\]
该结论仍未给出 \(B^b\) 与 \(e^a\) 的下界。各点的分母最小公倍数允许远大于单点分母。

[精确检查](check_gamma_vandermonde_grids.py)使用确定的整数重数验证求导恒等式。\(d=32,k=4\) 时得到 82654 个非零权重，单点分母最大 384，权重绝对值之和 30403855702。随机取整只用于存在性的系数上界。

