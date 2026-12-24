# Gompertz 行列式的整数公因子与实误差

令 \(F_n(X)=\det(XB_n-A_n)\)，记号见[误差分布](gamma_gompertz_spectrum_zh.md)。有
\[
 C_n=\prod_{i=0}^{n-1}(\lfloor i/5\rfloor !)^{4}
 \quad\text{整除 }F_n(X)\text{ 的全部系数}.
\]
因此 \(\log C_n=(2/5)n^2\log n+O(n^2)\)。以下只给出一个公因子，尚未确定全部系数的最大公因数。

## 在两个点同时取因子

记整数多项式上的矩泛函为 \(\mathcal Q(t^j)=Q_j,\ \mathcal P(t^j)=P_j\)。由 \(Q_j=j!\sum_l\binom jl/l!\) 的指数生成函数，
\[
 \sum_{k\ge0}\mathcal Q((t-1)^k)\frac{z^k}{k!}
 =\frac{\exp(z^2/(1-z))}{1-z}.
\]
故 \(\mathcal Q((t-1)^k)\) 被 \(k!/\lfloor k/2\rfloor!\) 整除，尤其被 \(\lfloor k/2\rfloor!\) 整除。另一方面，令 \(S=\sum_{l=0}^{4n}(-1)^l l!\)，由[阶乘同余](gamma_gompertz_congruence_zh.md)，当 \(j\le2n-2\) 时
\((\mathcal P-S\mathcal Q)(t^j)\) 被 \((j!)^2\) 整除。

令 \(a_i=\lfloor i/5\rfloor,\ f_i=t^{a_i}(t-1)^{i-a_i}\)。同时把行列两组基换成这些首一多项式不改变行列式。对 \(f_i f_j\)，在 0 处消失至少 \(a_i+a_j\) 阶，在 1 处消失至少 \(4(a_i+a_j)\) 阶。故两泛函 \(\mathcal P-S\mathcal Q,\mathcal Q\) 的值都被 \(((a_i+a_j)!)^2\) 整除。每行每列各提出 \((a_i!)^2\) 得结论。

## 数量级

有 \(\log\det B_n=n^2\log n+O(n^2)\)。确实相应正权在 \(e^{-1-x}\) 与 \(C e^{-x/2}\) 之间，用 Laguerre 首一多项式平方范数 \((j!)^2\) 比较 Gram 行列式即可。由[误差谱](gamma_gompertz_spectrum_zh.md)，所有根的绝对值为 \(O(\log(2n))\)，故
\[
 \log H(F_n/C_n)=(3/5)n^2\log n+O(n^2),
 \qquad
 \log\frac{|F_n(G)|}{H(F_n)}
 =-\left(\frac{32}{3\pi}+o(1)\right)n^{3/2},
\]
其中 \(H\) 表示系数最大绝对值。已提出的公因子尚不能使 \(F_n(G)/C_n\) 趋零。

[高精度核验](verify_gamma_gompertz_spectrum.py)用相邻子式恒等式计算正行列式。对 \(n=8,16,32,64,128,256\)，负对数比除以 \(n^{3/2}\) 依次为 2.376、2.678、2.890、3.039、3.144、3.218，理论极限约为 3.395。小阶数额外用直接矩阵行列式比较。
