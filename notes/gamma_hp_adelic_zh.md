# 有理分数在实数与各素数处的同时逼近

固定 \(c\in\mathbb Q\)，记 \(X_c=e(\operatorname{Ein}(1)-c)\)，
\(G_p=\sum_{j\ge0}(-1)^j j!\in\mathbb Z_p\)，\(F=n!\)。给定既约 \(a/b\)，\(b>0\)，令
\[
 C_n(a,b)=\prod_p p^{\min(2v_p(F),v_p(a-bG_p))}.
\]
由[局部 Laguerre 公式](euler-mascheroni-exponential-period.md)及[嵌套格](gamma_hp_convex_zh.md)，有
\(C_n(a,b)=\gcd(F^2,a-bu_n)\)。
事实上 \(q_nG_p-s_n\) 及 \(n^2(q_{n-1}G_p-s_{n-1})\) 都属于 \(F^2\mathbb Z_p\)，两个分母坐标互素。

设沿某子列 \(b=F^{\beta+o(1)}\)，\(0<|X_c-a/b|=F^{-w+o(1)}\)，\(w>0\) 固定。则
\[
 \frac{\log C_n(a,b)}{\log F}\le
 \min\left(2,\ \beta+1-\frac{\min(w,1)}4,\ 
 \beta+\frac{4-w}3\right)+o(1).
\]
例如 \(b=F^{1+o(1)}\) 且 \(|X_c-a/b|\le b^{-2}\) 时，至多为 \(5/3+o(1)\)。

## 推导

令 \(D=bF^2/C_n,\ E=aF^2/C_n\)，写
\[
 (D,E)=x(q_n,s_n)+yn^2(q_{n-1},s_{n-1}),\qquad
 z=-xU_n-yV_n .
\]
则 \(x,y\) 为互素整数，\(z\) 为分母至多 \(e^{O_c(n)}\) 的有理数。可取子列使 \(D=F^{d+o(1)}\)。由[两端比较](gamma_hp_convex_zh.md)中的三个坐标估计，
\[
 \max(|x|,|y|)\le F^{d-1+o(1)},\qquad
 |z|\le F^{d-\min(1,w)+o(1)} .
\]
这是因为 \(|x|+|y|\le F^{-1+o(1)}(D+|z|)\) 且 \(|z|\le F^{o(1)}(D F^{-w}+|x|+|y|)\)。特别 \(d\ge1\)。

置 \(r=\min(w,1)\)。若 \(d<1+r/4\)，则 \(d-r<1\)。若 \(d-r<1/4\)，这违反五维系统的最小关系下界。否则在[不等次数估计](gamma_hp_unequal_zh.md)中取 \(v=d-r\)，清分母对指数无影响，得 \(d-1\ge(1-d+r)/3\)，仍矛盾。

若 \(w>1\)，由[尾项下界](gamma_hp_tail_linear_zh.md)对任意 \(h>d-1\) 有
\[
 F^{d-w+o(1)}=|DX_c-E|\ge F^{-2h-o(1)} .
\]
故 \(3d\ge w+2\)，这在 \(w\le1\) 也由 \(d\ge1\) 自动成立。代入 \(\log_F C_n=\beta+2-d+o(1)\) 得证。若只有误差上界，证法直接用 \(D F^{-w+o(1)}\) 作上界即可，无需假定精确指数。
