# 中间阶 Jacobi 整数输出格的指数

在[整数变换](gamma_jacobi_log_zh.md)中限定 \(h\le k\le N-h\)，其中 \(h\ge1,\ N\ge12h\)。记整数 \(w_k\) 在 \(L=0,\ A\in\mathbb Z\) 条件下的 \((S,A)\) 像为 \(\Pi\)。则
\[
 \log[\mathbb Z^2:\Pi]\le 2\log\binom N{8h+1}+O(h).
\]
特别是 \(h=o(N)\) 时该对数为 \(o(N)\)。同时可取 \(M\mathbb Z^2\subset\Pi\)，其中 \(\log M\le\log\binom N{8h+1}+O(h)\)。下文的原像未达到无理性证明所需的实误差。

## 从短支撑转入中间阶

取作用于 \(g(s)\) 的整数线性式 \(C=\sum c_{s-1}g(s)\)，支撑在 \(h+1\le s\le 8h+2\)，要求消去完全加性函数和 \(g(s)=1/(s+i),\ 0\le i<h\)。乘
\[
 D=\operatorname{lcm}_{0\le n\le 8h+1}\binom Nn
\]
后由逆变换给出整数 \(w\)。因为 \(c_0,\ldots,c_{h-1}=0\)，逆变换的 \(r_0,\ldots,r_{h-1}=0\)，所以 \(w_k=0\) 对 \(k>N-h\) 成立。消矩条件等于对应原多项式与 \(1,x,\ldots,x^{h-1}\) 积分为零，由 Rodrigues 公式分部积分，\(P_k\) 与 \(x^i\) 在 \(i<k\) 时正交，在 \(i=k\) 时积分非零。故低于 \(h\) 的阶也消失。写 \(b=8h+1\)，由
\(\binom Nn\binom{N-n}{b-n}=\binom Nb\binom bn\)，知 \(D\mid \binom Nb\operatorname{lcm}(1,\ldots,b+1)\)，最后用 \(\binom bn\mid\operatorname{lcm}(1,\ldots,b+1)\) 的逐层阶乘估计。

## 两个短支撑线性式

取 \(a=2h,\ m=2h,\ F(t)=\binom{2t+m-1}m\)。对数据 \(F(t)(g(2t)-g(t))\) 在 \(a,\ldots,a+m\) 上取插值多项式 \(P_g(t)\)，令 \(U\) 为 \(P_g/F\) 在无穷远的值，\(b_i\) 为在 \(-i\) 处的留数，\(0\le i<h\)。从大到小解 \(b_i=r_{2i}/2-r_i\)，越界下标取零，\(i=0\) 时解 \(r_0=-2b_0\)。取 \(T=2^k\in[2h,4h)\)，定义
\[
 C_1(g)=g(T)-kU-\sum_{i<h}r_i/(T+i).
\]
对完全加性函数，\(P_g/F=g(2)\)。对极点函数，\(F(t)(g(2t)-g(t))\) 已是次数小于 \(m\) 的多项式，故 \(r_i\) 正好恢复原函数留数。于是两类函数都消失，\(C_1(1)=1\)。

所有系数公分母对数为 \(O(h)\)。因 \(F\) 在插值点取整数，首项比 \(U\) 的分母整除 \(2^m\)。Lagrange 基在负整数取整数值，而
\[
 1/F'(-i)=(-1)^{2i}(m-2i)\binom m{2i}/2 .
\]
递推再损失至多 \(2^{h+1}\) 的因子，最后除以 \(T+i\) 的代价由 \(\operatorname{lcm}(1,\ldots,5h)\) 控制。

取
\[
 C_2(g)=\sum_{i=0}^{m+1}(-1)^i\binom{m+1}i F(a+i)
 (g(2a+2i)-g(a+i)).
\]
相同的次数判断给出两类消失，\(C_2(1)=0\)。由[Beta 公式](gamma_jacobi_beta_cost_zh.md)，
\[
 C_2(H_{s-1})=\frac1{(m+2)\binom{2a+2m+1}{m+2}}=1/B>0.
\]
两列支撑均符合要求。取 \(D_1\) 清 \(C_1\) 的系数及 \(C_1(H_{s-1})\) 的分母，只须再乘 \(\operatorname{lcm}(1,\ldots,8h+2)\)，故 \(\log D_1=O(h)\)。用 \(D_1(C_1-C_1(H_{s-1})B C_2)\) 和 \(D_1 B C_2\) 得输出 \((D_1,0),(0,D_1)\)。乘 \(D\) 即得 \(M=DD_1\)。

## 整性确有代价

对 \(N-h<p\le N\) 的素数，所有允许阶 \(k<p\)，有 \(pA\equiv S\bmod p\)。故上述每个素数都整除质量。这个限制与上界相容。所构造的第二个方向 \(S=0,\ A=M\)，实误差绝对值恰是 \(M\)。

[精确检验](verify_gamma_jacobi_bandindex.py)对 \(h=1,\ldots,13,\ N=12h\) 的 26 个整数向量检查了素数对数、矩、两个输出及 Jacobi 端点条件。
