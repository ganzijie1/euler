# 消去伸缩对数且保留欧拉常数的最小整数倍

固定素数 \(p\)，取 \(j,m\ge1\)。在 \(p^j,\ldots,p^{j+m+1}\) 上构造整数权重，同时消去伸缩对数和前 \(m\) 个倒数偶次矩。设
\[
 F(X)=\prod_{i=1}^m(p^{2i}X-1),\quad
 c=j+\frac{F'(1)}{F(1)},\qquad D=\operatorname{den} c .
\]
则最小正质量为 \(b=DF(1)\)，达到该值的多项式是
\[
 W(X)=D F(X)(1+c-cX).
\]
事实上，矩条件要求 \(F\) 整除权重多项式，由 Gauss 引理商为整系数。对数条件为 \(jW(1)+W'(1)=0\)，所以商在 1 的导数等于其函数值乘 \(-c\)。这证明最小性。即使允许更多后续节点，该整除条件仍成立。

## 实际误差

写 \(A=\sum_{r=0}^{m+1}[X^r]W\cdot h_{p^{j+r}}\)，\(h_n=H_n-1/(2n)\)，令 \(j=m\)。则
\[
 0<b\gamma-A,\qquad
 \log(b\gamma-A)=-2m^2\log p+\log D+2m\log m+O_p(m)
\]
对充分大的 \(m\) 成立。由[核乘积](gamma_bt_binetpowerfilter_zh.md)，设
\[
 U(t)=\prod_{i=1}^m(1-p^{-2i})
 \frac{(t/p^j)^{2m+2}}{\prod_{i=0}^m(1+p^{-2i}(t/p^j)^2)} .
\]
则 \(b\gamma-A=D\int ((1+c)U(t)-cU(t/p))\,d\rho\)。上界由略去分母的矩积分得到。下界由变量替换 \(t=pu\) 后 \(p\rho(pu)\le\rho(u)/p\) 得到，其中 \(\rho\) 表示密度。因此至少为 \(D\int U\,d\rho\)，在 \(m\le t\le m+1\) 上积分即得。正性对所有 \(j,m\ge1\) 均成立。

## 清除对数导数的成本

有
\[
 \log D=(6/\pi^2)m^2\log p+O_p(m\log(2m)).
\]
令 \(z=p^2,\ L=\operatorname{lcm}_{1\le i\le m}(z^i-1)\)。由 \(c=j+m+\sum_i1/(z^i-1)\)，可知 \(D\mid L\)。分圆分解给出 \(L\mid\prod_{i\le m}\Phi_i(z)\)。由 Möbius 反演，
\(\log\Phi_i(z)=\varphi(i)\log z+O_z(1)\)，误差来自 \(\sum_{d\ge1}|\log(1-z^{-d})|<\infty\)。又由 \(\varphi(n)=n\sum_{d\mid n}\mu(d)/d\) 求和得 \(\sum_{i\le m}\varphi(i)=3m^2/\pi^2+O(m\log m)\)。

为证下界，对奇素数 \(\ell\nmid z\)，记 \(r\) 为 \(z\) 模 \(\ell\) 的阶。由提升指数，\(\ell\) 仅出现在指标 \(r\) 与 \(r\ell^a\ (a\ge1)\)，后者的赋值均为 1。这由对 \(v_\ell(z^{rk}-1)=v_\ell(z^r-1)+v_\ell(k)\) 作因子反演得到。对 \(\ell=2\) 且 \(z\) 奇，\(z\equiv1\bmod8\)，同样公式取 \(r=1\) 适用。额外指标 \(r\ell^a\) 对每个 \(\ell\le m\) 贡献至多 \(\log m\)，总计 \(O(m\log m)\)。

在指标 \(r\) 处记赋值 \(e=v_\ell(z^r-1)\)。所有 \(r\le\sqrt m\) 的分圆因子总对数为 \(O_z(m)\)。其余令 \(t=\lfloor m/r\rfloor\le\sqrt m\)。因 \(\ell>r>\sqrt m\)，对 \(1\le k\le t\) 有 \(k<\ell\)，二项展开得
\[
 (z^r-1)c\equiv H_t\pmod{\ell^e}.
\]
故该素数的损失至多 \(v_\ell(H_t)\log\ell\)。按 \(t\) 分组求和，至多 \(\sum_{t\le\sqrt m}\log|\operatorname{num}H_t|=O(m\log m)\)，用分母整除 \(t!\) 即可。这证明主项。

## 固定最大节点时的选择

写 \(K=j+m+1,\ \lambda=6/\pi^2\)。上述积分证明对 \(j\) 与 \(m\) 成固定正比例时同样适用，下界中的分母乘积在 \(m\le t\le m+1\) 上一致趋于 1。于是
\[
 \log(b\gamma-A)=((2+\lambda)m^2-2Km)\log p+O_p(K\log K).
\]
取最接近 \(K/(2+\lambda)\) 的整数 \(m\) 时，主项为 \(-K^2(\log p)/(2+\lambda)\)。若目标只关心归一化误差，则直接由积分除以 \(DF(1)\) 得 \(\log|\gamma-A/b|=-(2jm+m^2)\log p+O_p(K\log K)\)。

## 输出分母的代价

令 \(N=p^{2m+1}\)，有 \(\log\operatorname{den}A\sim N\)。为证下界，固定正整数 \(s\)，考察 \((N/(s+1),N/s]\) 中的素数 \(\ell\)。对充分大 \(m\)，\(\ell^2>N\)，且 \(\ell\ne2,p\)。于是 \(\ell A\) 模 \(\ell\) 等于
\[
 B_s=\sum_{r=0}^{m+1}[X^{m+1-r}]W\, H_{\lfloor s/p^r\rfloor},
\]
其中 \(H_0=0\)。除以 \(W\) 的最高次系数后，逆序权重的生成式为
\((1-(1+1/c)X)\prod_{i=1}^m(1-p^{-2i}X)\)。
对固定 \(s\)，令 \(m\to\infty\)，其作用于调和数的极限是将 \(\prod_{i\ge1}(1-p^{-2i}X)\) 的系数依次乘以
\(H_{\lfloor s/p^r\rfloor}-H_{\lfloor s/p^{r+1}\rfloor}\) 再求和。首项至少 \(1-1/p\)，因为至少有 \(s(1-1/p)\) 项且每项至少 \(1/s\)。每个差至多 \(p-1\)，由写成 \(H_{pk+a}-H_k,\ 0\le a<p\) 得出。其余系数绝对值和至多 \(e^{1/(p^2-1)}-1\)，乘 \(p-1\) 后严格小于 \(1-1/p\)。故 \(B_s\ne0\) 对充分大 \(m\) 成立。

因 \(\log|\operatorname{num} B_s|=O_{p,s}(m^2)\)，该区间能约掉的素数总对数为 \(O_{p,s}(m^2)\)。取 \(1\le s\le R\) 并用素数定理，得分母对数下极限除以 \(N\) 至少为 \(1-1/(R+1)\)。令 \(R\to\infty\)，上界由分母整除 \(2\operatorname{lcm}(1,\ldots,N)\) 得到。

故此构造保留了 \(\gamma\)，且 \(b\gamma-A\) 严格为正并趋零，但乘以 \(A\) 的实际分母后趋于无穷。计算出的对数导数成本仅是多项式取整的成本。

[检验程序](verify_gamma_bt_binetpowerproject.py)对 24 组参数用整数检验矩条件、对数条件和系数互素性，用 Arb 检验正性。最大节点小于十万的 13 组还直接计算调和数及既约分母，并以另一种公式交叉比较区间。
