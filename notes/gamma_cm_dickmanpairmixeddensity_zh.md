# 三尺度单位输出的起点密度

沿用[三尺度阈值](gamma_cm_dickmanpairmixedthreshold_zh.md)的 \(b_i=1,2,4\)。固定 \(C>0\) 及 \(1<\lambda<3\)。令 \(E\) 为在区间 \([a,\lfloor\lambda a\rfloor]\) 内有整数权重 \(|w_{id}|\le e^{Ca}\) 给出
\[
 S_1+S_2+S_3=1,\qquad S_2+2S_3=0
\]
的正整数起点集合。若 \(\lambda<2\)，则 \(E\) 有限。若 \(2\le\lambda<3\)，则
\[
 \limsup_{X\to\infty}\frac1{\log X}\sum_{a\in E,\ a\le X}\frac1a
 \le\frac{\log(\lambda/2)}{\log(3/2)}.
\]
特别地，区间截至 \(2a\) 时，对数密度为零。

## 同时利用两个尺度

令 \(M=\lfloor\lambda a\rfloor\)，写 \(S=(1+z,-2z,z)\)，用阈值笔记的初值坐标 \(X_i,Y_i\)。[长区间分母引理](gamma_cm_dickmanpairmixedlong_zh.md)对 \(S_1\) 表明 \(z\ne0\) 最终成立，否则 \(S_1=1\)。令
\[
 U=(z,-Y_2,4Y_3).
\]
在每个奇素数处，\((M-1)!z\) 为整数，后两项减去 \(z\) 乘各自的 \(\alpha_{b_i,p}\) 后均属于 \(a!\mathbb Z_p\)，见[局部格](gamma_cm_dickmanpairmixedtriple_zh.md)。实处大小及 2 处分母至多 \(e^{O(a)}\)。

更一般地，若上述向量在所有奇素数处的末两项余量都属于 \(A!\mathbb Z_p\)，其中 \(a\le A\le 2a\)，则
\[
 M\ge 2A-O(a/\log a).
\]
为证此式取 \(n=\lceil(M-1+A)/3\rceil\)，\(B=(2n)!n!\)，用[同时逼近](gamma_cm_dickmanadelic_zh.md)中两个尺度的三行，按阈值笔记减去第一列以适配 \(\alpha\)。选其中两行与 \(U\) 组成非零行列式 \(J\)。实处上界为 \(((2n)!)^2e^{O(a)}\)。在奇素数处减列再展开得
\[
 v_p(J)\ge v_p(B)+\min\{v_p(A!),v_p(B)-v_p((M-1)!)\}.
\]
两项之差造成的总损失为 \(O(a)\)，因为 \(B/((M-1)!A!)\) 可写成二项式系数之比乘至多两个 \(O(a)\) 的整数。2 处也只损失 \(O(a)\)。于是
\[
 \log B+\log(A!)\le 2\log((2n)!)+O(a),
 \qquad (A-n)\log a\le O(a).
\]
这就给出所需估计。取 \(A=a\) 得第一项结论。

## 两个起点之间的约束

固定 \(g\) 满足 \(1<g<3/\lambda\)。若两个充分大的成功起点 \(a\le a'<ga\)，可将权重补零到公共区间 \([a,\lfloor\lambda a'\rfloor]\)。两组相减后输出为零。由三尺度阈值的齐次下界，所有初值坐标完全一样。于是同一个 \(U\) 兼有起点 \(a\) 的分母限制与起点 \(a'\) 的局部精度。取 \(A=a'\) 得
\[
 a'\le (\lambda/2)a+O(a/\log a).
\]

按递增次序分组，相邻成功起点比值小于 \(g\) 时放在同组。组内全部投影相同。对首项 \(a\)，如组内存在超过 \(2a\) 的项，先看首个超过 \(2a\) 的项，其局部精度也满足 \(A=2a\)，立即矛盾。因此每组有限且末项与首项的比值至多 \(\lambda/2+o(1)\)。在对数坐标上每组占据长度至多 \(\log(\lambda/2)+o(1)\)，组间留出长度至少 \(\log g\)。各组的调和和至多为其长度加上首项倒数，后者总和有界，因为各组首项至少按几何级数增长。于是上密度至多为
\[
 \frac{\log(\lambda/2)}{\log(\lambda/2)+\log g}.
\]
令 \(g\uparrow3/\lambda\) 即得。这个限制只针对三尺度的单位输出，还没有给出有理逼近所需的实端误差。
