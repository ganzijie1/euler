# 用费马商缩短临界伸缩

沿用[临界局部首项](gamma_cm_harmonicfirst_zh.md)的条件，假设 \(p\ge5,\ p\nmid B\)。若正整数 b 与 p 互素，记 \(q_p(b)=(b^{p-1}-1)/p\)。考虑
\[
 Y_b=T((1-F_b)^2(pF_p-1)P).
\]
则
\[
 \frac{Y_b}{p^{p+1}}\equiv -B q_p(b)^2\bmod p,\qquad
 |Y_b|\le 4(p+1)\|P\|.
\]

## 再保留两位

令 \(h(j)=H_{pj}-H_j/p\)。在[差分公式](gamma_cm_harmonicfirst_zh.md)中，\(k\ge p+1\) 的差分都被 \(p^{p+1}\) 整除。对 \(k=p\)，注意
\[
 \sum_{r=1}^{p-1}\prod_{i=0}^{p-1}(pi+r)^{-1}
 \equiv \sum_{r=1}^{p-1}r^{-p}\equiv0\pmod{p^2}.
\]
第一步用 \(\sum i\equiv0\bmod p\)，第二步将 r 与 \(p-r\) 配对。故第 p 阶差分也被 \(p^{p+1}\) 整除。对 \(F_c P\) 应用 Newton 展开，只有第 \(p-1\) 项可能保留，且其二项式矩恰为原值乘 \(c^{p-1}\)。所以
\[
 L_p(F_cP)\equiv c^{p-1}L_p(P)\pmod{p^{p+1}} .
\]
代入 \(c=1,b,b^2\) 即得首式。实数估计沿用[分母下界](gamma_cm_harmonicden_zh.md)的核估计，两次差分消去了常值与对数项。

## 底数的大小

对任意固定 \(\epsilon>0\)，充分大的 p 总有素数 \(b\le(\log p)^{2+\epsilon}\) 满足 \(p\nmid q_p(b)\)。否则所有不超过该界的素数都满足 \(b^{p-1}\equiv1\bmod p^2\)。记 \(y=(\log p)^{2+\epsilon},\ h=\lfloor 2\log p/\log y\rfloor\)。取 h 个互异的小素数相乘，得小于 \(p^2\) 的不同正整数，个数至少
\[
 \binom{\pi(y)}{h}\ge(\pi(y)/h)^h
 =p^{2(1+\epsilon)/(2+\epsilon)+o(1)}>p .
\]
每个都满足同一同余式，但模 p 每个非零剩余类在模 \(p^2\) 时只有一个满足条件的提升，由二项式展开即得矛盾。

于是对固定非零 B、达到[全阶范数上界](gamma_cm_harmonicfull_zh.md)且假设 \(T=B\gamma\) 的代表，取上述 b 后，
\[
 0<|Y_b|\ll_B (\log p)/p,\qquad
 p^{p+1}\le |\operatorname{num}(Y_b)|,\qquad
 \log\operatorname{den}(Y_b)\ll_\epsilon p^3(\log p)^{4+\epsilon}.
\]
最后一步把选取底数时的 \(\epsilon\) 减半，并用下标至多 \(Npb^2\)。这降低了[三次 p 伸缩](gamma_cm_harmonicdensity_zh.md)的分母成本，但清分母后的分子仍然很大。
