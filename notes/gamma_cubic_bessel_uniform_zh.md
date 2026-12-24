# 多组齐次变量的统一估计

在[分级张量证明](gamma_cubic_bessel_multigraded_zh.md)中，允许正整数 \(x\) 上的尺度 \(1=s_1<\cdots<s_d=S\) 及尺度数 \(d\) 一起变化。记 \(H=\max_i|c_i|\)，仍要求各 \(c_i\) 非零且其和非零。若存在正整数 \(D\) 满足
\[
 d/D\to0,\qquad
 k=2\binom{D+2}2^d,\qquad
 k(d+\log S+(\log H)/x)=o(\log x),
\]
则仍有
\[
 \log\operatorname{den}\left(\sum_i c_iR(s_i x)\right)\ge (6-o(1))x\log x.
\]
例如 \(S\le\exp(O(d)),\ \log H=O(x)\)，可取任意固定 \(0<c<1/2\) 及
\[
 d\le c\frac{\log\log x}{\log\log\log x},
 \quad D=\left\lceil\log\log x\right\rceil .
\]

## 估计中的参数

令 \(B=d+\log S+(\log H)/x,\ \eta=\sqrt{B/(k\log x)}\)。沿用前文 \(M,M_-,h,\tau,m,L\)。有 \(\tau\to2,\ m\asymp x,\ k\eta=o(1),\ B/\eta=o(\log x)\)。用于消去前 \(L\) 项的单个矩阵元素由 \(d\) 组函数的乘积给出。即使把全部项绝对值相加，乘以 \((n!)^3\) 后多出的多项式系数三次方至多为 \(d^{3n}\)，伸缩代价为 \(S^{3n}\)，导数、调和数及组合数至多贡献 \((n+1)^{O(d)}\) 及指数因子。输出每个变量组至多有三种一次项可取。输入多项式上的齐次次数 \(D\) 在乘法中只移动下标。因此在 \(n\le L\) 上清分母后，矩阵元素对数高度为 \(O(xB)\)，由抽屉法得到的辅助系数对数高度为 \(O(xB/\eta)=o(x\log x)\)。

由前文的满秩证明，非零点处行列式的消失阶至多
\[
 km+k(k-1)/2-hL\ll k^2+k\eta m=o(x).
\]
故递推至 \(o(x)\) 阶足以张满。每次 \(\mathscr D\) 在半径 \(x^3\) 的加权范数损失至多 \(O(m+i+dDS^3x^3)\)，其对数为 \(O(\log x)\)。\(\sum c_i\) 通过上三角块至多乘一次。于是所有实数端的附加损失均为 \(o(x\log x)\)。

## 素因子不固定时

每个 \(p\mid x\) 处，整数行与截断列的内积只含总次数 \(n\ge L\) 的项。各项赋值至少
\[
 3n\left(v_p(x)-\frac1{p-1}\right)-\lfloor\log_p n\rfloor .
\]
因为系数中只有一个调和数，且阶乘乘积整除 \(n!\)。次数至多 \(m+o(x)+4xdS\)，其对数为 \(O(\log x)\)。括号内非负，可将第一项中的 \(n\) 降为 \(L\)。乘 \(\log p\) 后求和，行列式对数下界为
\[
 3L\log x-O(x\log\log x+(\log x)^2).
\]
与实数上界比较即得结论。
