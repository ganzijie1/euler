# 任意阶 Binet–Padé 修正在奇素数处的主项

沿用[稀疏矩替换](gamma_pade_legendre_zh.md)。令 \(p\) 为任意奇素数，\(d=(p-1)/2,\ r=Ld+a,\ 0\le a<d\)。取原矩 \(U\) 的 \(r\) 阶正交多项式 \(Q\)，将其缩放到系数在 \(\mathbb Z_p\) 中且至少一个为单位。对任意正整数 \(N\) 有
\[
 Q(-N^2)\left(F(N)-\epsilon_N\frac{2H_L}{p}\right)\in\mathbb Z_p,
 \qquad \epsilon_N=\begin{cases}1&p\nmid N,\\-1&p\mid N.\end{cases}
\]
又有
\[
 Q(t)\equiv A(t)R_L((-1)^d t^d)\pmod p,\qquad
 0\ne A\in\mathbb F_p[t],\quad\deg A\le\min(a,d-1-a).
\]
这里 \(R_L\) 是常数项为 1 的移位 Legendre 多项式。特别在 \(a=0,d-1\) 时，可以直接去掉公式中的 \(Q(-N^2)\)。这推广了[旧推导](gamma_pade_binet.md#all-blocks-below-the-second-p-adic-pole)的 \(2L+1<p\) 情形。

## 多项式的模 p 分解

记 \(Y=(-1)^d t^d,\ Q(t)=\sum_{b<d}t^b C_b(Y)\)。对稀疏矩 \(V\) 的线性泛函 \(\mathcal V(t^{i-1})=V_i\)，有 \(\mathcal V(t^{i-1}Q)\in\mathbb Z_p\) 对 \(1\le i\le r\) 成立，因为原矩给出零，且每个矩之差是 \(p\) 进整数。

取 \(i=d-b+jd\)。稀疏矩只留下第 \(b\) 段，故
\[
 \int_0^1 x^j C_b(x)\,dx\in p\mathbb Z_p
 \quad(0\le j<L+\mathbf1_{b\ge d-a}).
\]
这里积分是有理数值的多项式积分。另一方面 \(\deg C_b\le L-\mathbf1_{b>a}\)。把 \(C_b\) 写成移位 Legendre 基，\(R_j\) 的系数恰为
\((2j+1)\int_0^1 C_b(x)R_j(x)\,dx\)。因 \(R_j\) 为整系数，所有上述范围内的系数都属于 \(p\mathbb Z_p\)，即使 \(2j+1\) 被 \(p\) 整除也成立。剩余的最高项系数由在零点取值得知是 \(p\) 进整数。这就证明了分解。

## 两个正交多项式的交叉项

以 \(\mathcal U(t^{i-1})=U_i\) 表示原矩，令 \(T(t)=R_L(Y)\)。因 \(1\le i\le r\) 范围内 \(d\) 的倍数只有 \(d,2d,\ldots,Ld\)，有 \(\mathcal V(t^{i-1}T)=0\)。令 \(z=-N^2\)，\(F_V\) 表示用 \(T,V\) 计算的修正。恒等式
\[
 Q(z)T(z)(F(N)-F_V(N))
 =-(\mathcal U-\mathcal V)\left(\frac{Q(t)T(t)-Q(z)T(z)}{t-z}\right)
\]
由两次使用正交性得到。右侧是 \(p\) 进整数，而 \(T(z)=R_L(N^{p-1})\) 在模 \(p\) 下为 \(1\) 或 \((-1)^L\)，总是单位。
## 高阶时第二类多项式的分母

令 \(R=R_L,\ S(X)=\int_0^1(R(x)-R(X))/(x-X)\,dx\)，则
\(F_V(N)=S(X)/(pR(X))\)，其中 \(X=N^{p-1}\)。由正交性在无穷远展开得
\[
 S(X)/R(X)=-\log(1-1/X)+O(X^{-2L-1}).
\]
因此 \(X(1-X)(S'R-SR')-R^2\) 是在无穷远有界的多项式，在零点取值为 \(-1\)，故
\[
 (S/R)'=\frac{1-R^{-2}}{X(1-X)}.
\]
在零点展开右侧为整系数幂级数。积分时第 \(i\) 项至多损失 \(v_p(i)\)，所以 \(X\in p\mathbb Z_p\) 时 \(S(X)/R(X)\equiv-2H_L\pmod{p\mathbb Z_p}\)。在 \(1+p\mathbb Z_p\) 上用反射给出正号。这证明了主项公式。

## 同一公式在 3 和 5 处

当 \(p=3,5\) 时，所有余数 \(a\) 都是 \(0\) 或 \(d-1\)，没有例外点。故对所有阶数与所有正整数 \(N\)，两次取样 \(F(N)-F(2N)\) 的约分分母都与 15 互素。这不要求 \(N\) 是二次幂。

## 低阶多项式决定例外点

设 \(m=\min(a,d-1-a)\)。若 \(m>0\)，必有 \(p\ge7\)。记 \(\mathcal W=\mathcal U-\mathcal V\)，则模 \(p\) 有
\[
 \mathcal W((Y-1)f)=0,\qquad Y=(-1)^dt^d,\quad f\in\mathbb Z_p[t].
\]
事实上，对偶数 \(b=2j\)，将[幂和证明](gamma_pade_legendre_zh.md)加强一位。归一化幂和的相邻差除以 \(b\) 后，一次项含 \(\sum u^{b-1}\equiv0\bmod p\)，二次项含 \(\sum_{t=0}^{p-1}t^2\equiv0\bmod p\)，三次以上用 \(i-2-v_p(i)\ge1\)。因此若 \(\omega_u\) 是 \(u\) 的 Teichmüller 代表，
\[
 \mathcal W(t^{j-1})\equiv
 (-1)^{j-1}\sum_{u=1}^{p-1}\omega_u^{2j}
 \frac{u/\omega_u-1}{p}\pmod p .
\]
右端在 \(j\) 增加 \(d\) 时只多出 \((-1)^d\)。

取 \(1\le i\le m\)。有 \(\mathcal U(t^{i-1}TQ)=0\)，因 \(Ld+i\le r\)。又 \(\mathcal V(t^{i-1}TQ)=0\)，因为只留下 \(b=d-i>a\) 的段，次数小于 \(L\)。相减并使用 \(R_L(1)^2=1\)，可得
\[
 \mathcal W(t^{i-1} A)=0\bmod p .
\]
因 \(2m<d\)，所用矩都等于对应的 \(U_j\)。故若
\[
 \Delta_m=\det(U_{i+j+1})_{0\le i,j<m}
\]
在模 \(p\) 下非零，则 \(A\) 正是原问题第 \(m\) 阶首一正交多项式的非零倍数，按模 \(p\) 理解。

进一步设 \(z=-N^2\) 是例外点，即 \(A(z)=0\bmod p\)。利用交叉项恒等式，模 \(p\) 有
\[
 Q(z)T(z)(F(N)-\epsilon_N 2H_L/p)
 \equiv-\mathcal W\left(\frac{A(t)-A(z)}{t-z}\right).
\]
这里先将整系数差商约化，再用 \(A(z)=0\) 提出 \(T(t)^2\)，最后利用周期性去掉该因子。若 \(\Delta_m\ne0\bmod p\)，右侧不为零。否则 \(A(t)/(t-z)\) 的零阶矩为零，再利用 \(A\) 的正交性递推得到前 \(m\) 个矩全零，与可逆性矛盾。因此在此条件下有精确等式
\[
 v_p(F(N)-\epsilon_N 2H_L/p)=-v_p(Q(z)).
\]

[精确核验](check_gamma_pade_all_blocks.py)覆盖 \(1\le r\le36\)、13 个奇素数和 \(1\le N\le20\) 的 9360 个取样。420 个例外点全部给出非零的差商余数。此样本不能推断所有 \(\Delta_m\) 均为单位。

