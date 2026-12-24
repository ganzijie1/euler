# 二阶积分的绝对值代价恰等于圆周距离

设 \(I_j=I_{2,j-1}\)，\(m_j=j(j+1)\)，\(r_j=6H_j-1/m_j\)。取任意固定整数 \(B\)、正有理数 \(Q\)、有理余数 \(a\in\mathbb Q/\mathbb Z\)。对任意给定起点 \(J_0\ge1\)，有
\[
 \inf_b\sum_{j\ge J_0}|b_j|I_j
 =\|6B\gamma+3\log Q-a\|_{\mathbb R/\mathbb Z},
\]
其中有限支撑的整数权重满足
\[
 \sum b_j=B,\qquad \prod m_j^{b_j}=Q,\qquad
 \sum b_j r_j=a\bmod1.
\]
这条等式没有假定 \(\gamma\) 无理。

## 用一个大系数实现主要积分

下界由积分展开和三角不等式直接给出。取 \(J\to\infty\)，用 \(d\in[-1/2,1/2]\) 表示 \(6B\gamma+3\log Q-a\)。取偶整数 \(b\) 使 \(|d-b I_J|\le I_J\)，故 \(|b|=O(J^4)\)。在 \(J\) 处放置权重 \(b\)。剩下的目标为
\[
 B'=B-b,\quad Q'=Qm_J^{-b},\quad a'=a-br_J,
\qquad\|6B'\gamma+3\log Q'-a'\|\le I_J=O(J^{-4}).
\]

## 远处的修正

取 \(K=J^2,\ N=10^6 J^3,\ \alpha=5/2,\ \beta=11/4\)。断言剩余目标可用 \(K\le j\le N,\ |b_j|\le j^\beta\) 实现。若失败，应用[带权重和的有限对偶论证](gamma_sondow_masswindow_zh.md)，其中起点改为 \(K\)，得到
\[
 \|B'\lambda+\chi(a')+u(Q')\|\ge1/8 .
\]
该论证中在使用目标以前所得的估计均适用。具体地，存在整数 \(c=O(K^{4-\alpha})=O(J^3)\)，使 \(\chi(a')=ca'\)，这是由于 \(a'\) 的分母整除 \(\operatorname{lcm}(1,\ldots,\lfloor N/4000\rfloor)\)。置 \(v(k)=u(k)+3c\log k,\ z=\lambda+6c\gamma\)，有
\[
 z=O(N^{-\alpha}\log N),\qquad
 2v(j)=-z+O(j^{-\alpha})\quad(K\le j\le N/9000).
\]
对 \(1\le k\le J+1\)，比较 \(K\) 和 \(kK\)，得 \(2v(k)=O(K^{-\alpha})\)。又对固定 \(k\)，在 \([K,kK]\) 上相邻差为 \(O(K^{-\alpha})\)，由 \(v(kK)-v(K)=v(k)\) 得 \(v(k)=o(1)\)。所以 \(v(Q)=o(1)\)，且由 \(b\) 为偶数，
\[
 v(Q')=v(Q)-b(v(J)+v(J+1))=o(1)+O(J^4K^{-\alpha})=o(1).
\]
从而
\[
 B'\lambda+\chi(a')+u(Q')
 =B'z+v(Q')-c(6B'\gamma+3\log Q'-a')=o(1)\pmod1 ,
\]
矛盾。远处修正的绝对值代价至多 \(O(\sum_{j\ge K}j^{\beta-4})=o(1)\)，主项代价趋于 \(|d|\)，得证。

## 无理性等价于一个下确界为零

放开权重和，固定 \(Q=2,\ a=0\)。若 \(\gamma\) 无理，右侧下确界为零。若 \(6\gamma\) 的既约分母为 \(q\)，右侧下确界恰为 \(\|3q\log2\|/q>0\)。因此可以精确描述有理情形会留下的正下界。仍须独立证明存在代价任意小的表示，才能排除该情形。
