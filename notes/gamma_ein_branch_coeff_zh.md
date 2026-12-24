# 平方根两支的乘积与有理系数检验

写 \(f(w)=\sum_{j\ge1}(-1)^{j-1}w^j/(j\,j!)\)，并取
\[
 F_r(w)=2f(w)-f(w^2)-r,\quad
 D_r(z)=F_r(\sqrt z)F_r(-\sqrt z),\quad
 a_n(r)=2^{-n}n![z^n]e^{2z}D_r(z).
\]
乘积消去了平方根的选取。对有理 \(r\)，这些 \(a_n(r)\) 都是有理数。对任意固定实数 \(r\) 有以下分离。
\[
 \begin{aligned}
 r=\gamma\quad &\Longrightarrow\quad
 a_n(r)=-\frac8{n+1}-\frac{48}{(n+1)(n+2)}+O(n^{-3}),\\
 r\ne\gamma\quad &\Longrightarrow\quad
 a_n(r)\sim -2(\gamma-r)\frac{\exp(\sqrt{n/2}-1/16)}{\sqrt{n/2}}.
 \end{aligned}
\]
于是对每个固定有理 \(r\)，若能证明 \(|a_n(r)|\ge1\) 无穷多次，即可排除这个候选。

## 解析计算

在正实轴附近取主支 \(x=\sqrt z\)。从指数积分公式得
\[
 F_r(x)=\gamma-r+2E_1(x)-E_1(z),\quad
 F_r(-x)=\gamma-r-2\operatorname{Ei}(x)-E_1(z).
\]
在固定窄扇形中 \(E_1(x)\) 与 \(\operatorname{Ei}(x)\) 分别有以 \(e^{-x}/x,e^x/x\) 为首项的展开，括号中系数为 \((-1)^j j!\) 和 \(j!\)。前者来自 \(\int_0^\infty e^{-v}(x+v)^{-1}dv\)，后者沿半径对 \(e^x/x\) 反复分部积分即得。故
\[
 D_\gamma(z)=-4/z-12/z^2+O(|z|^{-3}),
 \qquad D_r(z)\sim-2(\gamma-r)e^x/x\quad(r\ne\gamma).
\]

在 \(|z|=R=n/2\) 上作 Cauchy 积分。由 \(f(w)=\int_0^1(1-e^{-tw})dt/t\) 得 \(|f(w)|\le |w|e^{\max(0,-\Re w)}\)。故在任意固定窄扇形以外，\(e^{2z}D_r(z)\) 至多为 \(e^{(2-c)R}\)，归一化后贡献以指数速度趋零。扇形内部写 \(z=Re^{\mathrm i u/\sqrt n}\)。归一化核为
\[
 \frac{n! e^n}{2\pi n^n\sqrt n}
 \exp\!\left(n(e^{\mathrm i u/\sqrt n}-1-\mathrm i u/\sqrt n)\right)
 \ \longrightarrow\ (2\pi)^{-1/2}e^{-u^2/2},
\]
模由 \(Ce^{-cu^2}\) 控制。故余项 \(O(|z|^{-3})\) 给出 \(O(n^{-3})\)，而 \(z^{-j}\) 可直接取 Laurent 系数，贡献 \(2^j n!/(n+j)!\)。另一情形将 \(D_r\) 除以 \(-2(\gamma-r)e^{\sqrt R}/\sqrt R\) 后一致有界，逐点极限为 \(e^{\mathrm i u/(2\sqrt2)}\)。高斯积分给出 \(e^{-1/16}\)。

## 一段素数上的精确分母

令 \(r=A/B\) 是既约分数，\(p\) 为奇素数且 \(p\nmid B\)。当 \(n=p+t,\ 0\le t<p/2\) 时，
\[
 v_p(a_n(r))=-3,\qquad p^3a_n(r)\equiv 2\pmod p .
\]
展开
\[
 D_r=(f(z)+r)^2-2(f(z)+r)(f(\sqrt z)+f(-\sqrt z))
       +4f(\sqrt z)f(-\sqrt z).
\]
在 \(e^{2z}D_r\) 的 \(z^n\) 项内，只有最后一项两个指标同取 \(p\) 能产生 4 层分母。因为按 \(\sqrt z\) 计总次数小于 \(3p\)，单个指标 \(p\) 损失 2 层，\(2p\) 损失 3 层，其他指标仅损失阶乘部分。指数因子若有一层分母，已经用去至少 \(2p\) 个次数。混合项中 \(f(\sqrt z)+f(-\sqrt z)\) 只有偶指标，不含 \(p\)。故
\[
 p^4[z^n]e^{2z}D_r(z)\equiv -4\cdot 2^t/t!\pmod p.
\]
乘以 \(n!/(p2^n)\)，由 Wilson 定理和 Fermat 小定理得到结论。

因此对任何固定有理 \(r\)，约分后分母的对数至少为 \((1-o(1))n\)，因为每个 \(2n/3<p\le n\) 的充分大素数均贡献三层。分母增长足以容纳 \(1/n\) 量级的非零有理数。
