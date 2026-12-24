# 最短关系中的公共因子与区间长度

沿用[相邻传送](gamma_ein_hp_transition_zh.md)和[三维尾项](gamma_hp_tail_linear_zh.md)。本节将最短关系必须变化的固定区间倍数改进到
\[
 \lambda>25/7.
\]
结论对每个固定有理 \(c\) 成立。这里的变化是指在 \([N,\lfloor\lambda N\rfloor]\) 中有两项相邻的最短关系经传送后不成比例，对所有充分大的 \(N\) 和任意最短关系选择成立。

## 公因子随下标的变化

令 \(F_n=n!\)，\(r_n=(q_n,s_n)\)，其中 \(r_0=(1,0),r_1=(2,1)\)，
\(r_{n+1}=2(n+1)r_n-n^2r_{n-1}\)。在整数格中取
\[
 \Lambda_n=\mathbb Z r_n+\mathbb Z n^2r_{n-1}.
\]
其指数为 \(F_n^2\)，且 \(\Lambda_{n+1}\subset\Lambda_n\)。因 \(\gcd(q_n,n^2q_{n-1})=1\)，存在模 \(F_n^2\) 唯一的 \(u_n\) 使
\[
 (D,E)\in\Lambda_n\quad\Longleftrightarrow\quad E\equiv u_n D\pmod{F_n^2}.
\]
包含关系给出 \(u_{n+1}\equiv u_n\bmod F_n^2\)。

固定既约比 \(a/b\)，\(b>0\)，令 \(m_n\) 是使 \(m_n(b,a)\in\Lambda_n\) 的最小正整数。对 \(n\le l\) 有
\[
 m_n=\frac{F_n^2}{\gcd(F_n^2,a-bu_l)}.
\]
若关系 \(xU_n+yV_n+z=0\) 为本原整数行且 \((D_n',E_n')=xr_n+yn^2r_{n-1}\) 的比值为 \(E_n'/D_n'=a/b\)，则
\[
 b m_n\le |D_n'|\le b m_n\operatorname{den}(c)\operatorname{lcm}(1,\ldots,n).
\]
事实上最小倍数对应互素的前两坐标，否则可以同时缩小。补上第三坐标所需的分母至多为式中最后两个因子的乘积。

在 \(N\le n\le l=\lfloor\lambda N\rfloor\) 内，\(\log m_n\) 一致地与某个凸函数相差 \(O_\lambda(N)\)。该函数为
\[
 \sum_{p\le l}\log p\ \max\{0,2n/(p-1)-v_p(a-bu_l)\},
\]
零的赋值取无穷大。由阶乘赋值公式，每个素数的误差至多 \(O(\log l)\)，用素数计数的 Chebyshev 上界求和即可。加上 \(\log b\) 后同样近似 \(\log|D_n'|\)，对方向的选择一致。
## 中间下标的限制

反设有任意长的上述整段保持相同方向。由传送公式，\(E_n'/D_n'\) 在整段恒定。分母非零由 \(D_n'U_n+yJ_n=-q_n z\)、\(J_n\sim F_n^2/e\) 和 \(|z|\le F_n^{1/2+o(1)}\) 可见。置 \(T=\log(N!)\)，写
\[
 w_N=-\log|X_c-a/b|/T,\qquad d_n=\log|D_n'|/T .
\]
由起点的[尾项下界](gamma_hp_tail_linear_zh.md)和末端的[不等次数估计](gamma_hp_unequal_zh.md)，
\[
 2\lambda/3-o(1)\le w_N\le5/2+o(1).
\]
可取子列使 \(w_N\to w\)。在起点 \(d_N\le3/2+o(1)\)，末端 \(d_l\le w+\lambda/2+o(1)\)，后者用
\[
 D_n'X_c-E_n'=e(-z+(x-y)T_n(1)-y\theta T_n(1)).
\]

取 \(n=\lfloor wN\rfloor\)，则 \(1<w<\lambda\)。由 \(D_n'U_n+yJ_n=-q_n z\)、
\(|U_n|,q_n=F_n^{1+o(1)}\)（分别取对数量级）以及尾项式，可得
\[
 |y|\le e^{o(T)}(|D_n'|+|z|)/F_n,\quad
 |x|\le e^{o(T)}(|y|+|z|/F_n),\quad
 |z|\le e^{o(T)}(|D_n'|e^{-wT}+|x|+|y|).
\]
代入并吸收右边含 \(1/F_n\) 的项，三坐标至多为 \(\exp((d_n-w+o(1))T)\)。由[五维关系下界](gamma_ein_hp_uniform_zh.md)，至少一个坐标达到 \(F_n^{1/4-o(1)}\)，故 \(d_n\ge5w/4-o(1)\)。

把两端上界代入凸性估计得
\[
 (5w/4)(\lambda-1)\le(3/2)(\lambda-w)+(w-1)(w+\lambda/2),
 \qquad 0\le 4w^2-5w+(4-3w)\lambda.
\]
只需考虑 \(25/7<\lambda\le15/4\)。右端在 \(2\lambda/3\le w\le5/2\) 上递增，因为 \(8w-5-3\lambda\ge7\lambda/3-5>0\)。最大值为 \((25-7\lambda)/2<0\)，矛盾。
[精确整数核验](verify_gamma_hp_convex.py)检查 180 个嵌套格及 2160 组有理方向，比较同余式和直接解线性方程得到的最小倍数。此结论仍适用于所有固定有理数 \(c\)，没有单独排除 \(c=\gamma\)。
