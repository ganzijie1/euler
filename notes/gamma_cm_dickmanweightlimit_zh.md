# 具有相同费马权重和不同极限的正实周期

设 \(U_n=\Gamma(1+1/n)^n\)，则 \(U_n\to e^{-\gamma}\)。按[费马权重计算](gamma_cm_dickmanweighttower_zh.md)，在每个单位 h 对应的余特征下，\(U_n\) 乘上 \(t^{n-h}\)。

固定有理数 r，取整数 \(m=m(n)\to\infty\)。考虑
\[
 V_n=\frac1m\left(1+\frac rn\right)^n
 \left(\frac{\Gamma(m+1+1/n)}{\Gamma(m+1)}\right)^n
 =U_n\frac1m\left(1+\frac rn\right)^n
 \prod_{k=1}^m(1+1/(kn))^n.
\]
这只是乘以正有理数（n 充分大），因此保留每个权重及一切相对于周期分式域的开根次数。另一方面，
\[
 1\le\frac1m
 \left(\frac{\Gamma(m+1+1/n)}{\Gamma(m+1)}\right)^n
 \le1+1/m .
\]
事实上 \(\log\Gamma\) 凸，区间 \([m+1,m+1+1/n]\) 上割线斜率介于前后两个整区间 \([m,m+1]\)、\([m+1,m+2]\) 的割线斜率之间。因此 \(V_n\to e^r\)。

还可取 \(m=n\)，将 \((1+r/n)^n\) 换成有理数 \(\sum_{j=0}^n r^j/j!\)，并将上述 Gamma 商的 n 次幂再除以其 Stirling 展开的有理截断来加速。仅上一条不等式已足以说明，收敛到有理数的指数与全套有限层权重完全相容。

## 缩放轨道也不能区分

令 \(t=e^{s/n}\)，h 可随 n 变化。对每个紧集上的复 s，若 \(h/n\to\alpha\)，变换后的两列分别一致趋于
\[
 e^{-\gamma+(1-\alpha)s},\qquad e^{r+(1-\alpha)s}.
\]
所以即使保留这些极限函数的全部对数导数，也无法区分两种极限的算术类型。固定表达式的权重有界性只适用于[上一节](gamma_cm_dickmanallroots_zh.md)中的精确相等式，不能经实极限直接推广。
