# 完全消去素数对数的短向量有多少

采用 [Bushuev 与 Taranenko 的预印本，第 5 和第 8 节](https://www.alphaxiv.org/abs/2612.prime-logarithms-euler-constant-residues.pdf) 的第一组插值列。取 \(N=p-1=2n\)，\(I\) 为文中大小为 \(n\) 的固定下标集，\(m=\max I=n+O(N/\log N)\)，\(J\) 为剩余可用下标，\(|J|=n-O(N/\log N)\)。对 \(l\in J\) 取列
\[
 \Phi_l(u)=\frac{u^n}{\prod_{i\in I\cup\{l\}}(u+i^2)}
 =\sum_i\frac{w_{il}}{u+i^2}.
\]
对整数向量 \(c\)，记 \(w_i=\sum_l c_l w_{il}\)，\(A=\sum w_i h_i,\ B=\sum c_l,\ L_q=\sum w_i v_q(i)\)，\(h_i=H_i-1/(2i)\)。

对任意固定 \(\epsilon>0\)，存在至少
\[
 |J|-O_\epsilon(N/\log N)
\]
个有理线性无关的整数向量，满足 \(\max|c_l|\le e^{\epsilon N}\)，全部 \(L_q=0\)，且 \(A=B=0\)。更一般地，若高度界用 \(e^H\)，\(1\le H\le N\)，则维数损失为 \(O(N^2/(H\log N))\)。

## 分母和计数

记 \(D=(2m)!\operatorname{lcm}(1,\ldots,2N)^2\)。每列有
\[
 w_{il}=\frac{i^N}{\prod_{j\in I\cup\{l\},\ j\ne i}(i^2-j^2)}
\]
对支撑内的 \(i\) 成立。分母整除 \(D\)。当 \(i\le m\) 时把小下标补齐，使用 \((m-i)!(m+i)!/(2i^2)\)，再计至多一个额外下标。当 \(i>m\) 时两段线性因子各有 \(m\) 个连续整数，每个素数幂计数各至多比 \(m!\) 的相应计数多 1。故 \(D w_{il}\in i^N\mathbb Z\)，而 \(\log D=N\log N+O(N)\)。

按下标排序，差的绝对值乘积至少为 \(\lfloor n/2\rfloor!^2\)，和的乘积至少为 \(n!\)，所以 \(|w_{il}|\le e^{O(N)}\)。对 \(0\le c_l\le e^H\) 的整数点，\(D L_q/q^N\) 是整数，可能取值数的对数至多
\[
 O(N)+N\log(N/q).
\]
将此式对 \(q\le N\) 的素数求和，得 \(O(N^2/\log N)\)，用 \(\sum_{q\le N}\log(N/q)=\int_2^N\pi(x)\,dx/x\)。增加 \(B\) 及 \(2D\operatorname{lcm}(1,\ldots,N)A\) 两个整数坐标只增加 \(O(N\log N)\)。

因此存在同值纤维，其点数至少是总点数乘 \(\exp(-O(N^2/\log N))\)。若仿射维数为 \(s\)，可取 \(s\) 个坐标使投影单射，点数至多 \((1+\lfloor e^H\rfloor)^s\)。在该纤维中作差即得结论。

## 含义

取 \(\epsilon<1.52\) 时上述向量都满足预印本对列绝对值和的指数要求。它们给出的线性形式恒为零。故仅证明有很多短向量，甚至证明短向量张成维数与总列数之比趋于 1，仍不足以满足预印本要求的 \(p\nmid A\)。此处不排除另外存在满足非零条件的短向量。
