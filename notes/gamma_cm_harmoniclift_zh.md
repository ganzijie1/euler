# 精确保留有理值的正多项式取整

令 \(B\ge1\) 是整数。存在绝对正常数 \(c,C\)，使对充分大的 N，每个满足
\[
 T\in\mathbb Q,\quad \operatorname{den}(T)\le cN,\qquad
 C\frac{B\log N}{N^2}\le T-B\gamma\le c\frac{B}{N}
\]
的 T 都有整系数表示 \(P=\sum_{j=1}^N w_j x^j\)，满足
\[
 P>0\quad(0<x\le1),\qquad P(1)=B,\qquad
 \sum w_j\log j=0,\qquad \sum w_j H_j=T.
\]
这里下界与[正多项式的必要误差](gamma_cm_harmonicpositive_zh.md)在常数倍内一致。此结论以已知有理数与 \(\gamma\) 的相对位置为前提。

## 整数解与核

取 \(a=2^r\)，考虑
\[
 P=Bx^a+Q(x)-Q(x^2),\quad Q(1)=Br,\quad
 Q\in x^a\mathbb R[x],\quad\deg Q\le 8a.
\]
记 \(d=8a-1\)。从 \(Q_0=Br x^a\) 出发，改变量为 \((1-x)R\)，R 的下标在 \([a,d]\)。令 \(\theta=x\,d/dx,\ D(z)=(2z+1)(2z+2)\)。对 \(R=x^j\)，T 的改变量是
\[
 H_j-H_{j+1}-H_{2j}+H_{2j+2}=1/D(j).
\]
因此整数 R 可以实现 \(L^{-1}\mathbb Z\) 的全部改变量，其中 \(L=\operatorname{lcm}_{a\le j\le d}D(j)\)。从 \(2a+1\) 至 \(16a\) 的每个整数均整除 L，故 \(1,\ldots,16a\) 的每个整数也整除 L。基础值的分母整除 L。只要 \(\operatorname{den}(T)\le16a\)，就有整系数特解。

在 R 空间，保持 T 的实核由 \(D(\theta)S,\ S(1)=0\) 给出，S 的下标仍在 \([a,d]\)。使用以下整数基向量张成实核
\[
 V_h=D(\theta)[x^{d-h}(1-x)^h],\qquad 2\le h\le d-a,
 \qquad V_*=x^j-3x^\ell
\]
其中 \(a\le j<\ell\le d,\ D(\ell)=3D(j)\)。前一组对应的 S 恰张成在 1 有二重零的子空间，最后一项对应 \((x^j-x^\ell)/D(j)\)，在 1 只有一重零。

为保证 j 和 \(\ell\) 存在，从 \((u,v)=(19,11)\) 开始，反复作
\[
 (u,v)\longmapsto(97u+168v,\ 56u+97v).
\]
保持 \(u^2-3v^2=-2,\ u\equiv v\equiv3\bmod4\)，故 \(\ell=(u-3)/4,\ j=(v-3)/4\) 可用。令 a 为不超过 \(j/2\) 的最大二次幂，则 \(2a\le j<4a,\ \ell<8a\) 对充分大的项成立。相邻 a 比值有绝对上界。取满足 \(16a\le N\) 的最后一项，因而 \(a\asymp N\)。

## 取整误差

设已有实解。把实解与整系数特解的差除以 \(1-x\)，按上面的实核基展开。逐个取系数上整，得到另一个整系数解。Q 的扰动为
\[
 Z=(1-x)(b_*V_*+\sum b_h V_h),\qquad 0\le b_h,b_*<1 .
\]
断言 \(Z(x)-Z(x^2)\ge -C_1 x^a(1-x^a)/a\)。

写 \(n=d-a,\ y=1-x\)。展开两次求导可知 \(\sum_h |V_h|\) 由常数倍的
\[
 x^a\sum_{h=2}^n x^{n-h}(a^2y^h+ah y^{h-1}+h(h-1)y^{h-2})
\]
控制。当 \(x\ge3/4\)，提取 \(x^{n-2}\) 并按 \(y/x\le1/3\) 求和，得到 \(O(x^a e^{-ay})\)，这里用 \(x^{n-2}\le e^{-(n-2)y}\) 吸收 \((1+ay)^2\)。当 \(1/32\le x\le3/4\)，各项去掉 \(x^a\) 后均指数小。因 \(j\ge2a\)，特殊向量也满足相应界。因此在 \(x\ge1/32\) 时
\[
 |Z(x)|\ll x^a\min(1-x,1/a)\ll x^a(1-x^a)/a .
\]
当 \(x<1/32\)，每个 \(V_h(x)\) 非负。确实，令 \(u=d-h-hx/(1-x)\)，则
\[
 V_h=x^{d-h}(1-x)^h(4u^2+6u+2-4hx/(1-x)^2)
\]
且 \(u\ge a-7a/31\)。此时 \(V_*\) 也非负，故 \(Z(x)\ge0\)。若 \(x^2<1/32\)，由粗估 \(|Z(x^2)|\ll a^3 x^{2a}\) 即可吸收此项。断言成立。

## 匹配实数目标

取前文改进构造中的实多项式 \(Q=B x^a h\)，只做降次，暂不取整。令其中的 \(\epsilon\) 从 \((C_1+2)/a\) 变化至 1。对应的 P 满足
\[
 P\ge B(x^K+(\epsilon-a^{-2})x^a(1-x^a)).
\]
因此取整后仍严格为正。参数在左端时误差为 \(O(B\log a/a^2)\)。在右端时，利用前文的正积分核，单独在 \(1-1/a\le x\le1-1/(2a)\) 积分，误差至少为常数倍 \(B/a\)。T 随参数连续变化，且 \(a\asymp N\)，故存在实解给出指定的 T。对它使用上述取整即证。


