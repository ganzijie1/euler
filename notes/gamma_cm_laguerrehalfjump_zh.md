# 两个有理阶乘级数的射线差

取
\[
 a_k=\frac{((2k)!)^2}{(k!)^3},\qquad
 b_k=a_k(4H_{2k}-3H_k).
\]
令 \(\Delta A(x),\Delta B(x)\) 为 \(\sum a_k x^k,\sum b_k x^k\) 的上、下射线 Borel 和之差，\(x>0\)。则
\[
 \Delta A(x)\ne0,\qquad \Delta B(x)=(\gamma-\log x)\Delta A(x).
\]
特别地 \(\gamma\) 有理等价于这两个级数的某个非平凡有理线性组合在 1 的上下射线和相等。

## 半整数参数

沿用[周期系数的单积分](gamma_cm_laguerrerayperiod_zh.md)。置 \(s=-1/2,\ v=16x\)。则 \(T_s(v)\) 正是 A 的上射线和。对应于
\[
 -\partial_s T_s(v)-
 \int_0^1\frac{T_s(v)-T_s(tv)}{1-t}\,dt
\]
的系数是 \(a_k(2\sum_{i=0}^{k-1}1/(i+1/2)-H_k)=b_k\)。由于射线求和的局部一致性，此式给出 B 的上射线和。

在前文的 J 括号中把 u 换为 \(v u\)。由于求导作用在 \(u^{-s-1}\) 上产生的是 \(\log u\)，而 B 的定义中没有 \(2H(s)-\gamma\) 项，B 对应的括号为
\[
 J(vu)-\log v-2H(s)+\gamma .
\]
跨越 \(vu=1\) 时，J 的贡献按前文计算为 \(J(1)=-2\pi\cot(\pi s)=0\)。剩余常数为 \(\gamma-\log x\)，因为 \(H(-1/2)=-2\log2\)。A 的上射线和虚部为
\[
 \frac{1}{\sqrt\pi}\int_{1/v}^\infty
 \frac{e^{-u}}{\sqrt{u(vu-1)}}\,du>0 .
\]
取上下差得证。

## 有理平移

令 \(a(t)=\Gamma(2t+1)^2/\Gamma(t+1)^3\)，则 \(a'(k)=b_k-\gamma a_k\)。因此若 \(\gamma\) 有理，这个连续插值在每个非负整数的一阶导数都是有理数。它的导数序列在 \(x=1\) 的射线差消失。要从此得到矛盾还需控制有理系数组合的射线差。
## 整数性和模素数的两个区段

令 \(h=(p-1)/2\)，p 是奇素数。记 \(A_h,B_h\) 为截到次数 h 的多项式。则 a 和 b 都是整数，且形式级数满足
\[
 A\equiv A_h,\qquad B\equiv B_h-12x^p A_h\pmod p.
\]
证明中用
\[
 v_p(a_k)=\sum_{q=p,p^2,\ldots}
 \big(\lfloor k/q\rfloor+2(\lfloor 2k/q\rfloor-2\lfloor k/q\rfloor)\big).
\]
每个 \(q\le 2k\) 的贡献至少为 1，已足以清掉调和分母，这也适用于 2。模奇素数时，若 \(k>h\)，除非第一项恰为 1，否则 b 是 p 的倍数。这迫使 \(k=p+j,\ 0\le j\le h\)。此时 \(2k<p^2\)，由 \(a_k=k!\binom{2k}k^2\) 与 Lucas 公式得 \(a_k/p\equiv-4a_j\)，且 \(p(4H_{2k}-3H_k)\equiv4H_2-3=3\pmod p\)。相乘得到第二块的系数。
## 模素数的平移方向

记 \(\theta=x\partial_x,\ L=\theta-4x(2\theta+1)^2\)。引入形式变量 \(\ell,\ \theta\ell=1\)。则
\[
 LA=0,\qquad L(B+\ell A)=1.
\]
这是因为 \(k a_k=4(2k-1)^2 a_{k-1}\)，并且
\(b_k/a_k-b_{k-1}/a_{k-1}=4/(2k-1)-1/k\)。常数项来自 \(\theta\ell\)。

对任何奇素数 p，在 \(\mathbb F_p[x,\ell]\) 上令 \(V=\theta^p-\theta\)。对每个有理常数 c，在可约化时
\[
 VA=0,\qquad V(B+(\ell-c)A)=-A .
\]
在任意非零点 \(x_0\)，向量 \((A_h(x_0),\theta A_h(x_0))\) 非零。若同时为零，L 的二阶项在该点非零，由消失阶比较及 \(h<p\)，只能是零多项式，与常数项 1 矛盾。所以即使在 1 处，保留导数后也能看到这个平移。

在复解析端令 \(\ell=\log x\)。前面的恒等式给出
\[
 \Delta\big(B+(\ell-c)A\big)=(\gamma-c)\Delta A .
\]
若 c 等于有理的欧拉常数，这一解沿整个正实轴无射线差，但模 p 的 V 仍把它送到一个有非零射线差的方向。若能证明无射线差的有理形式解在此平移下保持无射线差即可排除有理性。此处尚无这样的保持定理。

