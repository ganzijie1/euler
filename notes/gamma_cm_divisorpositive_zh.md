# 正的除数对偶与有理消元

采用[除数取样](gamma_cm_divisorframe_zh.md)记号。取整数 \(L\) 充分大，\(M=10L\)，令 \(B=2^k\in[A L^2,2A L^2)\)，其中 \(A\) 为足够大的绝对常数。写 \(C=1/\mathrm B(2L,M+1)\)，
\[
 f_T(x)=\frac C{T}(x/T)^{2L-1}(1-x/T)^M\mathbf1_{0<x<T},
 \qquad f=(k+1)f_B-k f_{2B}.
\]
于是 \(\int f=1,\ \int f\log x=H_{2L-1}-H_{2L+M}\)。令 \(g=\mathcal V f\)。下面证明，对所有 \(y\ge1\)，
\[
 e^{-C_1 L}y^{-2L}\le g(y)\le e^{C_1 L}y^{-2L}.
\]

## 留数符号

单尺度 \(g_T=\mathcal V f_T\) 的逆 Mellin 被积函数为
\[
 C(Ty)^{-s} w(s)^2 \frac{M!}{\prod_{j=0}^M(2L+j-s)}.
\]
将积分线右移到 \(\sigma=3L+1/2\)，取各极点留数的负值。在 \(s=2L+j\) 的贡献为
\[
 C(Ty)^{-2L-j}(-1)^j\binom Mj w(2L+j)^2,\quad 0\le j\le L.
\]
奇数 \(j\) 消失，偶数项均正。记这些项之和为 \(P_T\)，首项为 \(b_T\)。

新积分线的积分绝对值除以 \(b_T\) 至多
\[
 e^{C_2 L}\left(\frac{L^2}{Ty}\right)^{L+1/2}.
\]
详细地，令 \(s=\sigma+i v,\ u=1+|v|/L\)。用 \(w(1/2+iv)\) 模为 1 及 Gamma 递推（此处正弦与余弦模相同），有
\[
 |w(s)|^2/w(2L)^2\le e^{O(L)} L^{2L+1}u^{6L}.
\]
分母乘积在 \(v=0\) 时为两列连续半整数之积，其与 \(M!\) 的比值在 \(e^{\pm O(L)}\) 内。当 \(|v|\ge L\) 时每项至少为 \(|v|\)，故分式至多 \(e^{O(L)} u^{-M-1}\)，小于 \(L\) 时也成立。积分后仅增加多项式因子。于是固定充分大的 \(A\) 可使余项至多 \(b_T/4\)。并且 \(P_{2B}\le2^{-2L}P_B\)，而 \(P_B/b_B\le e^{O(L)}\)，由阶乘比直接估计。由 Stirling 公式 \(b_B=y^{-2L} e^{O_A(L)}\)（对数误差双侧），即得所需界。

## 有理矩

取 \(m=\lfloor(L-1)/2\rfloor\)，\(X_n=(2\pi)^4 n^2\)，记
\[
 \mu_j=\sum_{n\ge1}d(n) X_n^j g(n),\qquad 0\le j\le 2m.
\]
由 \(4m\le 2L-2\) 及 [Mellin 算子](gamma_cm_divisormoment_zh.md)，有
\[
 \mu_0=A_0-2\gamma,\qquad
 A_0=\sum_{n\ge1}d(n) f(n)-H_{2L-1}+H_{2L+M},
 \qquad
 \mu_j=\sum_{n\ge1}d(n)D_x^{2j}f(n)\quad(j>0).
\]
在 0 处 \(D_x^{2j}f=O(x^{2L-1-2j})\)，故两个主项矩经分部积分后均为零（\(j>0\)）。严格地也可直接用 Mellin 变换，\(\mathcal M(D^{2j}f)(s)=(\prod_{i=1}^{2j}(s-i))^2 F(s-2j)\) 在 \(s=1\) 至少二重零，移线时取 \(\Re s=-1/2\)，原端只需至少一次消失。上边界有足够消失阶，故所有积分绝对收敛。这样 \(A_0,\mu_1,\ldots,\mu_{2m}\) 全为有限有理计算。

令 \(G=(\mu_{i+j})_{1\le i,j\le m},\ b=(\mu_i)_{1\le i\le m}\)。由无限正支撑，\(G\) 正定。定义有理数
\[
 A_L=\frac{A_0-b^tG^{-1}b}{2}.
\]
则严格有
\[
 2(A_L-\gamma)=\min_{\deg Q\le m,\ Q(0)=1}
 \sum_{n\ge1} d(n)g(n)Q(X_n)^2>0 .
\]
取 \(Q(X)=\prod_{j=1}^m(1-X/X_j)\) 得上界
\[
 \frac{e^{C_1L}}{(m!)^4}\sum_{n>m}d(n)n^{4m-2L}
 \le e^{-2L\log L+O(L)} .
\]
因 \(4m-2L\le-2\)，级数由 \(\zeta(2)^2\) 控制。反向在 \(X_1,\ldots,X_{m+1}\) 插值，零点处的基函数绝对值为
\(2((m+1)!)^2/((m+1-j)!(m+1+j)!)\le2\)，故至少一个点有 \(|Q(X_j)|\ge1/(2m+2)\)。用 \(g\) 的下界得到
\[
 \boxed{\log(A_L-\gamma)=-2L\log L+O(L).}
\]
若 \(A_L\) 的最简分母为 \(q_L\)，仍须把 \(q_L(A_L-\gamma)\) 沿某子列压至零，或另作论证。

[精确线性系统与区间检验](verify_gamma_cm_divisorpositive.py)取 \(L=3,5,\ldots,15\)，\(B=2^{\lfloor\log_2(L^2)\rfloor+2}\)。\(L=15,B=512\) 的最简分母有 12998 位二进制数字，实误差约为 \(2^{-159.94}\)。脚本逐次核对正定性和逼近上界递减。这些有限比例由直接运算检查，无须假设已达到渐近证明中所选的充分大常数。
