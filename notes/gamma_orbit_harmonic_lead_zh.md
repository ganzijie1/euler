# 单个整数值多项式的最高系数

取[高阶导数](gamma_orbit_harmonic_derivative_cost_zh.md)的记号，令 \(d=n-b\)。在满足
\[
 R=\sum_{i=0}^n r_i\binom Ti\in I_n,\qquad D^bW(E)R\in I_d
\]
的全部多项式中，记最小正 \(r_n\) 为 \(M\)。则
\[
 \log M=\tfrac12 d\log b+O(n).
\]
下界适用于每个次数恰为 \(n\) 的解。其余系数也可由低次解逐项约化。

## 反序与局部换元

令 \(S(x)=\sum_{j=0}^d r_{n-j}x^j\)。第二个整数值条件等价于
\[
 W(1+x)A(x)^b S(x)\in\mathbb Z[[x]]\pmod{x^{d+1}},\qquad A(x)=\log(1+x)/x .
\]
这是把二项式基输出系数从最高次向下排列的结果。对 \(n/b<p\le n\)，沿用前篇分解和换元，记 \(B=b+\epsilon,\ j=\lfloor d/(p-1)\rfloor,\ h=\lfloor d/(p(p-1))\rfloor\)。乘以 \(A(y)^{\pm b}\) 在截断范围至多损失 \(h\) 层。去掉单位因子后，问题变成
\[
 (1+z^{p-1}/p)^B S_*(z),
\]
其中 \(S_*(z)=S(x(z))\) 为 \(p\) 整且常数项不变。原条件成立时该式各系数赋值至少 \(-h-\epsilon\)。反之若该式整，则将 \(S_*\) 乘以 \(p^h\) 再逆换元即满足原条件。

## 下界

取 \(k=\lceil j/2\rceil\)，可假定 \(k\ge1\)。抽取 \(z^{l(p-1)}\) 的系数 \(s_l\) 于 \(S_*\)，记 \(u_l=p^l s_l\)。对 \(k\le i\le 2k-1\le j\) 有
\[
 v_p\left(\sum_{l=0}^{k-1}\binom B{i-l}u_l\right)\ge k-h-\epsilon
\]
因为省去的各项均被 \(p^k\) 整除。写 \((a)_t\) 为上升阶乘，\(a^{\underline t}\) 为下降阶乘。多项式
\[
 F(X)=\sum_{l=0}^{k-1}u_l X^{\underline l}(B-X+1+l)_{k-1-l}
\]
满足 \(F(0)=(B+1)_{k-1}u_0\)，且
\[
 \frac{F(i)}{(B+1)_{k-1}}=
 \frac{\sum_{l<k}\binom B{i-l}u_l}{\binom{B+k-1}i}.
\]
在上述连续整数点向零插值的权重是整数，由前向差分公式即知。分母二项式系数的赋值至多 \(\lfloor\log_p(3n)\rfloor\)，故
\[
 v_p(r_n)\ge k-h-\epsilon-\lfloor\log_p(3n)\rfloor .
\]

## 局部构造

设 \(j\ge1\)，仍取 \(k=\lceil j/2\rceil\)。令
\[
 U(t)=\sum_{l=0}^k\binom{2k-l}{k}\binom{B-k+l-1}{l}(-t)^l .
\]
则 \((1+t)^B U(t)\) 在 \(k+1,\ldots,2k\) 次的系数均为零。下面直接验证。把 \(\binom{2k-l}k\) 写成 \([w^k](1+w)^{2k-l}\)，计算到 \(t^{2k}\) 时可补入 \(k<l\le2k\) 的零项。因此乘积等于
\[
 [w^k](1+t)^B(1+w)^{B+k}(1+w+t)^{k-B}
 =[w^k]\sum_{a=0}^k\binom{k-B}a w^a(1+t)^{k-a}(1+w)^{B+k}
\]
模 \(t^{2k+1}\)，右边次数至多 \(k\)。取 \(S_*(z)=p^{h+k}U(z^{p-1}/p)\)，则输入整，输出在截断范围被 \(p^h\) 整除。常数项赋值至多 \(h+k+\lfloor\log_p(3n)\rfloor\)。当 \(j=0\) 可直接取常数 1。

## 合并

对 \(p\le n/b\) 取前篇统一乘子在该素数处的幂，总代价 \(O(n)\)。对 \(p>n\) 无分母。各素数的局部常数项可乘以 \(p\) 整单位，调成这些素数幂的乘积。对其余系数用中国剩余定理逐个合并，精度取统一乘子的各素数赋值即可。由前篇的求和估计，\(h,\epsilon,\lfloor\log_p(3n)\rfloor\) 引起的对数损失合计 \(O(n)\)，而 \(\sum_{n/b<p\le n}k\log p=\tfrac12 d\log b+O(n)\)，即得结论。

## 控制其余系数

固定 \(b\) 依次对每个次数 \(i\ge b\) 取最高二项式系数最小的解，次数低于 \(b\) 时直接用二项式基。对次数 \(n\) 的解按 \(i=n-1,\ldots,0\) 减去相应低次解的整数倍，每个低次系数的绝对值可压到相应最高系数的一半。因此可同时使 \(\max|r_i|\le\exp(\tfrac12 d\log b+O(n))\)。输出的二项式系数还只需再乘 \(W(2)2^n\)，由生成函数取绝对值和可知。
