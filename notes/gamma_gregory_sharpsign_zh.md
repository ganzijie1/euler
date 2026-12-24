# 两项逼近在全部允许阶数上的精确换号位置

对[两项构造](gamma_gregory_varyingratio_zh.md)，设 \(m=b^j,\ n=b^{j+h},\ b\ge2,\ j,h\ge1\) 为整数，\(N\ge n\)。记
\[
 R_N=\frac{j+h}h A_N(m)-\frac jh A_N(n).
\]
则
\[
 \operatorname{sgn}(\gamma-R_N)=
 \begin{cases}
 (-1)^{m-1},&N\ge m+n-2,\\
 (-1)^m,&n\le N\le m+n-3 .
 \end{cases}
\]
特别地，这些有理数均不等于欧拉常数。这个结论不需要任何素数分布估计。

## 相对误差单调性

记 \(e_{m,N}=\gamma+\log m-A_N(m)\)，用[余项积分](gamma_gregory_nearhalf_zh.md)写成
\[
 |e_{m,N}|=\int_0^1 t^{N-m}(1-t)^{m-2}\psi(t)K_N(t)\,dt,\qquad
 \psi(t)=\frac1{\pi^2+\log^2((1-t)/t)},\quad
 K_N(t)=(1-t)\sum_{i\ge1}\frac{t^{i-1}}{N+i}.
\]
K 严格递减，由几何分布的随机序可见。固定 m,n 时，\(Q_N=|e_{n,N}/e_{m,N}|\) 随 N 严格递减。事实上逐项尾和中第 k 项的绝对值之比，是对 m 的第 k 项权重取 \(((1-t)/t)^{n-m}\) 的期望。k 增加一使权重乘 t，故期望严格减小，再取尾部加权平均即可。

## 上侧临界点

令 \(N=m+n-2\)，在概率测度 \(d\mu\propto t^{n-2}(1-t)^{m-2}\psi(t)dt\) 下，
\(Q_N=\mathbb E K_N(1-t)/\mathbb E K_N(t)\)。对 \(m\ge3\)，由 Jensen 不等式
\[
 Q_N\le1+\frac{\mathbb E[t/(1-t)]}{N+1}.
\]
分部积分 \(t^{n-1}(1-t)^{m-2}\psi(t)\)，得
\[
 (m-2)\mathbb E[t/(1-t)]\le n-1 ,
\]
因为 \(\int_0^1t^{n-1}(1-t)^{m-2}\psi'(t)dt\le0\)，可将 t 与 \(1-t\) 配对。由 \(j\le m-2\) 得 \(Q_N<1+h/j\)。

若 \(m=2\)，则 \(j=1,N=n\ge4\)。先用概率密度 \((n-1)t^{n-2}\) 计算 K 的期望，得
\[
 \sum_{i\ge1}\frac{n-1}{(n+i-2)(n+i-1)(n+i)}=\frac1{2n}.
\]
去掉 \(t<1/2\) 部分后，余下积分大于或等于 \(1/(2n)-2^{1-n}/(n+1)\ge1/(2(n+1))\)。在右半区间，条件化并乘同样递减的 \(\psi\) 后期望只会增加。在左半区间，\(K_n(t)\ge1/(n+2)\)。故 \(Q_N<2\le1+h/j\)。

## 下侧临界点

此时 \(m\ge3,\ N=m+n-3\)。以 \(t^{n-3}(1-t)^{m-2}\psi(t)\) 归一化为新概率密度，记 \(X=t/(1-t)\)。反射分子后
\[
 Q_N=\frac{\mathbb E[XK_N(1-t)]}{\mathbb E K_N(t)}
 \ge\mathbb E X.
\]
这是因为 X 与 \(K_N(1-t)\) 同增，且密度在右半区间大于等于反射密度，故 \(\mathbb E K_N(1-t)\ge\mathbb E K_N(t)\)。

有 \( |t(1-t)\psi'(t)/\psi(t)|\le1/\pi\)。分部积分 \(t^{n-2}(1-t)^{m-2}\psi(t)\) 得
\[
 (m-2)\mathbb E X=n-2+\mathbb E[t\psi'(t)/\psi(t)]
 \ge n-2-(1+\mathbb E X)/\pi .
\]
所以
\[
 Q_N\ge\frac{n-2-1/\pi}{m-2+1/\pi}>\frac nm=b^h\ge1+h/j,
\]
其中严格不等式使用 \(b^h\ge2\) 与 \(2(2-1/\pi)>2+1/\pi\)。最后用
\(\gamma-R_N=e_{m,N}(1+j/h-(j/h)Q_N)\)，结合单调性即证。

## 全部两项的统一误差下界

取 \(H(x)=-x\log x-(1-x)\log(1-x)\)。对所有 \(2\le m<n\le N\) 的上述组合，
\[
 |\gamma-R_N|\gg N^{-C}\exp(-NH(1/3))
\]
其中 C 为绝对常数。若 \(N\ge m+n-2\)，由单调性及临界点估计，\(m\ge3\) 时
\[
 1+(j/h)(1-Q_N)\ge 1-(n-1)/(m+n-1)\ge1/(N+1).
\]
\(m=2,\ h\ge2\) 时左侧大于 \(1/2\)，余下的 \(m=2,h=1\) 由 \(Q_4<2\) 处理。又 \(m\le(N+2)/3\)。

若 \(N\le m+n-3\)，则 \(n\ge 2(N+3)/3\)，且
\[
 |\gamma-R_N|/|e_{n,N}|=\frac jh\left(1-\frac{1+h/j}{Q_N}\right)
 \ge\frac jh\left(1-\frac{n}{m}\frac{m-2+1/\pi}{n-2-1/\pi}\right)
 \gg\frac1{N\log N}.
\]
最后一步用 \(n/m\ge2,\ h\le\log_2 N\)。

对任意 \(2\le i\le N\)，首个尾项给出
\[
 |e_{i,N}|\ge\frac1{N+1}\int_0^1 t^{N-i}(1-t)^{i-1}\psi(t)dt
 \gg\frac{(N-i+1)!\,i!}{(N+1)(N+2)!},
\]
这里用 \(\psi(t)\gg t(1-t)\)。结合二项式系数熵界即得结论。沿 \(N=3\cdot2^j-2\) 由[临界比值](gamma_gregory_varyingratio_zh.md)达到这一指数。

所有仅在两个不同下标上有非零有理权重、质量一、消去对数的组合都具有上述形式，由素因子指数向量共线即得。下标 1 与另一正整数不能给出非退化组合。因此由[稀疏分母下界](gamma_gregory_nearhalf_zh.md)，即使去掉中段假设也有
\[
 \log\left(\operatorname{den}(R_N)|\gamma-R_N|\right)
 \ge (1/3-o(1))N\log N.
\]
这排除了整个两项族直接用分母乘误差趋零的办法，但没有限制其他构造。

[球算术核验](verify_gamma_gregory_sharpsign.py)枚举 \(N\le256\) 的 60 组幂参数、8006 个允许阶数与参数组合，逐一检查符号及相邻阶误差比的严格单调性。
