# 正有理点的 Gamma 导数与普通周期域

记 P 为普通 Kontsevich–Zagier 周期生成域在复数内的代数闭包。取全部正有理数 a 及 \(j\ge0\)。有
\[
 P(\Gamma^{(j)}(a):a,j)=P(\gamma).
\]
对中心化函数 \(G(x)=e^{\gamma(x-1)}\Gamma(x)\)，另有
\[
 P(G^{(j)}(a):a,j)=P(e^{\gamma/b}:b\in\mathbb Z_{>0}).
\]
因此中心化前后的额外坐标分别是一个加法参数和一个带有有理幂的乘法参数。

## 有限次运算

若 \(a=u/v\)，取正整数 u 和 v。Beta 积分给出
\[
 \Gamma(a)^v=\Gamma(u)\prod_{k=1}^{v-1}B(a,ka)\in P .
\]
积分在 \((0,1)\) 上，核为代数函数，端点可积。又
\[
 \psi(a)+\gamma=\int_0^1\frac{1-t^{a-1}}{1-t}\,dt,\qquad
 \psi^{(k)}(a)=(-1)^{k+1}\int_0^1
 \frac{t^{a-1}(-\log t)^k}{1-t}\,dt\quad(k\ge1).
\]
前者差分可由 Beta 积分在第二参数趋于零时取常数项得到。后者按参数求导得到。每个 \(-\log t\) 用 \(\int_t^1 du/u\) 表示，代数函数换成半代数区域的体积，因此均为普通周期。

在 a 的邻域有
\[
 \frac{\Gamma(a+z)}{\Gamma(a)}
 =e^{-\gamma z}\exp\left((\psi(a)+\gamma)z+
 \sum_{k\ge2}\psi^{(k-1)}(a)z^k/k!\right).
\]
右边第二因子的每个 Taylor 系数属于 P。因 \(\Gamma'(1)=-\gamma\)，第一条域等式成立。对 G 而言每一阶导数只是 \(G(a)\) 的 P 倍数。又 \(e^{\gamma/b}=G(1+1/b)/\Gamma(1+1/b)\)，第二条成立。

更一般地，取任意复数 q，定义 \(G_q(x)=e^{q(x-1)}\Gamma(x)\)。同一计算得到
\[
 P(G_q^{(j)}(a):a,j)
 =P(q-\gamma,\ e^{q/b}:b\in\mathbb Z_{>0}).
\]
特别地，对数导数的差与中心化函数各阶归一化导数，都没有超出 P。

## 收敛与取值

若 \(q=\gamma\)，\(G_q(1+z)\) 的全部 Taylor 系数属于 P。由它在 \(z=1/b\) 的值属于 P 可以推出 \(e^{\gamma/b}\in P\)，但要证明这一取值命题还需要额外输入。单纯的系数条件也适用于 \(e^z\)，其有理点的值是否在 P 是另一项算术问题。
