# 双向插值的相邻振荡下界

沿用[双向插值](gamma_ein_shift_twosided_zh.md)。取 \(R=\sqrt{m/2},\ b=R+O(1)\) 为整数，\(c=b/R,\ u=\arccos(-c/2)\)。有
\[
 T_{m,b}+\gamma+\log2=
 \frac{(-1)^b(2R)^b}{\binom{m+b}b R\sqrt{\sin u}}
 \left[\Re\!\left(A e^{i(2R\sin u+bu-\pi/4)}\right)+o(1)\right],
\]
\[
 A=\exp(-iu/2-ce^{-iu}/2-e^{-2iu}/4).
\]
因此取相邻两个 b 的误差绝对值较大者，得到 \(\asymp e^{-R}/\sqrt R\)，由 Stirling 公式及主相位对 b 的导数为 \(u\to2\pi/3\) 得到。[对数修正](gamma_ein_dworktwolog_zh.md)不影响该结论。结合分母下界，清分母后两者不能同时趋零。

## 振荡积分

沿前文 Hankel 轮廓把上下两半分开。对 \(e^t t^{-1/2}\) 在各半平面取原函数
\[
 K_\pm(t)= e^t\int_0^\infty e^{-v}(t-v)^{-1/2}\,dv
\]
使用相应的单侧边界值。在半径 R 的圆上有 \(K_\pm(t)=e^t t^{-1/2}(1+O(1/R))\) 一致成立，因 \(v\le R/2\) 可展开，余段的平方根奇性在单位区间上一致可积。负射线上同样成立。正轴两支之差为常数，由负实轴绕至零点的积分可知其绝对值有界。

对 \(P(2t)-\log(2t)\) 分部积分，令 \(C=\binom{m+b}b\)。正轴连接点的边界贡献由前文估计为 \(O((2R)^b e^{-R}\log R/C)\)。负射线的贡献至多
\[
 O((2R)^b/C)\int_R^\infty s^{-3/2}
 e^{-s+b\log(s/R)+(m+b)/(2s)}ds
 =O((2R)^b/(C R^{3/2})).
\]
指数在 R 处为 \(O(1)\)，导数为 \(-1+b/s-(m+b)/(2s^2)\)，对充分大 m 一致小于 \(-1/2\)。

在圆弧上令 \(t=R e^{i\theta}\)。取出 \((-1)^b(2R)^b\sqrt{\pi}/(2\pi C\sqrt R)\) 后，积分为
\[
 \int_{-\pi}^{\pi} e^{iR(2\sin\theta+c\theta)}
 \big[\exp(-i\theta/2-ce^{-i\theta}/2-e^{-2i\theta}/4)+O(1/R)\big]d\theta .
\]
两个非退化驻点为 \(\pm u\)，二阶导数分别为 \(\mp2\sin u\)。用实驻相公式并合并共轭项，即得结论。

[数值检查](check_gamma_ein_shift_phase.py)取 \(100\le m\le3200\) 六组相邻对，方括号内余差乘 R 的绝对值都小于 0.52。
