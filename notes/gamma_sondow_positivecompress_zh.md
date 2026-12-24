# 正整系数积分的次数压缩

对所有充分大的 \(N\)，可取两变量次数各至多 \(N\) 的整数多项式，在开单位正方形上严格正，消去全部素数对数，质量非零，且
\[
 0<I(F)\le\exp\left(-c N^{2/3}/(\log N)^{1/3}\right).
\]
这里正性指多项式值，系数允许负数。尚未控制有理项分母。

## 保留低阶项的整数逼近

设 \(h=\lfloor\epsilon (N^2/\log N)^{1/3}\rfloor,\ K=\lfloor N/8\rfloor\)。取 \(m=2^b\) 在 \([C h^2,2C h^2]\) 中，先固定足够大的 \(C\)，再取足够小的固定 \(\epsilon\)。对每个 \(0\le d\le m\) 有次数至多 \(K+h\) 的整数多项式 \(Q_d\) 满足
\[
 |Q_d(t)-t^d|\le (K+2)(1-t)^h,\qquad 0\le t\le1.
\]
当 \(d<h\) 直接取原式。其余情形用恒等式
\[
 t^d=\sum_{i<h}\binom di(t-1)^i+(t-1)^h\sum_{j=0}^{d-h}\binom{d-1-j}{h-1}t^j .
\]
最后一和的系数和为 \(\binom dh\)。用 \(t=(1+\cos\theta)/2\) 展开每个 \(t^j\)，保留频率至多 \(K\)。截断误差等于或小于二项分布 \(\operatorname{Bin}(2j,1/2)\) 距中心超过 \(K\) 的概率，至多 \(2e^{-K^2/j}\)，常数项无误差。故总误差至多 \(2\binom mh e^{-K^2/m}\le1\)，末步由 \(K^2/m\gg N^2/(Ch^2)\) 和 \(\log\binom mh=O(h\log N)\) 得到。按单项式舍入这一个低次多项式，额外误差至多 \((K+1)/2\)。乘回 \((t-1)^h\) 即得所需结论。

## 精确保留对数条件

以正指数幂 \(t^j\) 记录 \(\log j\)。取 \(A=2^a\) 在 \([N/16,N/8]\)。将理想多项式写成
\[
 U=(b+1)t^m-bt^{2m}=t^A+V(t)-V(t^2),\quad
 V=bt^m-\sum_{i=a}^{b-1}t^{2^i}.
\]
在 \(V\) 中逐项以 \(t^A Q_{j-A}(t)\) 替换 \(t^j\)，得 \(\widetilde V\)，相应得 \(\widetilde U\)。因 \(\widetilde V(1)=a\)，\(\widetilde U\) 的对数和仍为 \(\log A-a\log2=0\)，且 \(\widetilde U(1)=1\)。记 \(v=1-t\)，则
\[
 |\widetilde U-U|\le E\,t^A v^h,\qquad
 E=2b(K+2)(1+2^h).
\]

## 用纯对角项保证正性

取[正端点分子](gamma_sondow_positivecorner_zh.md)的 \(F_h,B_h\)。置
\[
 F=B_h\big(F_h\widetilde U(t)/t+2E\,t^{A-1}v^{2h}\big),\qquad t=xy .
\]
这是整数多项式，次数至多 \(2(A+K+h)+2h\le N\)。它逐点夹在 \(B_h F_h U/t\) 与该式加 \(4B_h E\,t^{A-1}v^{2h}\) 之间。后加项不改变质量和对数，故质量为 \(B_h\)。因此
\[
 I(F)\le 2B_h(b+1)(h-1)!/m^h
 +4 B_h E(2h-1)!/A^{2h}.
\]
由 \(\log B_h\le h\log h+O(h)\)，首项对数至多 \(-h\log C+O(h)\)，次项对数至多 \(h\log(h^3/N^2)+O(h)=-h\log\log N+O_\epsilon(h)\)。取上述常数即得结论。
