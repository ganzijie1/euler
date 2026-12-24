# 反射给出的正矩与分母增长

取[反射构造](gamma_gregory_reflection_zh.md)的 \(Z=zX(z),W=(1-z)X(1-z)\)，置 \(\lambda=(2z-1)^2\)。有
\[
 H(\lambda)=1-6(Z+W)=\int_0^{1/2}
 \frac{24(1-2t)[t\rho(t)-(1-t)\rho(1-t)]}{\lambda-(1-2t)^2}\,dt.
\]
这是将 \(Z=1/12+\int_0^1 t\rho(t)/(z-t)\,dt\) 与反射式相加、配对得到。写 \(y=\log(t/(1-t))<0,\ f(x)=1/(\pi^2+x^2)\)，在 \(\rho\) 的积分中以 \(s=t/(t+(1-t)r)\) 换元得
\[
 t\rho(t)-(1-t)\rho(1-t)
 =2t(1-t)\int_0^1[f(y-\log r)-f(y+\log r)]\,dr>0 .
\]
因而 \(H(1)=7-12\gamma>0\)。写推前测度为 \(\mu\)，则
\[
 H(\lambda)=\sum_{n\ge1}m_n\lambda^{-n},
 \quad m_n=\int_0^1 v^{n-1}\,d\mu(v),\qquad \sum_{n\ge1}m_n=7-12\gamma.
\]

## 共同分母

令 \(j=2n+2\)。展开 \(-24\int_0^1 t(2t-1)^{2n-1}\rho(t)dt\) 得
\[
 m_n=-48\sum_{i=3}^j\binom{j-3}{i-3}2^{i-3}(-1)^{j-i}\frac{g_i}{i}.
\]
当 \(p\ge5\) 为素数，\(p-1\mid j,\ p\nmid(j-1)(j-2)\) 时有
\[
 -v_p(m_n)=j/(p-1)+v_p(j).
\]
事实上
\[
 \frac{1}{i}\binom{j-3}{i-3}=\binom ji\frac{(i-1)(i-2)}{j(j-1)(j-2)}.
\]
在清除右侧公共分母后，由[原系数赋值](gamma_gregory_globalrigid_zh.md)，只有 \(i=j\) 达到最低赋值。

前 N 个矩的共同分母 \(D_N\) 因而满足
\[
 \log D_N=2N\log N+O(N).
\]
上界直接用[尾矩分母](gamma_gregory_tailden_zh.md)。下界令 \(M=2N+2\)，对各 \(5\le p\le M+1\)，选 \(b\le\lfloor M/(p-1)\rfloor\) 尽可能大，使 \(b\not\equiv -1,-2\bmod p\)。最多损失两步，且 1 总可选。取 \(j=b(p-1)\) 得下界，累加后与 \(\log M!\) 相差至多 \(O(M)\)，由 Legendre 公式和素数计数上界即得。

[精确检验](verify_gamma_gregory_fold.py)核对前 240 矩及其全部交错差分为正，并验证 532 对赋值。前四矩为
\[
 1/30,\quad127/9450,\quad313/44100,\quad40459/9355500 .
\]

用统一分母清除前 N 项时，余项乘以 \(D_N\) 趋于无穷。事实上 \(\mu([1/2,3/4])>0\) 给出余项至少是常数乘 \(2^{-N}\)。该结论尚未控制特定线性组合约分后的分母。

## 直接约分后的部分和

设 \(S_N=\sum_{n=1}^N m_n,\ M=2N+2\)。则
\[
 \log\operatorname{den}(S_N)\ge \tfrac12 M\log M-O(M\log\log M).
\]
取 \(7\le p\le M,\ p^2>M,\ b=\lfloor M/p\rfloor,\ M<(b+1)(p-1)\)。据[大素数公式](gamma_gregory_tailden_zh.md)，在所有 \(i\le M\) 中只有 \(i=bp\) 满足 \(-v_p(g_i/i)=b+1\)，其余至多 b。

计算它在部分和中的系数。略去固定单位 \(-48\cdot 2^{bp-3}\)，剩下的系数是
\[
 \sum_{bp\le j\le M,\ 2\mid j}(-1)^{j-bp}\binom{j-3}{bp-3}.
\]
当 \(j=bp+r,\ 3\le r<p\) 时，分子含 bp，分母 \(r!\) 是单位，故这些项模 p 都为零。若 b 为奇数，仅余 \(r=1\)，贡献 \(-(bp-2)\equiv2\)。若 b 为偶数，\(r=0\) 贡献 1，可能还有 \(r=2\) 贡献 \(\binom{bp-1}{2}\equiv1\)。故
\[
 -v_p(S_N)=b+1.
\]
[精确检验](verify_gamma_gregory_fold.py)另核对了 9877 组部分和公式。

对 \(p>\sqrt M\log M\) 求和。在固定 b 的区间中，例外 p 满足 \(M/(b+1)<p\le M/(b+1)+1\)，至多一个。因 \(b\le\sqrt M/\log M\)，舍去的总贡献为 \(O(M/\log M)\)。由 \(\sum_{p\le x}\log p/p=\log x+O(1)\) 得所述下界。因此直接约分后的分母乘余项仍趋于无穷。

## 支撑在后半段的加权和

固定 \(1/2<\alpha<1\)，令 \(P(v)=\sum_{k=\lceil\alpha N\rceil}^N c_k v^k\) 有整数系数，\(A=P(1)\ne0,\ B=\sum c_k S_k\in\mathbb Z\)。则
\[
 A(7-12\gamma)-B=\int_0^1 P(v)\frac{d\mu(v)}{1-v},\qquad
 \log|A|\ge(2\alpha-1+o(1))N .
\]
事实上对 \(N+2<p<2\alpha N\) 的素数，唯一贡献 \(p^2\) 分母的矩是 \(m_{(p-1)/2}\)，其系数为 A。由 B 的整性可知 \(p\mid A\)，再用素数定理。

因而绝对积分也至少为 \(\exp((2\alpha-1+o(1))N)\)。在 \([1/2,1]\) 上 \(d\mu/(1-v)\) 的密度至少为 \(c(1-v)\)。这是因为在反射积分公式中限制 \(e^{-2}<r<e^{-1}\) 即得两项之差至少为常数倍的 \((1+|y|)^{-3}\)，而 \(1-v=4t(1-t)\)。在该区间上令 \(K=\max|P|\ge |A|\)，Markov 导数不等式给出 \(|P'|\le4N^2 K\)。所以在长至少 \(1/(8N^2)\) 的子区间上有 \(|P|\ge K/2\)。从而绝对积分至少为 \(c' K/N^4\)。

更一般地，若 P 支撑在整个区间，则各 \(N+2<p\le 2N+1\) 的素数仍要求
\[
 \sum_{k\ge (p-1)/2} c_k\equiv0\pmod p.
\]
此时这些和可以随 p 而变。
