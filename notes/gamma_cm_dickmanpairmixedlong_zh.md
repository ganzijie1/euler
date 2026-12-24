# 长区间的整值障碍

给定 \(1\le b\le Ca,\ a+1\le M\le Ca\)，均为整数。取任意整数权重 \(w_d\)，记
\[
 S=\sum_{d=a}^M w_d V_d(b),\quad H=\max(1,\max_d|w_d|),\quad q=\operatorname{den} S.
\]
若 \(S\ne0\)，则一致有
\[
 \log H+\log q\ \ge\ \tfrac12 a\log a-o(a\log a).
\]
这里不必限制 \(M/a\) 小于任何特定常数。证明的关键是，若输出分母很小，则连递推系数的分母也很小。

## 局部引理

写 \(Y=(V_a,V_{a+1})^t\)，用递推
\[
 W_a=(1,0),\quad W_{a+1}=(0,1),\qquad W_{d+1}=(2+b/d)W_d-W_{d-1}
\]
得到 \(W_d Y=V_d\)。写 \(U=\sum w_dW_d\)，于是 \(UY=S\)。对 \(p\nmid b\) 有
\[
 v_p(U_j)\ge -\max(0,v_p(q)-v_p(a!)),\qquad j=1,2 .
\]

事实上，连续两行行列式为 1。若 \(a\le d<e\le M\)，从 \(d,d+1\) 两行向前展开，得
\[
 \left(\prod_{k=d+1}^{e-1}k\right)\det(W_d,W_e)\in\mathbb Z.
\]
所以所有行及两行子式的分母均整除 \(B=(M-1)!/a!\)。记 \(t=v_p((M-1)!),\ u=v_p(a!)\)。若 \(t=u\) 则已证。否则取 \(k=p\lfloor(M-1)/p\rfloor\)，则 \(a<k<M\)，且
\[
 k!V_{k+1}(b)\equiv b^{k+1}\pmod p .
\]
由定义，除最高次外每项含因子 k。因此 \(v_p(V_{k+1})=-t\)。令 \(W=W_{k+1}\)，用恒等式
\[
 U V_{k+1}-W S=\det(U,W)(V_{a+1},-V_a)
\]
及 \(a!Y\) 整数，右端各项赋值至少 \(-(t-u)-u=-t\)，而 \(WS\) 的赋值至少 \(-(t-u)-v_p(q)\)。除以 \(V_{k+1}\) 即证。

## 全局下界

令 \(B_b\) 为 B 中仅保留 \(p\mid b\) 的部分。故 \(q B_b U\) 为整数行，且
\[
 \log B_b\le M\sum_{p\mid b}\frac{\log p}{p-1}=o(a\log a).
\]
当 b 为二次幂时此项为 \(O_C(a)\)。递推给出 \(\|U\|\le H e^{O_C(a)}\)，由定义也有 \(|S|\le H e^{O_C(a)}\)。用
\(a V_{a+1}=(a+b)V_a+\theta V_a\)
转换，得到 \((1,V_a,\theta V_a)\) 的整数关系
\[
 q B_b(-a S,\ a U_1+(a+b)U_2,\ U_2).
\]
若 S 非零，应用[三坐标下界](gamma_cm_dickmanpairmixedsharp_zh.md)即得结论。若 S 为零而 U 非零，可用[齐次下界](gamma_cm_dickmanpairmixedhom_zh.md)把右边主项提高到 \(a\log a\)。

## 对消去对数的限制

取两个不同正整数尺度 \(b_1,b_2\le Ca\)，各自的加权输出为 \(S_1,S_2\)。假设
\[
 S_1\log b_1+S_2\log b_2=0,\qquad S_1+S_2=T .
\]
选使 \(v_p(b_1)\ne v_p(b_2)\) 的素数。由唯一分解，第一式可将对数换成此素数的赋值。解两式可知各输出分母整除
\(\operatorname{den}(T)|v_p(b_1)-v_p(b_2)|\)。
所以若权重与 T 分母都至多 \(e^{O(a)}\)，充分大 a 时必有 \(S_1=S_2=0\)。此处尺度无须固定比例。对固定多尺度，当全 1 行与各素数赋值行组成的矩阵列满秩时，同理由克拉默法则成立。

于是用这些区间、权重和尺度组合 \(A_d+(\gamma+\log b)V_d\)，精确消去对数且保留小分母的非零 \(\gamma\) 系数这一方案受阻。这里没有排除赋值矩阵加全 1 行后仍降秩的多尺度方案，也没有排除补入外部对数逼近。

## 进一步放宽上端

令 \(P_d,Q_d\) 为同一递推从 \((0,1),(1,0)\) 两种初值（下标 0,1）出发的解。直接代入一阶微分方程得
\[
 P(t)=\frac{t}{(1-t)^2}e^{bt/(1-t)},\qquad
 Q(t)=1-P(t)\int_0^t e^{-bs/(1-s)}ds .
\]
具体地，算子 \((1-t)^2\partial_t-(1/t+b-t)\) 对两式的输出分别为 0 与 \(-1/t-b\)。当 \(p\mid b\) 时两个指数级数的系数均为 p 进整数，故 P 各项整，Q 到 M 次的分母赋值至多 \(\lfloor\log_p M\rfloor\)。由初值矩阵行列式为单位，\(W_d\) 的坐标是这两解在 d 和 a 或 \(a+1\) 处的二阶子式（允许变号）。因此可将前述 \(B_b\) 换为
\[
 L_b=\prod_{p\mid b}p^{\lfloor\log_p M\rfloor}.
\]
取 \(M\le a^C\) 时 \(\log L_b=O_C(\log^2 a)\)。实处 \(P_d=V_d/b\le d e^{2\sqrt{bd}}\)，由二项式上界和指数级数平方得到。积分的系数可用正号指数级数逐项控制，故 \(Q_d\) 亦为 \(M^{O(1)}e^{O(\sqrt{bM})}\) 以内。因此上述下界适用于 \(b\le Ca,\ M\le a^C,\ \sqrt{bM}=o(a\log a)\)。固定 b 时覆盖到 \(M=a^2\)。

