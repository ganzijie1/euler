# 三尺度 V 输出的区间阈值

取 \(b_i=1,2,4\)，\(a\le d\le M\)，\(M=O(a)\)，整数权重高度至多 \(e^{O(a)}\)。对
\[
 S_i=\sum_d w_{id} V_d(b_i),\qquad \sum_i S_i=T,\quad S_2+2S_3=0
\]
研究 \(T=1\) 的解能否对每个充分大 a 存在。

* \(M\ge(3+\epsilon)a\) 时，每个充分大 a 都有高度 \(O(a)\) 的解。
* \(M\le(3-\epsilon)a\) 时，不能对每个充分大 a 都有解。更强地，当 T 为零时，充分大 a 的所有解在每组初值基下的两个坐标都为零。

边界 \(M/a\to3\) 的精细判定未作出。

## 齐次下界

使用[局部格](gamma_cm_dickmanpairmixedtriple_zh.md)中的记号，写 \(X_i=\sum w_{id}P_d(b_i),\ Y_i=\sum w_{id}Q_d(b_i)\)。当 \(T=0\) 时有 \(X_i=c_i z/b_i,\ c=(1,-2,1)\)。令
\[
 Z=(z,b_iY_i/c_i:1\le i\le3).
\]
对奇素数 p，首项在 \(((M-1)!)^{-1}\mathbb Z_p\)，后三项减首项乘对应的 \(\alpha_{b_i,p}\) 后均在 \(a!\mathbb Z_p\)。2 处分母至多 \(e^{O(a)}\)，实处各项至多 \(e^{O(a)}\)。

取 \(n=\lceil(M-1+a)/4\rceil\)，令 \(B=(3n)!n!\)。用[同时逼近](gamma_cm_dickmanadelic_zh.md)的四行
\(R_k=(q_k,p_{ki}-q_k:1\le i\le3)\)。
实处高度至多 \((3n)!e^{O(a)}\)，2 处分母至多 \(e^{O(a)}\)。奇素数处首项整，后三项减首项乘对应的 \(\alpha_{b_i,p}\) 后都属于 \(B\mathbb Z_p\)。

若 Z 非零，择三行与 Z 作非零行列式 J。逐素数按上述方式减列，沿第一列展开，可见
\[
 v_p(J)\ge 2v_p(B)+
 \min\{v_p(a!),v_p(B)-v_p((M-1)!)\}.
\]
因 \(4n\ge M-1+a\)，比值 \((M-1)!a!/B\) 的分母与分子均可约至 \(e^{O(a)}\) 以内，直接写成两个二项式系数之比再乘至多三个阶乘因子即可。因而
\[
 2\log B+\log(a!)-O(a)
 \le\log|J|\le3\log((3n)!)+O(a).
\]
右减左为 \((n-a)\log a+O(a)\)，在 \(M\le(3-\epsilon)a\) 时为负，矛盾。实际上只需 \(M\le3a-Ca/\log a\)，C 足够大。

## 单位输出的连续性限制

若每个充分大 a 均有单位解，则将相邻两组解相减，合并区间的上端不超过 \((3-\epsilon/2)a\)。齐次下界使投影全部相同，故所有 \(S_i\) 最终固定，其中至少一个是固定的非零有理数。这与[长区间分母引理](gamma_cm_dickmanpairmixedlong_zh.md)矛盾。这里只排除了连续存在，未排除稀疏的例外下标。

## 缩短构造

令 \(n=\lfloor(M-1+a)/4\rfloor\)，有 \(n\ge a\) 且 \(4n\le M-1+a\)。在[单位输出构造](gamma_cm_dickmanpairmixedgrid_zh.md)中取实际起点 a，令 D 为
\[
 \gcd\big((M-1)!,B/a!\big)
\]
的奇数部分。于是增量满足全部局部条件，且
\(\log D=\log B-\log(a!)+O(a)\)，因为 \(B/((M-1)!a!)\) 约分后的分子至多指数增长。四行增量的实大小因此至多
\[
 \exp\big(-(n-a)\log a+O(a)\big).
\]
取 \(M\ge(3+\epsilon)a\) 就能照旧舍入。在初值基下取单位组目标 \((1,\alpha_1)\)，其余目标为零，可得 \(O(a)\) 权重。这也适用于 \(M\ge3a+Ca/\log a\)，C 为足够大的常数。

## 对完整网格的改进

对固定 \(\epsilon>0\)，[完整网格](gamma_cm_dickmanpairmixedgrid_zh.md)的上端可缩至 \(M=\lceil(7+\epsilon)a\rceil\)。在上段把实际起点改为 \(a'=\lceil(1+\epsilon/12)a\rceil\)，即可令
\[
 n-a'=\lfloor(M-1+a')/4\rfloor-a'\ge (1+\epsilon/8)a
\]
对充分大 a 成立。于是积分拆分中两项误差均为 \(o(1/a!)\)，剩下的 \(1/M!\) 网格修正仍可从 a 开始，保留[二次高度](gamma_cm_dickmanpairmixedsmooth_zh.md)。

