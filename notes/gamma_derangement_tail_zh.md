# 乘上低阶阶乘平方后仍保留的分母

取[错排展开](gamma_derangement_den_zh.md)的 \(d_n=\operatorname{den}(X_n/D_n)\)，固定 \(0\le c<1,\ j=\lfloor cn\rfloor\)。则
\[
 \log\frac{d_n}{\gcd(d_n,(j!)^2)}
 \ \ge\ \left(\frac23(1-c)-o(1)\right)n\log n .
\]

## 转换为随下标变化的两个函数值

令 \(x=-X_n/D_n,\ y=-Y_n/D_n,\ S=\sum_{i=0}^{2n}(-1)^ii!,\ L=\operatorname{lcm}(1,\ldots,n+1)\)。由[分母联动](gamma_derangement_uniform_zh.md)知 \(L(y-Sx)\in\mathbb Z\)。对 \(l=j,j+1\)，
\[
 z_l=Q_l y-P_l x-p_l
\]
的分母整除 \(b=Ld_n/\gcd(d_n,(j!)^2)\)，因为 \(Q_lS-P_l\) 是 \((l!)^2\) 的倍数。由 \(Q_l\operatorname{Ein}(1)-P_l/e-p_l=T_l\) 及截断误差，
\[
 |z_l-T_l|\le\exp(-(1-c)n\log n+O(n)).
\]
这里 \(T_l\) 是[紧区间修正](gamma_gompertz_gamma_spectrum_zh.md)。

令 \(a=j+1,\ \theta=z\,d/dz\)，定义
\[
 F(z)=\sum_{r\ge1}\frac{(-1)^{r-1}(r-1)!(a!)^2}{((a+r)!)^2}z^r .
\]
则 \(F(1)=T_a,\ \theta F(1)=1-a^2T_{a-1}\)，且 \((\theta+a)^2F=z-z\theta F\)。故 \(V=(1,F,\theta F)^t\) 在 1 处有公分母 \(b\) 的同时逼近，误差至多 \(n^{-(1-c)n+o(n)}\)。

## 辅助多项式

固定小量 \(\eta>0\)，取 \(m=\lfloor(1-c)n/3\rfloor,\ H=\lfloor(3-\eta)m\rfloor\)。用抽屉原理找非零行 \(P=\sum_{i=0}^m u_i z^i/i!\)，\(u_i\in\mathbb Z^3\)，令 \(PV=O(z^H)\)。因
\[
 r!\,[z^r]F=\frac{(-1)^{r-1}}{r\binom{a+r}{r}^2},
\]
乘各阶的阶乘及 \(\operatorname{lcm}(1,\ldots,a+H)^3\) 后，方程系数为 \(\exp(O(n))\) 以内的整数。此处每个素数幂在二项式的赋值和中至多贡献 1。故可取 \(u_i\) 高度 \(\exp(O_{c,\eta}(n))\)。

写 \(\theta V=MV\)，令 \(P^{[0]}=P,\ P^{[l+1]}=\theta P^{[l]}+P^{[l]}M\)。前三行的行列式非零。具体证明如下。齐次标量方程有解
\[
 H_0=z^{-a}L_a(-z),
\]
其中 \(A=L_a(-z)\) 来自 Laguerre 多项式。另一个解在零点有非零对数项，可由降阶积分得到。行 \(P=(P_0,P_1,P_2)\) 对齐次解的作用为 \(P_1H_0+P_2\theta H_0\)。此 Laurent 多项式最高次数至多 \(m\)，且非零。

为证非零，若它为零，由 \(A\) 与 \(\theta A\) 互素，得 \(P_2=RA,\ P_1=R(aA-\theta A)\)，其中 \(R\ne0,\ \deg R\le m-a\)。置 \(Z=H_0\theta F-F\theta H_0\)，由方程可得
\[
 z^{2a}Z=e^{-z}\int_0^z e^t t^a A(t)\,dt=C(z)-C(0)e^{-z},
\]
其中 \(C'+C=z^a A\)，\(C\) 为次数 \(2a\) 的多项式。又 \(C(0)=\int_{-\infty}^0 e^t t^a A(t)dt=a!\)，最后一步由 Rodrigues 公式分部积分。故
\[
 z^a PV=z^aP_0+RC-C(0)Re^{-z}.
\]
右边是次数至多 \(m+a\) 的多项式加上次数至多 \(m-a\) 的非零多项式乘 \(e^{-z}\)。由常系数微分算子 \(\partial_z^{m+a+1}(\partial_z+1)^{m-a+1}\) 消去，故零点阶数至多 \(2m+1\)，这与 \(H+a>2m+1\) 矛盾。

此外 \(PV\) 不恒零。否则 \(F\) 有一阶有理非齐次关系，或为有理函数。后者因 \(F\) 是非多项式整函数而排除。前者写成 \(\theta F=AF+B\)，代入二阶方程后，由非有理性，\(A\) 满足齐次方程的 Riccati 方程。相应一维解空间在绕零点后保持，因此必为唯一的单值特征线 \(H_0\)，即 \(A=\theta H_0/H_0\)。这与 \(P_1H_0+P_2\theta H_0\ne0\) 矛盾。于是 \(PV\)、上述 Laurent 多项式与含对数解的作用值线性无关，取 Wronskian 即得断言。

## 取值

前三行的行列式次数至多 \(3m+3\)，在 0 阶数至少 \(H\)，故在 1 的阶数至多 \(\eta m+4\)。由行列式求导公式，\(l\le\eta m+6\) 的 \(P^{[l]}(1)\) 张成三维空间。整数行 \(A_l=m!P^{[l]}(1)\) 满足
\[
 \|A_l\|\le n^{m+2\eta m+o(n)},\qquad
 |A_lV(1)|\le n^{-2m+2\eta m+o(n)} .
\]
每次递推至多损失 \(O(n^2)\) 的系数因子，而函数值用 \(\theta^l(PV)\) 的尾和估计，只需 \(O(n)^l\)，见[阶乘尾项估计](gamma_ein_factorial_tail_zh.md)。

至少一行与整数列 \(b(1,z_a,1-a^2z_{a-1})^t\) 内积非零。因此
\[
 1\le b\big(n^{-2m+2\eta m+o(n)}+
 n^{m+2\eta m-(1-c)n+o(n)}\big).
\]
令 \(\eta\) 趋零，扣除 \(\log L=O(n)\) 即得结论。
