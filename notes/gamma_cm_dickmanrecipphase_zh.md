# 不含欧拉常数的差分问题的两种渐近值

令 \(b_n=\operatorname{lcm}(1,\ldots,n)^2,\ d_n=\lfloor Cn\log n\rfloor\)，固定 \(C>1/\log3\)。取[相邻差分最小误差](gamma_cm_dickmanrecipdiff_zh.md) \(D_n^*=D_{d_n}(b_n)\)。则
\[
 \limsup_{n\to\infty}\frac{\log D_n^*}{n\log n}=
 \begin{cases}
 0,&\gamma\notin\mathbb Q,\\
 -\min(1,C\log2),&\gamma\in\mathbb Q .
 \end{cases}
\]
每个有限问题只涉及 \(\log(1+1/j)-1/(j+1)\) 及整系数多项式。下述论证尚未判定最终属于哪种情形。

## 分母选择

写 p 为大于 n 的第一个素数。由素数定理 \(p/n\to1\)。对偶数 \(k<p-1\)，Bernoulli 分母中的素数不超过 n，且只出现一次，见[整性计算](gamma_cm_dickmanrecipgrowing_zh.md)。即使 \(k>n\)，每个奇素数幂整除 k 时都至多 \(k/2\le n\)。对 2 的指数，\(\lfloor\log_2 k\rfloor\le\lfloor\log_2 n\rfloor+1\)，再加一次仍不超过 \(2\lfloor\log_2 n\rfloor\)。对 \(k=p-1\) 除多出的 p 外也成立。故第一个非整系数仍是 \(j=p-1\)，且距离至少 \(1/p\)。

因 \(\log b_n=O(n)\)，[半点计算](gamma_cm_dickmanrecipbinary_zh.md)的实插值误差上界变为
\(\exp((-C\log6+o(1))n\log n)\)，可忽略。其余舍入与导数界给出
\[
 e_{d_n}(b_n)=\max\big(\|b_n\gamma\|,
 2^{-d_n}\|2^{d_n}b_n(3/2-\log2-\gamma)\|,
 \exp((-1+o(1))n\log n)\big).
\]
由反向求和，\(D_n^*\) 与此距离的对数相差 \(O(\log n)\)。

## 连续异常小值的限制

若 \(B_n\) 为正整数且 \(r_n=B_{n+1}/B_n\) 为整数，对任意无理实数 y 都有无穷多个 n 满足
\(\|B_n y\|\ge 1/(2r_n)\)。否则最近整数最终逐次乘以 \(r_n\)，故对应的有理数最终固定。这里要求 \(B_n\to\infty\)。

当 \(\gamma\) 无理时对 \(B_n=b_n\) 使用此结论，因 \(r_n\le(n+1)^2\)，得到第一种渐近值。当 \(\gamma\) 有理时第一项最终为零，第二项变为
\(2^{-d_n}\|2^{d_n}b_n\log2\|\)。对无理数 \(\log2\) 和 \(B_n=2^{d_n}b_n\) 使用同一结论，因 \(d_{n+1}-d_n=O_C(\log n)\)，倍率仍是多项式量级。于是第二项在无穷多个下标上达到 \(2^{-d_n}n^{-O_C(1)}\) 以上。与第三项合并得结论。
