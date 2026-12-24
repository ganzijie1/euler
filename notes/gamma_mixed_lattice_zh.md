# 正交以后有理部分的精确步长

沿用[混合除法](gamma_mixed_division_zh.md)。固定 \(s\ge0,\ n\ge s+2\)，取 \(Q\in\mathbb Z[x]\) 次数至多 \(n\)，满足 \(Q(0)=Q(1)=0\)，且 \(P=Q'-Q\) 与次数小于 \(s\) 的所有多项式在 \([0,1]\) 正交。则所有可能的值恰为
\[
 \left\{\int_0^1 P(x)G(1-x)\,dx\right\}
 =\frac1{\operatorname{lcm}(s+1,s+2,\ldots,n)}\mathbb Z.
\]
所以对固定 \(Q(1)\) 若存在一个特解，则所有结果恰为以此为步长的陪集。

## 排除额外分母

记 \(Q=(1-x)R\)，其中 \(R\in x\mathbb Z[x]\) 次数至多 \(n-1\)。分部积分并归纳可见 \(P\) 的正交条件等价于 \(Q\) 的同阶正交条件。等价地
\[
 \int_0^1 R(x)x^i\,dx=C\qquad(0\le i\le s).
\]
目标积分为 \(-C\)。对素数 \(p\)，取 \(M=p^{1+v_p(\operatorname{lcm}(s+1,\dots,n))}\)。区间 \([s+1,n]\) 内无 \(M\) 的倍数，因此 \(d=\lfloor s/M\rfloor=\lfloor n/M\rfloor\)。

取移位 Legendre 多项式 \(L_d(y)=(d!)^{-1}(d/dy)^d(y^d(y-1)^d)\)，它有整数系数且 \(L_d(1)=1\)。因 \(Md\le s\)，
\[
 C=\int_0^1 R(x)L_d(x^M)\,dx .
\]
对 \(R\) 中的 \(x^{j-1}\) 若 \(M\mid j\)，令 \(j=kM\)，则贡献的积分为
\(M^{-1}\int_0^1 y^{k-1}L_d(y)\,dy=0\)，因为 \(1\le k\le d\)。其余项积分的分母为 \(j+iM\)，均不被 \(M\) 整除。该素数的分母上界得证。

## 实现每个允许的分母

对 \(s\le r\le n-2\) 取
\[
 Q_r(x)=\frac1{(r+1)!}\left(\frac d{dx}\right)^r[x^{r+1}(1-x)^{r+1}].
\]
按 Leibniz 规则，其带符号项 \(x^{r+1-k}(1-x)^{k+1}\) 的系数绝对值为
\[
 \frac{\binom{r+1}k\binom{r+1}{k+1}}{r+1}
 =\binom rk^2-\binom r{k-1}\binom r{k+1}.
\]
故系数整。两端消失，且分部积分 \(r\) 次给出所需正交性。再用同样做法求得
\[
 \int_0^1 Q_r(x)/(1-x)\,dx
 =\frac{(-1)^r}{r+1}\int_0^1 x^{r+1}\,dx
 =\frac{(-1)^r}{(r+1)(r+2)}.
\]
相邻整数互素，各分母的最小公倍数恰为 \(\operatorname{lcm}(s+1,\ldots,n)\)。用整数线性组合即可达到全部允许步长。

## 任意指定的 \(\gamma\) 系数

记 \(L=\operatorname{lcm}(s+1,\ldots,n)\)。若改成 \(Q(0)=0,\ Q(1)=b\in\mathbb Z\)，保持同样的次数和正交条件，则可取的积分恰好为
\[
 \boxed{\displaystyle b(2H_n-\gamma)+\frac1L\mathbb Z.}
\]

**存在性**　定义整数 \(d_0=1,\ d_j=1-jd_{j-1}\)。分部积分给出所需条件为
\(\int_0^1 Q(x)x^j\,dx=bd_j\) 对 \(0\le j<s\)。设 \(\mathcal D(x^j)=d_j\) 并线性延拓。利用 \(\int L_i L_j=\mathbf1_{i=j}/(2i+1)\)，
\[
 Q_*(x)=b\sum_{j=0}^{s-1}(2j+1)\mathcal D(L_j)L_j(x)
\]
是满足矩条件的整系数多项式。用 \(L_s,L_{s+1}\) 的线性组合调整端点。两多项式在 1 处取值均为 1，在 0 处取值互为相反数，且模 2 均恒等于 1，因为 \(L_j\) 的正次项系数含 \(\binom{2k}k,\ k\ge1\)。故半和、半差均为整系数多项式，可独立调整两个整数端值。
**陪集位置**　改记 \(R=(b-Q)/(1-x)\)，\(C=\int_0^1 R(x)\,dx\)。所求积分为 \(C-b\gamma\)，且
\[
 \int_0^1 x^i R(x)\,dx=C+b\sum_{j<i}d_j-b H_i\qquad(0\le i\le s).
\]
仍用 \(M,d\) 及 \(L_d(y)=\sum c_k y^k\)。记 \(a=v_p(L)\)。同样的消元表明 \(\int_0^1 R(x)L_d(x^M)\,dx\in p^{-a}\mathbb Z_p\)，因为常数单项式也符合分母条件。因此模 \(p^{-a}\mathbb Z_p\) 有
\[
 C\equiv b\sum c_k H_{kM}
 \equiv\frac bM\sum c_k H_k
 =\frac{2b}M H_d\equiv2b H_n.
\]
中间恒等式来自 \(\sum c_k H_k=\int_0^1(1-L_d(x))/(1-x)\,dx=2H_d\)。例如用移位 Legendre 三项递推，积分记为 \(J_d\)，则 \((d+1)(J_{d+1}-J_d)=d(J_d-J_{d-1})\)，因 \(d\ge1\) 时 \(\int L_d=0\)，且 \(J_0=0,J_1=2\)。各素数合并即得所述陪集。

最后 \(H_n-H_s\in L^{-1}\mathbb Z\)，所以式中 \(2H_n\) 也可以换成 \(2H_s\)。

