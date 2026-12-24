# Gregory 原函数对称幂的整数格指数

令 \(V(z)=\sum_{k\ge1}g_k z^k/k\)，固定 \(d\ge1\)。在整数多项式向量 \(E_1,\ldots,E_d\) 上要求
\[
 \sum_{j=1}^d E_j(z)V(z)^j\in\mathbb Z[[z]]\pmod{z^{n+1}}.
\]
记可行常数向量 \((E_1(0),\ldots,E_d(0))\) 在 \(\mathbb Z^d\) 中的指数为 \(b_d(n)\)。则
\[
 \log b_d(n)=\frac d{d+1} n\log n+O_d(n).
\]
这里指数是全部常数向量组成的格的余体积。此量与单独指定某个坐标时的最小正值有区别。证明使用[圆环留数](gamma_gregory_movingbranch_zh.md)和三角连接的对称幂。

## 圆环上的行列式

写 \(L=-\log(1-z),\ a=V'=1/z-1/L\)。在多项式变量 Y 上取
\(\nabla=\partial_z+a\partial_Y\)。
给 \(F=\sum_{i=0}^d f_i(z)Y^i\)，定义 \(\mathcal W_d(F)\) 为
\(F,\nabla F,\ldots,\nabla^dF\)
按 \(1,Y,\ldots,Y^d\) 展开的系数行列式。固定素数 p，取 \(\alpha=1-\zeta_p,\ r=p^{-1/(p-1)}\)，在以 \(\alpha\) 为中心半径 \(\rho<r\) 的圆环上记范数为 \(\|\cdot\|\)。若 \(f_d\ne0\)，则
\[
 \|\mathcal W_d(F)\|\ge
 \|f_d\|^{d+1}\rho^{-d(d+1)/2}\prod_{j=1}^d |j|_p^j .
\]
先由 Leibniz 法则提出 \(f_d^{d+1}\)。首一化后最后一列只有首行非零，所以剩下的是 \(\pm\mathcal W_{d-1}(\nabla(F/f_d))\)。新最高系数
\[
 (f_{d-1}/f_d)'+d a
\]
在圆环的 Laurent 负一次项为 \(-d\zeta_p\)，故范数至少 \(|d|_p/\rho\)。归纳给出不等式。可选趋向 r 的半径避开各分母零点，因为所用函数由盘内解析函数作有限次四则运算得到，非零分母在半径 r 的闭盘上只有有限多个零点。

## 余子式构造

取 d 组可行向量，设它们形成的多项式矩阵为 E，常数矩阵行列式非零。取每行组合的 n 次截断组成整数列 U，记
\[
 w_0=\det E,\qquad (w_1,\ldots,w_d)^t=\operatorname{adj}(E)U.
\]
于是 \(w_j=w_0V^j+O(z^{n+1})\)。令
\[
 F=\sum_{j=0}^d\binom dj(-1)^j w_jY^{d-j}.
\]
这是整系数多项式，最高系数 \(w_0\)，且
\(F=w_0(Y-V)^d+O(z^{n+1})\)。因 \(\nabla(Y-V)=0\)，第 i 行等于 \(w_0^{(i)}(Y-V)^d\) 加上 \(O(z^{n+1-i})\)。展开行列式时至少 d 行必须取误差项。故
\[
 \operatorname{ord}_0\mathcal W_d(F)\ge d(n+1)-d(d+1)/2\quad(n\ge d).
\]

## 同时素数下界

令 \(h=z(1-z)L,\ D=d(d+1)/2\)。第 i 行乘 \(h^i\) 后所有系数都在 \(\mathbb Z[z,L]\)，且 L 的次数只依赖 d。这由 \(h a=(1-z)(L-z)\)、\(h'\in\mathbb Z[z,L]\) 及 \(h\partial_z\) 保持该环而得。故 \(R=h^D\mathcal W_d(F)\) 在零点至少消失 \(dn\) 阶，系数的 p 进绝对值至多 \((k+1)^{O_d(1)}\)。对 \(p\le n\) 有
\(\|R\|_r\le (2n)^{O_d(1)}r^{dn}\)。
反向，由 \(\|h\|_{\alpha,\rho}=r\rho\) 和圆环估计，令 \(\rho\uparrow r\) 得
\[
 \|R\|_r\ge r^D|\det E(0)|_p^{d+1}\prod_{j=1}^d |j|_p^j.
\]
取常数向量为格基，再记 \(\beta_p(n)=v_p(b_d(n))\)。于是
\[
 \beta_p(n)\ge\frac{dn}{(d+1)(p-1)}-O_d(1+\log_p(2n)).
\]
当 \(p>n\) 或 \(n<d\) 时扩大常数使其平凡成立。

## 子式上界

记 \(I_p(n)=\sum_{l=1}^n\beta_p(l)\)。由首坐标组投影，这是作用在 dn 个未知量上的截断映射整性指数的 p 赋值。其矩阵取 V 至 \(V^d\) 的 d 个卷积矩阵横拼。第 j 幂的第 l 次系数分母指数至多
\(l/(p-1)+j\log_p n\)，来自乘积分配。k 阶子式使用的行下标和至多 \(kn-k(k-1)/2\)，每个列偏移仅有 d 个副本，故所用列偏移之和至少 \(k^2/(2d)-k/2\)。用 Smith 形及二次函数极大值得
\[
 I_p(n)\le \frac{d(n+1)^2}{2(d+1)(p-1)}+dn\log_p n .
\]
把前文的单步下界求和得到同主项的下界。与[一维差商](gamma_gregory_movingbranch_zh.md)完全相同，利用 \(\beta_p(n)\) 非减，令 \(H=1+\log_p(2n)\)，有
\[
 \beta_p(n)=\frac{dn}{(d+1)(p-1)}
 +O_d\left(H+\sqrt{nH/(p-1)}\right).
\]
大于 \(n+1\) 的素数无贡献，其余按 \(\log p\) 加权后总误差为 \(O_d(n)\)。得证。

## 全部不变因子的统一主项

设常数格 \(\Lambda\subset\mathbb Z^d\) 的不变因子是 \(s_1\mid\cdots\mid s_d\)。则一致地
\[
 v_p(s_i)=\frac{n}{(d+1)(p-1)}+O_d(1+\log_p(2n)),\qquad
 \log s_i=\frac{n\log n}{d+1}+O_d(n).
\]
特别地每个非零常数坐标的绝对值至少为 \(s_1\)，也能指定任一坐标为 \(s_d\) 并令其他坐标为零。这里无需前节子式估计。

在 p 处把截断矩阵记为 T，把解格记为 \(\mathcal L\)。其对偶为
\[
 \mathcal L^\vee=\mathbb Z_p^{dn}+T^t\mathbb Z_p^n.
\]
这是交格取对偶或直接使用 Smith 形的结果。故常数格对偶中任意 y 都可写成由某个 \(P\in\mathbb Z_p[z]\) 次数小于 n 产生的形式
\[
 PV^j\in\mathbb Z_p[[z]]\pmod{z^n},\qquad
 y_j\equiv[z^n]PV^j\pmod{\mathbb Z_p}\quad(1\le j\le d).
\]
具体地，取 \(T^t\) 的输入为 \(\lambda_1,\ldots,\lambda_n\)，则 \(P=\sum_{k=1}^n\lambda_k z^{n-k}\)。对偶向量除常数坐标外需为零，正是上式的低次整性。

直接用 \(w_0=P\)，\(w_j=PV^j\bmod z^n\) 作前面的圆环行列式。若 \(P\ne0\)，将 n 换成 \(n-1\) 得到
\[
 \|P\|_r^{d+1}\le (2n)^{O_d(1)}r^{dn-O_d(1)}.
\]
这是整个 Gauss 范数的上界。故 \(P_i=[z^i]P\) 满足
\[
 v_p(P_i)\ge\frac{dn/(d+1)-i}{p-1}-O_d(1+\log_p(2n)).
\]
与 \(V^j\) 的第 \(n-i\) 项相乘，逐项得
\(v_p(y_j)\ge-n/((d+1)(p-1))-O_d(1+\log_p(2n))\)。
这是最大不变因子 \(s_d\) 的赋值上界。用之前 \(\beta_p(n)\) 的行列式下界减去 \(d-1\) 倍这一上界，就得到最小不变因子 \(s_1\) 的赋值下界。

[对偶格直接消元](check_gamma_gregory_tensorbranch.py)计算 \(d=1,2,3,4,\ 1\le n\le48\) 的不变因子，检查每个素数处各指数的非减性。例如 \(d=2,n=4\) 得 \((8,360)\)，\(d=3,n=4\) 得 \((1,8,360)\)。这些有限数据只用于检验格的定义与计算。
