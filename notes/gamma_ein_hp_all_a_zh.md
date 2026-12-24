# Bell 多项式逼近中第一坐标的既约分母

沿用 [Hessami Pilehrood 两位作者的推论 2](https://arxiv.org/pdf/1011.3833#page=5)。令 \(a\ge2\) 为固定整数，置
\[
 w_j=\binom nj^a j!,\quad c_j=aH_{n-j}-(a-1)H_j,\quad
 Q(z)=\sum_{j=0}^n w_j z^j,\qquad P(z)=\sum_{j=0}^n w_j c_jz^j .
\]
写 \(P(1)/Q(1)=u_n/b_n\) 为既约分数。以下研究推导给出
\[
 \liminf_{n\to\infty}\frac{\log b_n}{n\log n}\ge\frac1{2a}.
\]
这是[二次幂分母估计](gamma_ein_hp_uniform_zh.md)的扩展。论文对 \(a\ge3\) 的误差上界不能当作误差下界，因此单凭这个分母估计不能判定全部下标的整数线性形式是否趋零。

## 一次项的来源

在[混合矩插值](gamma_ein_mixed_recovery_zh.md)的代数公式中取 \(x=1,s=1,m=n\)。\(\Phi(y)=\Gamma(1+y)\)，
\[
 R_h(i)=1/i!,\qquad R'_h(i)=(h+\gamma-H_i)/i!.
\]
对 \(R_h(y)/\prod_{i=0}^n(y-i)^2\) 求有限极点留数总和，得
\[
 (n!)^2[y^{2n+1}]R_h
 =\sum_{i=0}^n\frac{\binom ni^2}{i!}
       (h+\gamma+2H_{n-i}-3H_i).
\]
换 \(j=n-i\) 后，右边为 \(((h+\gamma)Q(1)-P(1))/n!\)，其中 \(a=3\)。因而使最高项消失的平移恰为逼近误差 \(P(1)/Q(1)-\gamma\)。

## 微分系统及低次独立性

令 \(\theta=z\,d/dz,\ D=\theta^{a-1}-z(n-\theta)^a\)，\(D'\) 表示对右边的形式变量 \(\theta\) 求导，保持 \(z\) 在左。逐项比较得到
\[
 DQ=0,\qquad DP=\mathbf1_{a=2}-D'Q.
\]
这来自 \(j^{a-1}w_j=(n-j+1)^aw_{j-1}\) 以及 \(c_j-c_{j-1}=-a/(n-j+1)-(a-1)/j\)。在 \(j=n+1\) 处，\(a\ge2\) 保证边界项为零。

取 \(Y=(1,(\theta^l Q)_{l<a},(\theta^l P)_{l<a})^t\)，维数 \(d=2a+1\)。于是 \(\partial Y=MY,\ \partial=z\theta\)，其中 \(M\) 为次数至多一、系数 \(O_a(n^a)\) 的整数多项式矩阵。

若 \(n>2am+2a+1\)，次数至多 \(m\) 的非零行 \(p\) 不能使 \(pY=0\)。取 \(N=n+m\)，用
\[
 R_i(t)=(n!/N!)^a (t)_{\underline i}^{a-1}\prod_{l=i+1}^m(n-t+l)^a
\]
作移位归一化，下降阶乘用下划线表示。对 \(m<j\le N,\ j-i\le n\)，有 \(w_{n,j-i}=w_{N,j}R_i(j)\) 与 \(c_{n,j-i}=c_{N,j}+R'_i(j)/R_i(j)\)。越界时 \(R_i,R_i'\) 同时为零。故恒等关系会给出
\[
 A(j)+c_{N,j}B(j)=0,\qquad
 A=\sum (u_i R_i+v_i R_i'),\quad B=\sum v_iR_i,
\]
其中 \(u_i,v_i\) 为次数小于 \(a\) 的多项式，对应两组导数。\(A,B\) 次数至多 \(am+a-1\)。若 \(B\ne0\)，则 \(-A/B\) 的一阶差分等于 \(-a/(N-t)-(a-1)/(t+1)\)，因为清分母后次数至多 \(2am+2a\)，且相邻节点给出 \(n-1\) 个零点。右边在无穷远的 \(1/t\) 系数为 1，矛盾。故 \(B=A=0\)。在最大非零下标 \(i\) 的点 \(t=n+i\)，较小下标的 \(R_l\) 都有至少 \(a\) 重零点，而 \(R_i\ne0\)，先排除全部 \(v_i\)，再排除 \(u_i\)。最后常数列系数也为零。
## 不规则奇点

先对 \(Df=0\) 构造 \(a\) 个形式解。写 \(F=(f,\theta f,\ldots,\theta^{a-1}f)^t\)，则
\[
 z\theta F=(A_0+zA_1)F,\qquad
 A_0=\mathrm{diag}(0,\ldots,0,\sigma),\quad
 \sigma=(-1)^a,\quad (A_1)_{aa}=an.
\]
对前 \(a-1\) 个解取
\[
 z^t\sum_{j\ge0}b_j(t)z^j,\quad b_0=1,\quad
 b_j(t)=\frac{(n-j+1-t)^a}{(j+t)^{a-1}}b_{j-1}(t)
\]
在 \(t=0\) 的 \(0,\ldots,a-2\) 阶除幂导数。代入 \(D\) 得 \(t^{a-1}z^t\)，所以这些导数均给出齐次解。在 \(z^0\) 级别，前 \(a-1\) 行是对 \((\log z)^j/j!\) 的逐次求导，构成对角线为 1 的上三角块，最后一行为零。

最后一个解列取 \(F=E_*V\)，其中
\(E_*=z^{an}\exp(-\sigma/z)\)，\(V=\sum v_jz^j,\ v_0=e_a\)。递推式
\[
 (\sigma I-A_0)v_j=(A_1-(an+j-1)I)v_{j-1}\quad(j\ge1)
\]
在 \(j=1\) 自动满足最后一行。此后每一步最后一行用非零系数 \(-(j-1)\) 决定 \(v_{j-1}\) 的末项，前面各行给出 \(v_j\) 的前 \(a-1\) 项。故该形式解存在，且剥离 \(E_*\) 后与前述列在原点构成行列式为 1 的矩阵。

把 \(Y\) 作为全系统基本矩阵的第一列，再对每个齐次解 \(f\) 使用两列
\[
 (0,F,-(\theta^l(f\log z))_{l<a})^t,\quad (0,0,F)^t
\]
（按块拼接）。因为 \(D(f\log z)=D'f\)，这两列确实解全系统。两条不规则列分别剥离 \(E_*\) 后，所得矩阵 \(W_0\) 与其逆的元素均在 \(\mathbb C(\log z)[[z]]\)。

令 \(p_0=p,\ p_{j+1}=\partial p_j+p_jM\)。若微分轨道秩为 \(r\)，则前 \(r\) 行构成满行秩矩阵 \(C\)。乘原基本矩阵后，所有非零极大子式满足同一个一阶标量方程。因此其中 \(E_*\) 的次数相同，否则两个 Laurent 级数的对数 \(\theta\) 导数之差含有非零 \(1/z\) 项。剥离后各非零子式只差复常数，见[二次幂情况](gamma_ein_hp_uniform_zh.md)。第一列非零，可扩充成非零子式。该列各项至少消失到 \(\operatorname{ord}_0(pY)\) 阶。由子式乘法公式乘回 \(W_0^{-1}\) 得
\[
 \operatorname{ord}_0(pY)\le rm+r(r-1)/2.
\]
## 整除与高度

固定 \(0<\lambda<1/(2a)\)，取 \(m=\lfloor\lambda n\rfloor\)，固定小的 \(\delta>0\)，取 \(L=\lfloor(d-\delta)m\rfloor\)。找非零行 \(p=\sum_{i=0}^m i!\,b_i z^i\)，使 \(pY\) 前 \(L\) 项为零。对第 \(k\) 项除以 \(k!\) 再乘 \(D_*^2\)，其中 \(D_*=\operatorname{lcm}(1,\ldots,n+m+1)\)。系数矩阵为整数，因为分母只涉及 \(\binom ki\) 与调和数。矩阵元为 \(e^{O_a(n)}\) 以内，未知量富余至少 \(\delta m\)，故有整数解满足 \(\max|b_i|\le e^{O_{a,\lambda,\delta}(n)}\)。

前面的独立性和消失阶界保证该行轨道秩为 \(d\)。前 \(d\) 行的行列式次数至多 \(dm+d(d-1)/2\)，用 \(Y\) 替换常数列知在零点至少消失 \(L\) 阶。因此在 1 处消失至多 \(\delta m+O_a(1)\) 阶。行列式求导给 \(j\le\delta m+O_a(1)\) 的递推行在 1 张成全空间。每行高度至多 \(m!\exp(O(n)) n^{aj}\)，且
\[
 D_*^2 p_j(1)Y(1)\in L!\mathbb Z
\]
因为 \(D_*^2 pY\) 每项的系数均被该项次数的阶乘整除，非零项次数至少为 \(L\)，再施行 \(\partial\) 保持 \(L!\) 整除。

取任意 \(BY(1)=0\) 的非零整数行，补入 \(d-1\) 个上述行组成非零整数行列式。用 \(Y(1)\) 换入第一列后展开，得
\[
 \log L!-O(n)\le
 \log\|B\|_\infty+(d-1)\log(m!)+a(d-1)\delta m\log n+O(n).
\]
于是最小关系高度的对数除以 \(n\log n\) 的下极限至少为 \(1/(2a)\)。反方向将 \(Y(1)\) 乘 \(D_*\) 后为 \(n!e^{O_a(n)}\) 以内的整数向量，抽屉原理给匹配上界。最后在 \(Q,P\) 位置分别放 \(-u_n,b_n\)，由 \(|u_n|\le(2a-1)H_n b_n\) 即得既约分母下界。



