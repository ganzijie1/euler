# 随区间变化的有理候选与最短关系

令 \(c=a/b\in[0,1]\) 已约分，\(b>0\)，记 \(\delta=|c-\gamma|\)。使用[整数传送公式](gamma_ein_hp_transition_zh.md)的 \(K_n(c)=\rho_n(c)^2/(D_n n q_n)\)。以下证明给出随下标变化的一致估计。

对固定 \(0<\eta<4\)，若 \(\log b=o(N\log N)\) 且
\[
 \delta\ge e^{-(4-\eta)\sqrt N},
\]
则对充分大的 \(N\) 和固定 \(\lambda>9\) 有
\[
 \frac{\delta}{2(\lambda N)^2}
 \le\max_{N\le n\le\lambda N} K_n(c)
 \le 2\delta .
\]
这里 \(c\) 可随 \(N\) 变动。小量条件可用任意预先给定的 \(o(N\log N)\) 上界统一解释。

## 三个固定数值的线性形式下界

写 \(X=e,\ Y=e\operatorname{Ein}(1)\)。对任意 \(\varepsilon>0\) 和非零整数三元组 \((A,B,C)\)，高度 \(H=\max(|A|,|B|,|C|)\)，有
\[
 |A+B X+C Y|\gg_\varepsilon H^{-2-\varepsilon}.
\]
可以直接在[阶乘尾项证明](gamma_ein_factorial_tail_zh.md)中取尾项参数为 0，辅助次数为 \(m\)，目标消失阶改成 \(\lfloor(3-\alpha)m\rfloor\)，其中 \(\alpha\in(0,1/4)\) 固定。下面列出参数以说明指数。尾项列为 \((1,e^x-1,e^x\operatorname{Ein}(x))\)，故整数行改成 \((A+B,B,C)\) 即可。秩证明不变，辅助整数行的大小至多
\(\exp((1+\alpha)m\log m+O_\alpha(m))\)，代入数值后的绝对值至多
\(\exp((-2+2\alpha)m\log m+O_\alpha(m))\)。用两个辅助行和目标行组成非零行列式。取 \(m\) 为满足 \((1-4\alpha)m\log m\ge\log(2H)\) 的最小正整数，包含辅助余项的两项合计为 \(o(1)\)。目标值至少为
\(H^{-(2+2\alpha)/(1-4\alpha)-o(1)}\)。选小 \(\alpha\) 即得结论，有限小高度由同一行列式方法取 \(m\) 充分大处理。

## 一致传送

在给定范围内，论文的误差渐近式给出
\[
 U_n=(\gamma-c+o(\delta))q_n,\qquad
 V_n=(\gamma-c+o(\delta))nq_n .
\]
这里误差在整个区间一致，因为 \(p_{n-1}/q_{n-1}-\gamma=O(e^{-4\sqrt N})\)。于是 \(M_n\sim D_n n q_n\delta\)。由[二维格的正方形估计](gamma_ein_hp_transition_zh.md)得上界。如果存在相邻两项的最短关系经传送后不成比例，直接由相邻乘积下界得到所求下界。

否则令 \((x_n,y_n,z_n)\) 为最短关系，记
\[
 d_n=x_nq_n+y_n n^2 q_{n-1},\quad
 f_n=x_n s_n+y_n n^2 s_{n-1}.
\]
整段上 \(r=f_n/d_n\) 不变。由 \(\log D_n\le\log b+O(n)\) 得 \(\rho_n\le(n!)^{1/2+o(1)}\)，故 \(y_n\ne0\)。由 \(d_n U_n+y_n J_n=-q_n z_n\) 得 \(|d_n|\ge(n!)^{1-o(1)}\)。在末端 \(l=\lfloor\lambda N\rfloor\)，由[留数修正项](gamma_ein_hp_gap_zh.md)
\[
 |(Y-cX)-r|\le(l!)^{-1/2+o(1)}.
\]
而在起点 \(|d_N|,|f_N|\le(N!)^{3/2+o(1)}\)。对
\(b d_N Y-a d_N X-b f_N\)
应用三数值估计后再除以 \(b|d_N|\)，得
\[
 |(Y-cX)-r|\ge (N!)^{-9/2-o(1)} .
\]
此处 \(o(1)\) 表示下界指数允许任意固定正损失。由于 \(\lambda>9\)，矛盾。

## 所剩的算术问题

令 \(B_N\to\infty,\ \log B_N=o(N\log N)\)，并在分母至多 \(B_N\) 的 \([0,1]\) 有理数上取最小值。若有统一的初等下界使
\[
 \min_{b\le B_N,\ 0\le a\le b}\ 
 \max_{N\le n\le 10N} K_n(a/b)
 \ \ge\ e^{-(4-\eta)\sqrt N}
\]
对某个 \(\eta>0\) 及无穷多 \(N\) 成立，则排除 \(\gamma\) 有理。理由是若 \(\gamma\) 有理，取 \(c=\gamma\)，正方形估计使右侧尺度的下界无法成立。上面的传送论证只保证与真实常数已有一定距离的候选，不能将这段距离假设删去。

## 取消距离条件后的下界

不需要 \(\delta\) 下界时，仍有对任意固定 \(\lambda>9\) 的一致下界
\[
 \max_{N\le n\le\lambda N} K_n(c)\ge
 \exp\big(-(4\sqrt\lambda+o(1))\sqrt N\big).
\]
这里 \(\log b=o(N\log N)\) 与上文相同。关键是即使 \(U_n\) 或 \(V_n\) 极接近零，二者也不会同时过小。事实上
\[
 q_n V_n-n^2 q_{n-1}U_n=J_n,\quad
 M_n\ge D_n\,\frac{J_n}{q_n+n^2q_{n-1}}
       \ge D_n n q_n\exp(-4\sqrt n-O(\log n)).
\]

上一节的整段平行排除仍成立。为处理 \(y_n=0\) 的可能，同时使用
\[
 d_n U_n=-q_n z_n-y_n J_n,\qquad
 d_n V_n=-n^2q_{n-1}z_n+x_n J_n.
\]
由于 \((x_n,y_n)\ne(0,0)\)，总有一个等式的右侧绝对值至少为 \(J_n/2\)。又 \(|U_n|,|V_n|\le(n!)^{1+o(1)}\)，所以 \(|d_n|\ge(n!)^{1-o(1)}\)。末端的留数公式和起点的线性形式下界均完全保留。

故找得到不平行的相邻关系。向前传送后，两行叉积的最大范数至少为 \(M_{n+1}\)，至多为 \(O(n^2\rho_n\rho_{n+1})\)。代入 \(K_j\) 定义，并用 \(D_n\mid(n+1)D_{n+1}\) 和 \(q_{n+1}/q_n\sim n\)，即得上述一致下界。由于 \(4\sqrt\lambda>12\)，它仍低于排除有理性所需的尺度。
