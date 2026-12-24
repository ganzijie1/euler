# 随参数增大的指数积分单项式系统

设 \(x=2^k,\ f(w)=\int_0^w (1-e^{-t})\,dt/t\)，
\(T(w)=(k+1)f(w)-kf(2w)\)。存在绝对常数 \(C\) 使对充分大 \(k\) 及任意 \(1\le q\le e^x,\ a\in\mathbb Z\) 有
\[
 |T(x)-a/q|\ge \exp\left(-x\exp\left(C(\log x)^{3/4}(\log\log x)^{1/4}\right)\right).
\]
这给出了[固定次数行列式方法](gamma_bessel_power_zh.md)在指数积分上的变次数版本。由于
\[
 T(x)-\gamma=(k+1)E_1(x)-kE_1(2x)\sim(k+1)e^{-x}/x,
\]
要据此排除有理性还需将下界提高到该误差之上。

## 系统和整数代价

令 \(u=e^{-w}\)，取 \(Y\) 为全部 \(u^i T^j\)，其中 \(i,j\ge0,\ i+2j\le2s\)。有 \(d=(s+1)^2\) 个分量，且
\[
 \partial=w\,d/dw,\quad \partial u=-wu,\quad \partial T=1-(k+1)u+ku^2.
\]
矩阵 \(M\) 满足 \(\partial Y=M Y\)，次数至多 1，系数为 \(O(s(k+1))\) 的整数，常数矩阵幂零。各分量在 \(\mathbb C(w)\) 上线性独立。事实上沿正实轴 \(T(w)=\log w+\gamma-k\log2+o(1)\)，对固定 \(k\)，非零多项式 \(P(w,T(w))\) 的首项按 \(w\) 次数再按对数次数确定，无法被高次 \(u\) 项抵消。

对 \(l\ge1\)，导数 \(Y^{(h)}(0),\ h\le l\) 的公分母可取
\[
 \prod_{i=1}^{s}\operatorname{lcm}(1,\ldots,\lfloor l/i\rfloor)
\]
（空最小公倍数取 1）。因为各分母来自总和不超过 \(l\) 的至多 \(s\) 个正整数的乘积，对于每个素数幂 \(p^a\) 至多 \(\min(s,\lfloor l/p^a\rfloor)\) 个因子是其倍数。故公分母对数为 \(O(l\log(s+1))\)。由指数级数卷积，导数绝对值至多 \((2k+2)^s(4s+2)^h\)。

## 消失阶与取值

写 \(X=\log x\)，固定小常数 \(\rho>0\)，取
\[
 s=\lfloor\rho(X/\log X)^{1/4}\rfloor,\quad
 m=\lceil x\exp(20 X/s)\rceil,\quad L=\lfloor(d-1/2)m\rfloor .
\]
以 \(p=\sum_{i\le m}b_i w^i/i!\) 为行，要求 \(S=pY\) 的前 \(L\) 个导数在 0 消失。清分母后的矩阵元素对数上界为 \(O(dm\log(s+1))\)。未知数 \(d(m+1)\)，多出至少 \(m/2\)，故抽屉原理给出非零整数向量 \(b_i\)（整体不全为零），其对数高度至多 \(H=C_0 d^2m\log(s+1)\)，其中 \(C_0\) 是绝对常数。

置 \(p_0=p,\ p_{j+1}=\partial p_j+p_jM\)。由[子式消失阶界](gamma_bessel_single_zh.md)，若秩 \(r<d\)，则 \(L\le rm+r(r-1)/2\)，因 \(d^2=o(m)\) 不可能。前 \(d\) 行行列式在 \(x\) 的零阶数至多 \(dm+d(d-1)/2-L\)。由[行列式求导](gamma_bessel_factorial_zh.md)，\(j\le m/2+O(d^2)\) 时的行 \(R_j(x)=m!p_j(x)\) 张成全空间。

令 \(J_0=m\log m\)。从初始加权系数和 \(m!e^{x+H}\) 出发，每一步递推至多乘 \(O(m+ds(k+1)(1+x))=O(m)\)。故对这些行
\[
 \log\|R_j(x)\|_\infty\le 2J_0+H .
\]
配对后由 \(R_jY=m!\partial^j S\)，用导数界得
\[
 |R_j(x)Y(x)|\le m!\exp(H+O(s\log(k+2)))
 \sum_{l\ge L}\frac{l^j((4s+3)x)^l}{l!}.
\]
相邻比至多 \(e^{j/L}(4s+3)x/(L+1)=o(1)\)。所以
\[
 \log |R_j(x)Y(x)|\le 2J_0+H-L\log\frac{L}{e(4s+3)x}
 \le 2J_0+H-17s J_0
\]
对充分大的 \(k\) 成立。

## 多行同时代入

可设 \(|a/q|\le2\)。用全部 \(i+2j\le 2s-2\) 的
\(u^iT^j(qT-a)\) 构成 \(s^2\) 行，它们因多项式乘法单射而独立。再补 \(t=2s+1\) 个上述递推行，得到非零整数行列式。用 \(Y(x)\) 替换单位矩阵对应常数 1 的列，右乘后行列式保持不变。

沿该列展开。来自递推行的项绝对值之和的对数至多
\[
 \log(d!)+s^2(x+\log 2)+t(2J_0+H)-17sJ_0.
\]
因 \(H/J_0=O(\rho^4)\)，取 \(\rho\) 足够小使 \(H<J_0\)，上式趋于负无穷。来自其余行的项绝对值之和至多
\(|T(x)-a/q|\exp(O(sJ_0))\)，因为 \(T(x)\to\gamma\)，这些单项式取值有界。故
\(|T(x)-a/q|\ge\exp(-O(sJ_0))\)。代入参数即得开头的界。
