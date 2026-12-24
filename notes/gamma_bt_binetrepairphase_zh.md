# 小绝对积分的有理修正接近理论下界

沿用[粗调](gamma_bt_binetrepairsharp_zh.md)的 \(N,m,J\)。固定 \(0\le\delta<1/2\)。存在常数 \(c>0\)，使任意 \(y\in J^{-1}\mathbb Z\) 均可在相同的支撑、消矩和高度限制下实现
\[
 A(w)=y,\qquad
 |y|\le\|K_w\|_*
 \le(1+e^{-c m^{1-2\delta}})|y|
 +e^{-c m^{1+\delta}\log m}.
\]
当 \(\delta=0\) 时最后一项还可换成 \(e^{-C m\log m}\)，其中 \(C\) 是任意固定常数，允许 \(c\) 依赖 \(C\)。

## 相位

取正整数 \(k=\lceil m^\delta\rceil\)，在 \(\delta=0\) 时也可改取任意固定正整数。令
\[
 l=\left\lfloor(\pi^2/2)(4k+1)m\right\rfloor,\quad
 a=N/2-l,\quad V=\Delta^l(i^m U_i)_{i=a}.
\]
记 \(t_0=m/(2\pi),\ S=\sum_{i=a}^{a+l}1/i\)。由 \(N=m^2+O(m)\)，
\[
 t_0S=(4k+1)\pi/2+O(k^2/m)=2k\pi+\pi/2+o(1).
\]
对足够小的绝对常数 \(\eta>0\)，若 \(|t/t_0-1|\le\eta/k\)，则
\[
 \Im\prod_{j=a}^{a+l}(1-\mathrm i t/j)^{-1}\ge1/2 .
\]
事实上相位与 \(tS\) 之差至多 \(\sum_j(t/j)^3/3=O(k/m^2)\)，模的对数绝对值至多 \(\sum_j(t/j)^2/2=O(k/m)\)。

## 核的符号

除去统一的符号及常数 \(l!\prod j^{-1}\)，核为
\[
 t^{m+1}\big(F(t)-2^{-m-1}F(t/2)\big),\quad
 F(t)=\Im\prod_{j=a}^{a+l}(1-\mathrm i t/j)^{-1}.
\]
括号在上述区间为正且至少 \(1/3\)，处处绝对值至多 2。归一化密度 \(t^m/(e^{2\pi t}-1)\) 后，区间外概率至多 \(e^{-c m/k^2}\)。具体地，展开几何级数，首项是速率 \(2\pi\)、形状 \(m+1\) 的 Gamma 分布，其余总质量占比为 \(O(2^{-m})\)。首项用矩母函数 \((1-u/(2\pi))^{-m-1}\) 作上下尾估计即可。

于是 \(z=A(V)\ne0\)，且
\[
 \|K_V\|_*\le(1+e^{-c m/k^2})|z|,
 \quad \log|z|=-l\log(N/l)+m\log m+O(l).
\]
最后一式来自 \(l! \prod j^{-1}\) 乘以 \(2m!\zeta(m+1)/(2\pi)^{m+1}\) 的双向常数界。

取 \(t\) 为 \(y/z\) 的最近整数，用[固定长差分](gamma_bt_binetrepairnorm_zh.md)处理尾数。因为 \(|tz|\le|y|+|z|/2\)，总额外代价至多 \(e^{O(m)}(2m)!\,|z|+e^{-c_0N}\)，得到结论。此估计针对质量为零的修正；它不能说明逼近 \(\gamma\) 时最近格点与 \(\gamma\) 是否重合。
