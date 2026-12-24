# 实指数模型的整数根重数

令 \(L=\lceil s^{1.51}\rceil,\ T=L/s,\ b=\lfloor\log T/\log(100\log s)\rfloor\)，固定有理数 \(0<r<1\)。在[实指数模型](gamma_ein_real_rates_zh.md)中取
\[
 U=1-r+\frac{b f(w)-f(w^b)}{b-1},\qquad V=e^{-w^b},\quad W=e^{-\sqrt2 w^b}.
\]
设 \(P=\sum A_{jk}(U)V^jW^k\) 非零，整数系数，各变量次数至多 \(s\)，原点消失阶至少 \(L\)，\(h=\log H(P)\le s^{0.025}\)。取使 \(j+\sqrt2k\) 最小的非零系数多项式 \(A\)。若 \(r=\gamma\)，则
\[
 \operatorname{ord}_1 A\gg
 \frac{s^{0.51}\log\log s}{(\log s)^{1+1.51/0.51}} .
\]
特别，该重数至少为 \(s^{0.51-o(1)}\)。非零辅助多项式由原点抽屉原理确实存在，所需 \(h\ll_r s^{0.02}\log s\)，因为 \(b\) 变化增加的每行对数分母为 \(O_r(s\log b)\)。

## 保留变动的幂次

设 \(z=w^b,\ \lambda=\min(j+\sqrt2 k)\)，令 \(t=cT/b\)，其中 \(c\) 足够小。对 \(F(z)=e^{\lambda z}P(U,V,W)\)，从半径 \((2t)^{1/b}\) 缩到 \(t^{1/b}\)，得到 \(\log|F|\le-c_1 L/b\)。事实上未缩小前的对数模为 \(O(st)+h+O(\log s)\)，所用缩小因子为 \(2^{-L/b}\)。

取主根。在 \(\Re z\ge0,\ |z|\ge t\) 上有
\[
 U-1=\frac{b E_1(z^{1/b})-E_1(z)}{b-1},\qquad
 |U-1|\ll s^{-10}+(bt)^{-1}.
\]
因为 \(t^{1/b}\ge(1-o(1))100\log s\)，且主根的辐角至多 \(\pi/(2b)\)。因此在半平面有 \(\log|F|\le h+O(\log s+s/T)=o(T/b)\)。用调和因子 \(t\Re(1/z)\) 比较，得实区间 \(L/b\le z\le2L/b\) 上 \(\log|F|\le-c_2 T/b\)。由频率间距至少 \(1/((1+\sqrt2)s)\)，其余项的总和也至多 \(e^{-c_3T/b}\)。于是 \(|A(U)|\le e^{-c_4T/b}\)。

在该区间上 \(U-1\) 的取值覆盖 \([\eta/2,\eta]\)，其中 \(\eta=U((L/b)^{1/b})-1>0\)，且
\[
 -\log\eta\sim H=(L/b)^{1/b}\asymp(\log s)^{1.51/0.51}.
\]
这是因为两端主根之差 \(\sim H\log 2/b\to\infty\)，由 \(E_1(y)\sim e^{-y}/y\) 得到。若 \(A(1+x)\) 的首项次数为 \(l\le c_4 T/(2bH)\)，其系数是非零整数。为控制其余项，截断到 \(m=\lceil 2c_4 T/(bH)\rceil\)，由第 \(j\) 项系数至多 \(e^h(s+1)s^j\)，高于 \(m\) 的尾项在 \(|x|\le\eta\) 上小于 \(e^{-c_4T/b}\)。对截断式在上述线段上等距插值，在 \(|x|\le\eta\) 内损失至多 \(e^{O(m)}\)。由 Cauchy 估计，第 \(l\) 项系数绝对值小于 1，矛盾。这证明重数下界。
## 反向估计及同时构造

对每个次数至多 \(s\) 的非零整数多项式 \(A\)，若 \(m=\operatorname{ord}_1 A\)，则 \(m^2\ll s(h+\log(s+1))\)。事实上除去零点处的单项式后，单位圆平均对数非负，半径参数 \(|\theta|\le m/(e^2s)\) 的弧上可从 \(e^{i j\theta}\) 的 Taylor 余项得到 \(|A(e^{i\theta})|\le (s+1)e^{h-m}\)。积分即得断言。因而若 \(r=\gamma\)，必须有
\[
 h\gg \frac{s^{0.02}(\log\log s)^2}{(\log s)^{2+2(1.51/0.51)}}.
\]

另一方面，对任意固定有理数 \(r\in(0,1)\)，甚至可以要求所有非零 \(A_{jk}\) 都有 \(\lfloor T\rfloor\) 重以上的根，代价仍为 \(h\ll_r s^{0.02}\log s\)。在原点消失的方程之外，再记录
\[
 \sum_{i=0}^s a_{ijk}\binom{i}{l},\qquad
 0\le l<\lfloor T\rfloor,\qquad 0\le j,k\le s .
\]
若未知数在 0 至 \(e^h\) 之间变化，附加输出数的对数为 \(O(s^2 T h+s^2 T^2\log s)\)。原点输出数的对数为 \(O_r(L^2\log s+Lh)\)。取 \(h=C_rs^{0.02}\log s\)，常数充分大，则两项之和小于 \((s+1)^3 h\)。因此存在非零同像差。可见连同时给所有系数指定这个重数都不会排除任一候选。

这项构造产生公共因子 \((U-1)^{\lfloor T\rfloor}\)。在原点 \(U-1=-r\ne0\)，可以除掉，但相应的高度可能上升。
