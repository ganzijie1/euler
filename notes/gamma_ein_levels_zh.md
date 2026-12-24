# 同一权重的系数同时提取

设 \(U=2f(w)-f(w^2)-r,\ X=e^{-w^4/d}\)，其中 \(0<r<1\) 为固定有理数，\(d\) 为正整数。令
\[
 P=\sum_{i\le s,j\le s^2} a_{ij}U^i X^j,\qquad
 h=\log\max |a_{ij}|,\qquad H=h+4\log(s+2)
\]
为非零整系数多项式及其高度参数。假设 \(P(U,X)\) 在零点至少消失 \(L\) 阶。设 \(t=\epsilon Ld/s^2\to\infty\)，\(s\sqrt t\le\epsilon L\)，\(H=o(L)\)，其中 \(\epsilon>0\) 为充分小的固定常数。

对任意正整数 \(m\)，置 \(D=(d/m)^{1/3}\)，要求 \(D^4\ge2t,\ D/m\ge10H\)。如果 \(\gamma=r\)，则
\[
 \min_{a_{ij}\ne0}(i+j/m)\gg \frac{Lt}{D^5}
\]
只要 \(Lt/D^4\) 大于充分大常数乘 \(H\)。

## 取值与相位

如[同相位插值](gamma_ein_periodic_zh.md)，取 \(z=w^4\)，在右半平面取主根。半径 \(2t\) 对应的复合函数对数模至多 \(H+O(s\sqrt{t}+s^2t/d)\)，故调和比较给出
\[
 \log|P(U,X)|\le H-cLt\Re(1/z),\qquad |z|\ge t,\quad\Re z\ge0 .
\]
这里 \(|U|<1\) 在该区域成立。假设 \(\gamma=r\)，则 \(U=2e^{-w}w^{-1}(1+O(1/D))\) 在 \(|w-D|\le D/10\) 上一致成立。设 \(w=D u\)，则在 \(u=1\) 邻域内
\[
 \log(U/X^m)=D(u^4-u)-\log(Du/2)+O(1/D).
\]
在固定小圆 \(|u-1|=1/20\) 上主项模至少为 \(c_1D\)。对所有 \(|v|=1\)，取辐角绝对值至多 \(\pi\) 的对数，用 Rouché 定理解 \(\log(U/X^m)=\log v\)。在所得点 \(\Re(1/z)\gg D^{-4}\)，且 \(D/(2m)\le-\log|X|\le2D/m\)。

令 \(l=\min(mi+j)\)，则
\[
 X^{-l}P(U,X)=\sum_{mi+j=l}a_{ij}v^i+O(e^{H-D/(2m)}).
\]
首项多项式非零，某个单位圆取值至少为 1。于是
\(
 -\log 2-2Dl/m\le H-c_2 Lt/D^4.
\)
得到结论，允许最低层有任意多个并列单项式。

## 两种参数

在此前的 \(L=\lceil s^{1.51}\rceil,\ d=s,\ h\le s^{0.025}\) 下取 \(m=\lfloor s^{0.23}\rfloor\)，有 \(D=s^{0.25666\ldots+o(1)}\)，\(D/m=s^{0.02666\ldots+o(1)}\)。因此
\[
 i+j/m\gg s^{0.73666\ldots}.
\]
尤其对 \(j=0\) 的最低次数，比原来同相位方法的 \(s^{0.30}\) 更高。

把第二变量次数上界 \(s^2\) 改成 \(N=\lceil s(\log s)^3\rceil\)，同时令 \(t=\epsilon Ld/N\) 并在增长估计中用 \(Nt/d\) 替换 \(s^2t/d\)。取
\[
 L=\lfloor c_3 s\log s\rfloor,\quad d=\lceil(K\log s)^3\rceil,\quad m=1 .
\]
取 \(K\) 足够大，固定 \(c_3>0\) 充分小。抽屉计数给出系数在 \(0,\pm1\) 中的非零解，因 \(sN\) 个以上未知数，清分母后前 \(L\) 项的像数目对数至多 \(O_r(L^2\log s)\)。此时 \(t\asymp\log s\)，\(s\sqrt t=o(L)\)，\(D\sim K\log s\)。若 \(\gamma=r\)，则每个这样的解都有
\[
 \min_{a_{ij}\ne0}(i+j)\gg s/(\log s)^3.
\]
因 \(U(0)=-r\ne0,X(0)=1\)，可先约去公共单项式因子，此结论对约去后的多项式仍成立。
