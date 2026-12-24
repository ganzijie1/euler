# 整数代入后最短向量的指数

固定正整数 b，令 \(s=\#\{b^{m_i}\}\)，因此 \(b=1\) 时 \(s=1\)，其他情形 \(s=r\)。在[代入所得的有限群](gamma_cm_dickmanpairmixedeval_zh.md)中用各坐标到整数的距离的最大值作范数。其非零元素的最小范数 \(\rho_N\) 满足
\[
 \log\rho_N=-\frac{2C_r}{s+1}N\log N+o(N\log N).
\]
上界由抽屉原理直接得到，因为 \(D_N\) 个点在 \(s+1\) 维环面上，且 \(\log D_N\sim2C_rN\log N\)。

## 分母同阶乘的比较

令 \(L=\lfloor2C_r N\rfloor\)，则
\[
 \sum_p |v_p(D_N)-v_p(L!)|\log p=o(N\log N).
\]
事实上[矩行格指数](gamma_cm_dickmanpairmixedmultimoment_zh.md)证明逐素数给出
\[
 v_p(I_N)=C_r N^2/(p-1)+O(N(1+\log N/\log p)).
\]
取长度 \(h=\lfloor N/\sqrt{\log N}\rfloor\) 的左右差商夹住 \(v_p(D_N)\)，得误差
\(O(h/(p-1)+(N/h)(1+\log N/\log p))\)。
只需对 \(p\le 3N+3\) 求和，故误差加权总计 \(O(N\sqrt{\log N})\)。相同结论适用于将 \(L!\) 换为 \((sn)!n!\)，其中 \(n=\lfloor L/(s+1)\rfloor\)，两者相差一个二项式系数及有界个连续整数因子。

## 最短向量下界

把非零点的各坐标取在 \([-1/2,1/2)\)，删去重复坐标后乘 \(D_N\)，得整数行 \(Z=(u,v_i)\)。令 \(B=(sn)!n!\)。对于 \(p\nmid b\)，有
\[
 v_i-u\sum_{j\ge0}j!(-b^{-m_i})^j\in D_N\mathbb Z_p .
\]
用[同时逼近矩阵](gamma_cm_dickmanadelic_zh.md)，取 \(x_i=-b^{-m_i}\)，得 \(s+1\) 条独立整数行，高度至多 \((sn)!e^{O(N)}\)，满足将上式 \(D_N\) 换成 B 的条件。择其中 s 行与 Z 作非零行列式，逐素数减列后知其被 \(\gcd(B,D_N)^s\) 去掉 b 的素因子后整除。于是
\[
 \log\|Z\|_\infty\ge s\log D_N-s\log((sn)!)-o(N\log N).
\]
减去 \(\log D_N\) 即证。这里全部结论与 \(\gamma\) 的有理性无关。

## 对多项式系数的应用

取 \(b=2\) 可恢复[系数高度限制](gamma_cm_dickmanpairmixedshort_zh.md)的主项。若 \(R(q)(2)=0\)，将所有分量除以 \(x-2\)，仍对应整矩格中的一个多项式。按低次向高次求商，因除数常数项绝对值为 2，系数最大值不会增加。反复至非零代入即可，若代入点是非零整数向量则已有更强下界。
