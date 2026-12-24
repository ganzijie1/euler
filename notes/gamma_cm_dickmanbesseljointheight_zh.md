# 两尺度贝塞尔截断的共同高度下界

固定 \(C\ge1\)，取正整数 \(m=\min(m_1,m_2)\)，其中 \(m_i\le Cm,\ 1\le x\le Cm^2\)。记 \(r_n=S_n/I_n\)。若整数 \(u,v,w\) 不全为零，且
\[
 u+v r_{m_1}(x)+w r_{m_2}(4x)=0,
\]
则一致有
\[
 \log\max(|u|,|v|,|w|)\ge(1/6-o(1))m\log m .
\]
下文采用[两尺度独立性](gamma_cm_dickmanbesseltensor_zh.md)与[幂零留数引理](gamma_cm_dickmanbesselrank_zh.md)。

## 一组消失到高阶的整数行

写 \(r=12,\ N=\lfloor m/r\rfloor,\ K=rN-\lfloor\epsilon N\rfloor\)，其中 \(0<\epsilon<1/2\) 固定。选非零整系数行
\[
 P(z)=\sum_{i=0}^N b_i (N!/i!)^2 z^i
\]
使 \(PY\) 消失至至少 K 阶，且所有整数行 \(b_i\) 的元素至多 \(e^{O_\epsilon(N)}\)。事实上 Y 第 j 项系数乘 \((j!)^2\) 后是两个归一化贝塞尔系数的卷积，因子为二项式系数的平方。因此其绝对值至多指数增长，到 K 阶的公共分母整除 \(4\operatorname{lcm}(1,\ldots,K)^2\)。每个消失条件乘以 \((j!/N!)^2\) 后亦只引入二项式系数平方。清分母后为 K 条系数至多 \(e^{O(N)}\) 的齐次整数方程，未知数比方程多至少 \(\epsilon N\) 个，整数盒抽屉原理即得。

按秩引理，在 x 处前 \(r+\lfloor\epsilon N\rfloor+\binom r2\) 行 \(\nabla^jP\) 满秩。将每行乘 \(2^j\) 清分母，记为 \(P_j\)。以 \(\rho=N^2\) 定义系数加权绝对值和范数，初始行范数至多 \((N!)^2 e^{O_\epsilon(N)}\)。因 A 一次，每次作用 \(2\nabla\) 至多乘 \(O(N^2)\)，故所有这些行范数共同上界 B 满足
\[
 \log B\le(2+2\epsilon)N\log N+O_\epsilon(N).
\]
它们与 Y 的乘积仍均至少消失 K 阶。

## 取值与整除

在构造 Y 的两个尺度中分别把 I、S 截到 \(m_1,m_2\) 阶，导数亦用截断多项式的导数，得到 \(\widetilde Y\)。它的首坐标为 \(I_{m_1}(z)I_{m_2}(4z)\)。选常整数行 L，在三组的首坐标分别取 \(u,v,w\)，其余为零。则 \(L\widetilde Y(x)=0\)。补上 \(r-1\) 行 \(P_j(x)\) 构成非零整数行列式 J。

将第一列换为矩阵乘 \(\widetilde Y(x)\)，得 \(\widetilde Y_1(x)J\)。各 \(P_j\widetilde Y\) 在零点仍至少消失 K 阶。取
\[
 D=4(m_1!m_2!)^2\operatorname{lcm}(1,\ldots,\max m_i)^2,
\]
则 \(x^K\mid D\widetilde Y_1(x)J\)。对 \(p\mid x\) 满足 \(v_p(x)\ge2/(p-1)\) 的素数，首坐标是 p 进单位。由[单尺度的有限处估计](gamma_cm_dickmanbesselfinite_zh.md)，
\[
 \log|J|\ge K\log x-o_C(m\log m).
\]

在实端，\(\widetilde Y\) 的上述加权范数至多 \(e^{O_C(N)}\)，由阶乘分母直接求和可知。因 \(x/\rho\) 有界，所有多项式次数 \(O_C(N)\)，故
\[
 |P_j(x)|\le B e^{O_C(N)},\qquad
 |P_j(x)\widetilde Y(x)|\le B e^{O_C(N)}(x/\rho)^K .
\]
按新列展开，利用 \(\widetilde Y_1(x)\ge1\)，得到
\[
 |J|\le \|L\|_\infty B^{r-1} e^{O_C(N)}(x/\rho)^K .
\]
比较上下界得
\[
 \log\|L\|_\infty\ge (2-2r\epsilon)N\log N-o_{C,\epsilon}(m\log m).
\]
先取下极限再令 \(\epsilon\downarrow0\) 即证。
