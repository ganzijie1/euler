# 指数化后系数的共同分母

令 \(F_c(z)=\exp(\operatorname{Li}_2(z))(1-z)^{-c}=\sum A_n(c)z^n\)，见[单值作用](gamma_cm_factloop_zh.md)。对 \(p\ge3,\ c\in\mathbb Z_p\)，精确有
\[
 v_p(A_{mp}(c))=-2m-v_p(m!),\qquad
 \min_{0\le n\le N}v_p(A_n(c))=-2\lfloor N/p\rfloor-v_p(\lfloor N/p\rfloor!).
\]

分离 \(\exp(z^p/p^2)\)。剩余部分中 \((1-z)^{-c}\) 的系数均整，由非负整数逼近 \(c\) 得到。每个其余指数因子 \(\exp(z^k/k^2)\) 在次数 \(jk\) 处的系数损失为 \(2jv_p(k)+v_p(j!)\)。若 \(p\mid k,\ k\ne p,\ j>0\)，此值严格小于 \(2jk/p\)，因为
\[
 2v_p(k)+1/(p-1)<2k/p.
\]
对 \(p\nmid k\) 的项，总损失至多为 \(v_p(J!)\)，其中 \(J\) 是这些项次数之和。由 \(v_p(J!)\le\lfloor J/p\rfloor p/(p-1)\)，当 \(J\ge p\) 时严格小于 \(2\lfloor J/p\rfloor\)。故剩余部分在次数 \(n\ge p\) 的损失严格小于 \(2\lfloor n/p\rfloor\)，小于 \(p\) 的次数上整。这证明了上界，且对 \(mp\) 唯有全部取自分离因子的项达到上界。

若 \(c\in\mathbb Q\) 固定，则前 \(N\) 项的最小公分母 \(D_N(c)\) 满足
\[
 \log D_N(c)=2N\log N+O_c(N).
\]
事实上 \(2\) 及分母素数只贡献 \(O_c(N)\)，直接用指数展开和二项式系数估值即可。其余素数的主和为 \(2\sum_{p\le N}\lfloor N/p\rfloor\log p=2\log(N!)+O(N)\)，高阶素数幂合计 \(O(N)\)。因而任一有理端点参数都给出同样的主项。

## 二进情形

当 \(c\in\mathbb Z_2\) 时同样成立。分离 \(\exp(z^2/4)\)。对其余因子，考察总次数 \(n=2s+\delta,\ \delta=0,1\) 的任意一项。来自 \(4\mid k\) 的因子占总次数 \(B\)，因 \(2v_2(k)\le k\)，损失至多 \(B+v_2((B/4)!)\)。其余因子（含二项式部分）占 \(A=n-B\)，当 \(A>0\) 时损失至多 \(A-1\)，因为 \(v_2(j!)\le j-1\)，而 \(k\equiv2\bmod4,\ k\ne2\) 时 \(k\ge6\)。故总损失至多 \(2s+v_2(\lfloor s/2\rfloor!)\)。对 \(s\ge2\) 严格小于 \(2s+v_2(s!)\)。在 \(s=1,\delta=0\) 时损失至多 1。于是偶数次数的最低项依然唯一，奇数次数仍有相同前缀界。

[整数计算](verify_gamma_cm_factloop.py)对 \(c=0,1/3,-13/7,2/5\) 检验至 \(N=320\)，覆盖每个不超过 320 且不整除参数分母的素数。
