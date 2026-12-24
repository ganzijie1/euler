# 一次出现指数积分时的首项

设 \(U=e^{-x},\,Y=\operatorname{Ein}(x)\)，令
\[
 H=A(x,U)Y+B(x,U),\qquad \operatorname{ord}_0 H=k
\]
其中 \(A,B\in\mathbb Z[x,U]\) 的总次数至多 \(D\)，且 \(A(x,U)=a x^r+\dots,\ a\ne0,\ r<k\)。取 \(100\sqrt k\le D\le k\)。则
\[
 \log\operatorname{den}[x^k]H
 \le k\log D+\log\max(1,|\operatorname{num}a|)+O(k).
\]
特别地，若 \(A(0,1)=\pm1\)，则首项分母的对数至多为 \(k\log D+O(k)\)。

## 消去积分

以撇号表示沿 \(U=e^{-x}\) 的导数，则
\[
 W=x(AH'-A'H)=A^2(1-U)+x(AB'-A'B)
\]
为只含 \(x,U\) 的整系数多项式，次数至多 \(2D+1\)。沿曲线首项为 \((k-r)a[x^k]H\) 乘 \(x^{k+r}\)。对 \(p\le L=\lceil4(k+1)/D\rceil\)，按[纯指数计算](gamma_ein_expcost_zh.md)换元 \(t=1-e^{-x}\)，在 \(k+r\) 处的系数的分母对数每个素数至多
\[
 (2D+1)\log(1+(k+r)/(2D+1)).
\]
合计为 \(O(k)\)。除以 \((k-r)a\) 至多增加 \(\log k+\log|\operatorname{num}a|\)。

在 \(p>L\) 处直接估计 \(H\)。由卷积，分母整除 \(k!\operatorname{lcm}(1,\ldots,k)\)，这一段的代价为 \(k\log(k/L)+O(k)\)。合并即得估计。

## 全部素数同时接近该量级

加入一次项时，若只约束次数且要求 \(A(0,1)=1\)，还需检查这样的高消失阶能否用整数 \(B\) 实现。常数项为 1 的限制事实上会阻碍高阶消失。对任意素数 \(p<k\)，第 \(p\) 项满足
\[
 p^2[x^p]H\equiv-A(0,1)\pmod p.
\]
故 \(A(0,1)\) 必须被所有小于 \(k\) 的素数整除。因而这一特殊假设在 \(k\ge3\) 没有实例。一般式的有效应用应允许 \(\log|\operatorname{num}a|=O(k)\) 或计入辅助多项式本身的高度。
