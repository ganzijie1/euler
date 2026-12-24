# 同时逼近 \(\log2\) 和 \(\gamma\) 的相邻斜率

记 \(R_n\) 为[连续节点的插值式](gamma_bt_residue_zh.md)，\(B_n=R_n(0)\)，\(S_n=S(n)\)，\(P_n(z)=\prod_{i=1}^n(1-i^2z)\)。则
\[
 B_n\downarrow\log2,\qquad
 S_{n+1}-S_n=A_n(B_n-B_{n+1}),\qquad
 A_n=\sum_{l\ge0}(1-P_n(4^{-l})).
\]
事实上 \(B_n-\log2\) 等于[正余项](gamma_cm_dickmanrecipbinet_zh.md)中 \(L\) 的系数，即正积分
\[
 \int_0^\infty\frac{t^{n-1}\rho(t)}{\prod_{i=1}^n(t+i^2)}dt.
\]
下一层被积函数乘以 \(t/(t+(n+1)^2)\)，故由支配收敛结论成立。插值之差必为 \((B_{n+1}-B_n)P_n\)，而 \(S_n=1/2+\sum_{k\ge1}[z^k]R_n/(1-4^{-k})\)。代回得到等式。各项非负，且
\[
 A_{n+1}-A_n=(n+1)^2\sum_{l\ge0}4^{-l}P_n(4^{-l})>0 .
\]
以 \(X=\sum_{i=1}^n i^2\) 表示平方和。对 \(2^l>n\) 有 \(1-e^{-X4^{-l}}\le1-P_n(4^{-l})\le\min(1,X4^{-l})\)，其余项等于 1。故 \(A_n=3\log_4 n+O(1)\)。

## 全部斜率的最小公分母

记 \(D_N=\operatorname{lcm}_{1\le n\le N}\operatorname{den}A_n\)。对任意奇素数 \(p\)，置 \(d=\operatorname{ord}_p4,\ a=v_p(4^d-1)\)。则
\[
 v_p(D_N)=\max\big(\{0\}\cup
 \{a+j:j\ge0,\ d p^j\le N-\lfloor N/p\rfloor\}\big).
\]
而 \(D_N\) 为奇数。由此可直接读出每层素数幂首次出现的下标。

证明用 \(A_n=-\sum_{k=1}^n[z^k]P_n\,4^k/(4^k-1)\)。若 \(d>N\)，无贡献。否则 \(d\le N-\lfloor N/p\rfloor\)，因为 \(d\le(p-1)/2\)。设 \(j\) 为满足右边条件的最大值。对 \(1\le k\le N\)，提升指数公式给出的分母指数至多 \(a+j+1\)，因为 \(p(N-\lfloor N/p\rfloor)\ge2N\)。若达到 \(a+j+1\)，则 \(k>N-\lfloor N/p\rfloor\)，故对所有 \(n\le N\) 其对应系数都是 \(p\) 的倍数，因 \(P_n\bmod p\) 次数恰为 \(n-\lfloor n/p\rfloor\)。

反过来取最小的 \(n\) 使 \(n-\lfloor n/p\rfloor=d p^j\)。则 \(n<2d p^j\)，只有 \(k=d p^j\) 可以贡献这一层，且系数为模 \(p\) 最高次项，非零。得到所述精确公式。

[有理检验](verify_gamma_bt_slopes.py)比较了前 32 个相邻等式和前 128 个公分母。这里 \(\log2\) 的无理性本身还不能判断加权增量的总和是否有理。
