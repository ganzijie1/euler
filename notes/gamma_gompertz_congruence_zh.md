# Gompertz 常数在实数和素数处的共同逼近

设 \(G=\int_0^\infty e^{-t}/(1+t)\,dt\)，\(S_n=\sum_{j=0}^n(-1)^j j!\)。对整数 \(A,B\)，\(B>0\)，考虑
\[
 A\equiv B S_{2m}\pmod{(m!)^2}.
\]
当分数另满足 \(|A/B-G|\le\exp(-4\sqrt m+o(\sqrt m))\)，就有
\[
 B\ge m!\exp(2\sqrt m-o(\sqrt m)).
\]
存在达到这一级别的整数对。这里的 \(B\) 是参与同余的分母，未经约分。

## 证明

用[阶乘 Padé 恒等式](euler-mascheroni-exponential-period.md:31434)，取
\[
 Q_j=j!\sum_{l=0}^j\binom jl/l!,\qquad
 Q_jG-P_j=j!\int_0^\infty e^{-t}t^j/(1+t)^{j+1}\,dt .
\]
对 \(j=m,m+1\)，\(P_j\equiv Q_jS_{2m}\bmod(m!)^2\)，且两对整数行列式绝对值为 \((m!)^2\)。故其中至少一项有
\[
 (m!)^2\le |A Q_j-BP_j|
 \le B(Q_j|A/B-G|+|Q_jG-P_j|).
\]
此时 \(Q_j=m!\exp(2\sqrt m+O(\log m))\)，上界由贝塞尔级数，下界由 \(l=\lfloor\sqrt j\rfloor\) 的单项和 Stirling 公式得到。积分上界用 \(t+j/(1+t)\ge2\sqrt j-1\)，截到 \(t=j\) 后尾部另用 \(e^{-j}\)。下界在 \([\sqrt j,\sqrt j+1]\) 用 \(\log(1+1/t)\le1/t\)。故 \(|Q_jG-P_j|=m!\exp(-2\sqrt m+O(\log m))\)。代入即得下界，且 \((A,B)=(P_m,Q_m)\) 达到所列两种渐近。

对有理 \(q\) 令 \(F_q=e(\operatorname{Ein}(1)-q)\)。若 \(\gamma=q\)，则 \(F_q=G\)，因此一组严格突破该分母界且满足同余的 \(F_q\) 逼近就能排除这个 \(q\)。
## 两个临界长度的精确公式

写 \(R_j=Q_jG-P_j>0,\ T_j=R_j/Q_j\)，赋予上述同余格范数
\[
 \|(B,A)\|_*=\max(|B|/Q_m,|BG-A|/R_m).
\]
记 \(u=Q_{m+1}/Q_m,\ v=R_{m+1}/R_m,\ D=u-v\)。充分大时第一极小值为 1，本原最短向量只有 \(\pm(Q_m,P_m)\)。第二极小值为
\[
 D/2+\|(u+v)/2\|_{\mathbb R/\mathbb Z}\sim\sqrt m .
\]
事实上格指数为 \((m!)^2\)，两相邻行恰为一组基。任一格向量以其为基的系数为 \(a,b\) 时，范数恰为
\[
 \max(|a+bu|,|a+bv|)=|b|D/2+|a+b(u+v)/2|.
\]
所以若 \(D>2\)，即得极小值公式。

为证明 \(D\sim2\sqrt m\)，可直接使用积分与有限和。令 \(w_j(t)=e^{-t}t^j/(1+t)^{j+1}\)，则
\[
 v=(m+1)\left(1-\frac{\int w_m(t)/(1+t)\,dt}{\int w_m(t)\,dt}\right).
\]
在 \(|t/\sqrt m-1|>\epsilon\) 的部分，\(t+m/(1+t)\ge(2+c_\epsilon)\sqrt m\) 对充分大 \(m\) 成立。按前节截到 \(m\) 并估计尾项，得积分比为 \((1+o(1))/\sqrt m\)。所以 \(v=m+1-\sqrt m+o(\sqrt m)\)。

另一方面置 \(p_l=\binom ml/l!\)，由二项式公式
\(u=(m+1)(1+\sum_l p_l/(l+1)/\sum_l p_l)\)。
相邻权重比为 \((m-l)/(l+1)^2\)，在 \(\sqrt m\) 两侧距离至少 \(\epsilon\sqrt m/2\) 时分别大于 \(1+c_\epsilon\) 或小于 \(1-c_\epsilon\)。故距 \(\sqrt m\) 至少 \(\epsilon\sqrt m\) 的权重比例指数小，得 \(u=m+1+\sqrt m+o(\sqrt m)\)。

特别地，任一不同于 \(P_m/Q_m\) 且满足同余的分数，若 \(|B|\le Q_m\)，则
\[
 |BG-A|\ge (D-1)R_m.
\]
这由两个绝对值相差的向量分量至少为 \(D\) 得出。
