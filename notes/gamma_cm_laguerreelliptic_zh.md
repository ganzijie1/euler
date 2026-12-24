# 对数的 Borel 变换和椭圆积分

沿用[半整数参数](gamma_cm_laguerrehalfjump_zh.md)的 A、B。对 \(\mathcal B(x^s)=t^s/\Gamma(1+s)\) 在 \(s=k\) 求导，得
\[
 \mathcal B(x^k\log x)=\frac{t^k}{k!}(\log t+\gamma-H_k).
\]
写 \(f(z)=\sum_{k\ge0}\binom{2k}k^2(z/16)^k\)。则
\[
 \mathcal B(B+(\log x-c)A)
 =-\pi f(1-16t)+(\gamma-c) f(16t).
\]

## 连接常数

有
\[
 \pi f(z)=\int_0^1 \frac{du}{\sqrt{u(1-u)(1-zu)}} .
\]
由二项式展开与 beta 积分即得。对 \(z=1-\delta\)，令 \(v=1-u\)，减去 \(\int_0^1 dv/\sqrt{v(v+\delta)}\)。在 \(\delta\downarrow0\) 时，差趋于
\(\int_0^1 ((1-v)^{-1/2}-1)dv/v=2\log2\)。确实，把 \(v+\delta(1-v)\) 换为 \(v+\delta\) 损失 \(O(\delta|\log\delta|)\)，剩余部分用控制收敛。所减的积分为 \(2\operatorname{arsinh}(1/\sqrt\delta)\)。于是
\[
 \pi f(1-\delta)=\log(16/\delta)+o(1).
\]
f 满足 \(z(1-z)f''+(1-2z)f'-f/4=0\)，代入 \(1-z\) 后仍满足。由幂级数递推和刚才的常数项，
\[
 -\pi f(1-16t)=f(16t)\log t+
 4\sum_{k\ge0}\binom{2k}k^2(H_{2k}-H_k)t^k .
\]
这就给出了所述 Borel 公式。特别地，消除 \(t=1/16\) 处的对数奇点恰好要求 \(c=\gamma\)。

## 对模 p 推理的检查

上式右端的互补椭圆积分在 \(t=1/16\) 正则，且在零点的对数展开系数有理。但其非对数部分在 \(k=p\) 的系数满足
\[
 p\cdot4\binom{2p}p^2(H_{2p}-H_p)\equiv 8\pmod p
\]
对所有奇素数成立。因此不能对整个级数直接模 p。另一方面，给 \(f(16t)\log t\) 的解析系数加回 \(H_k\binom{2k}k^2\) 的修正，再乘 \(k!\)，确实恢复了前文的整数 \(b_k\)。所以这里的有理系数、局部可约化性和实路径差涉及不同条件。

在 \(h=(p-1)/2\) 时，f 的 h 次截断模 p 为
\[
 f_h(z)\equiv\sum_{k=0}^h\binom hk^2 z^k,\qquad
 f_h(1-z)=(-1)^h f_h(z)\pmod p.
\]
第一式用 \(h\equiv-1/2\)，第二式由微分方程在模 p 下仍关于 \(1-z\) 对称，且 h 次以内的多项式解由常数项唯一决定，再比较最高次项。由此可见两个互补方向的有限截断在模 p 时重合。仅凭该截断不能区分哪个实解析解在 \(1/16\) 正则。
