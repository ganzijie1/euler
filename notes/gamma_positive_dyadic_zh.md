# 一阶正系数与二倍伸缩

这是[连续节点判据](gamma_positive_density_zh.md)在 \(h=1\) 的一种写法。相关的二进制求和见 [Hessami Pilehrood 等对 Addison 级数的讨论](https://www2.math.ethz.ch/EMIS/journals/JIS/VOL13/Pilehrood/pilehrood2.pdf)。

令 \(g(t)=t\log t,\ g(0)=0\)，记
\[
 B_n=g(n-1)-2g(n)+g(n+1),\qquad e_n=B_n-1/n .
\]
直接展开有 \(e_n=\sum_{k\ge2}1/(k(2k-1)n^{2k-1})>0\)，在 \(n=1\) 可由单调收敛取极限。望远镜求和得 \(\sum e_n=1-\gamma\)。

令 \(x>0\) 为整数，\(z_n\) 为有限支撑有理数列，\(z_n=x\) 对 \(1\le n\le L\) 成立，且处处 \(z_n\le x\)。若
\[
 \sum z_n B_n=0,\qquad A=x+\sum z_n/n\in\mathbb Z ,
\]
则
\[
 A-x\gamma=\sum_{n>L}(x-z_n)e_n>0.
\]
这是前文的正系数形式，其中 \(x-z_n\) 最终恒为 \(x\)。

## 一族显式关系

设 \(\delta_n\) 是单个位置上的单位向量，定义
\[
 Z_n=2\delta_n-\delta_{2n-1}-2\delta_{2n}-\delta_{2n+1},\qquad
 d_n=n(4n^2-1).
\]
由 \(g(2t)=2g(t)+2t\log2\) 得
\(\langle Z_n,B\rangle=0\)。而 \(\langle Z_n,(1/k)_k\rangle=-1/d_n\)。
令 \(j=\lfloor\log_2 n\rfloor,\ T_n=(j+1)/2+n/2^{j+1}\)。有
\[
 T_1=1,\quad 2T_{2k}-2T_k=1,\quad
 2T_{2k+1}-T_k-T_{k+1}=1\quad(k\ge1).
\]
故 \(z^{(M)}=\sum_{n=1}^M xT_n Z_n\) 在 \(1,\ldots,M\) 恰等于 \(x\)，在更大下标处非正。代回上式得
\[
 0<x\left(1-\sum_{n=1}^M T_n/d_n-\gamma\right)
 \ll x\log(2M)/M^2 .
\]
这里暂不要求括号外的有理项是整数。上界来自 \(e_n\ll n^{-3}\) 和 \(|z_n^{(M)}|\ll x\log(2M)\)。令 \(M\) 趋于无穷得到 \(1-\gamma=\sum_{n\ge1}T_n/d_n\)。

## 连续调节的限制

取两个截断 \(L\le M\) 并作有理凸组合。首 \(L\) 项保持为 \(x\)，且有理值 \(A\) 恰能取遍两端值之间的所有有理数。允许 \(M\) 任意大时，它们覆盖的区间为
\[
 x\gamma<A\le x\left(1-\sum_{n=1}^L T_n/d_n\right).
\]
因此这族调节要产生整数 \(A\)，必须先在该单侧区间内有整数。仅靠连续性无法强制这一点。
