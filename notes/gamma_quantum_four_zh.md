# 两组阶乘同余与一个实线性形式

记 \(D=N!, T=\sum_{i<N}(-1)^ii!, f=\operatorname{Ein}(1)\)。固定有理数 a，\(1/2\le\sigma<1\)。对非零整数四元组 \((u,v,w,s)\) 满足
\[
 v\equiv Tu,\qquad s\equiv Tw\pmod D,\qquad
 \max(|u|,|v|,|w|,|s|)\le D^\sigma
\]
有一致下界
\[
 |w+v/e-(f-a)u|\ge D^{2-3\sigma-o(1)}.
\]
当 \(\sigma>1/2\)，由格的余体积 \(D^2\) 和对称凸体定理得匹配的对数主项。具体取 u、v、s 的范围为 \(cD^\sigma\)，线性形式的范围为 \(C D^{2-3\sigma}\)，先选 c 小再选 C 大即可。若欧拉常数有理，取 \(a=\gamma\) 就把 \(f-a\) 换成 \(E_1(1)\)。

## 四列插值

沿用[三列插值](gamma_cm_dickmanpairmixednecessary_zh.md)的阶乘基。取 \(\sigma<\tau<1,\ J=\lceil\tau N\rceil,\ n=N-J,\ k=2J-2n-\lceil N/\sqrt{\log N}\rceil\)。写 \(\widehat F=\sum_{i\ge0}(-1)^ii!x^{-i}\)。选次数至多 J 的 q、t，令
\[
 p=[q\widehat F]_{\ge0},\quad r=[t\widehat F]_{\ge0}.
\]
要求两个形式余项 \(p-q\widehat F,r-t\widehat F\) 均为 \(O(x^{-n-1})\)，并且
\[
 L=x t+e^{-x}p-xq(\operatorname{Ein}(x)-a)=O(x^k).
\]
与三列证明相同，\(2n+k\) 个方程的整数系数为 \(\exp(O_a(N))\) 以内，\(2(J+1)\) 个未知数。抽屉原理给出非零解，阶乘基高度 \(\exp(o(N\log N))\)。

若 q 为零，则 p 为零，t 只能有 \(k-1,\ldots,J\) 次项。这些项的个数 \(m=\max(0,J-k+2)\) 至多为 n，因为 \(J-n\) 线性增长。若 \(m>0\)，取第二个形式余项的前 m 个方程，除去行列中的非零因子后矩阵是 \(\binom{i+l}i,\ 1\le i\le m,\ k-1\le l\le J\)。各列除以 \(l+1\) 后各行依次是关于 l 的零到 \(m-1\) 次多项式，在 m 个不同整数取值，故矩阵可逆。于是 t 和 r 也为零，矛盾。

## 秩与次数

对行 \((q,p,t,r)\) 用算子
\[
 \mathcal D=(\theta q+q,\ \theta p-x(p-q),\
 \theta t+t-q,\ \theta r-x(r-t)-p),\qquad \theta=x\partial_x.
\]
则 L 变为 \(\theta L\)，两个形式余项 \(U,V\) 变为 \((\theta-x)U,(\theta-x)V-U\)。

令 \(F=xe^xE_1(x)\)，定义 \(A=xq,\ B=e^{-x}(p-qF),\ C=xt,\ E=e^{-x}(r-tF)\)。对应于 \(\mathcal D\) 的四个标量函数为
\[
 A,\quad B,\quad C-A\log x,\quad E-B\log x.
\]
直接求导可验变换后的四项分别等于原项的 \(\theta\) 导数。变换矩阵在正轴可逆。A 与第三项由对数项分离，它们的非零线性组合不趋于零。B 和最后一项指数衰减，且它们之比不恒定。事实上 \(p-qF\) 有非零 Laurent 渐近首项，否则发散的阶乘级数将是有理函数的展开。若 t 非零，同理 \(r-tF\) 有首项。因此 \(E/B\) 或为零，或以非零常数乘整数幂为首项，不能等于 \(\log x\) 加常数。故四项线性独立，前四行 Wronski 行列式非零。

在零点用 L 替换第二列，得到行列式消失阶至少 k。在无穷远用两个形式余项减列，次数至多 \(2J-2n+O(1)\)，因为提升三次只改变固定阶数。因此在 1 处的消失阶为 \(o(N)\)。对行列式作 \(\theta\) 微分，列变换贡献是迹乘原行列式，其余项是逐行提升。故能在 \(o(N)\) 阶内选出四行在 1 处独立。

## 行列式比较

乘 \(J!\binom NJ\) 后两组同余均成立。这里两个形式余项的负次系数乘 \(J!\) 后均有 \(J!n!\) 因子，提升后仍保留，第四列额外减去的正是第一组余项。零点余项及高度估计同三列证明，所得四行的高度至多为 \(D^{\tau+o(1)}\)，实线性形式绝对值至多为 \(D^{2-3\tau+o(1)}\)。

用待测行与其中三行组成非零行列式，按两组同余至少为 \(D^2\)。沿实线性形式所在列展开，三个辅助行贡献至多 \(D^{2+\sigma-\tau+o(1)}\)。因此待测行的实线性形式至少为 \(D^{2-3\tau-o(1)}\)，令 \(\tau\downarrow\sigma\) 即证。

[有理运算复核](verify_gamma_quantum_four.py)中 450 组均在第 3 次提升时取得满秩，同时核验零点条件和两列整除。
