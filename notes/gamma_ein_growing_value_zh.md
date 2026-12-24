# 变阶差分的实渐近

取[分支乘积](gamma_ein_branch_coeff_zh.md)的 \(D_r\)，记
\[
 b_{n,k}(r)=\sum_{j=0}^k(-1)^j\binom kj a_{n-j}(r),\qquad
 m=n-k,\quad R=m/2.
\]
一次求导 \(e^{2z}D_r\) 并扣去指数因子的贡献，再迭代得到
\[
 b_{n,k}(r)=2^{-n}m![z^m]e^{2z}D_r^{(k)}(z).
\]
于是对 \(k=\lfloor n^\beta\rfloor,\ 0<\beta<1/2\)，有
\[
 b_{n,k}(\gamma)\sim (-1)^{k+1}\frac{8 k!(n-k)!}{(n+1)!}.
\]

## 主项与误差

在 \(|z|=R\) 上围绕正实轴取 \(|\arg z|\le 1/(4\sqrt k)\)。用半径 \(R(1-1/k)\) 的局部圆估计导数。圆内任一点 \(\zeta\) 满足
\[
 \Re\zeta\ge R/(2k),\qquad |\arg\sqrt\zeta|\le\pi/4 .
\]
从而 \(E_1(\zeta)\operatorname{Ei}(\sqrt\zeta)\) 一致小于任意固定负幂的 \(R\)，因为 \(R/k\gg\sqrt R\)，此处比值趋于无穷。对其余项使用 \(E_1(\sqrt\zeta),\operatorname{Ei}(\sqrt\zeta)\) 在窄扇形中的展开，得
\[
 |D_\gamma(\zeta)+4/\zeta|\ll(k/R)^2 .
\]
故导数误差至多 \(O(k!R^{-k}(k/R)^2)\)。主圆上的归一化系数积分核绝对积分有界，故总误差为 \(O(2^{-k} k! R^{-k-1} k^2/R)\)。

其余弧段上对整函数 \(D_\gamma\) 用半径 1 的圆作导数估计。由 \(f\) 的积分式，
\[
 |e^{2z}D_\gamma^{(k)}(z)|\le k!\exp(2\max(0,\Re z)+O(\sqrt R+\log R)).
\]
归一化后损失 \(\exp(-cR/k+O(\sqrt R+\log R))\)，足以吸收 \(R^{k+1}\)，因为 \(k^2\log R=o(R)\)。主项 \(-4/z\) 的外弧也同样可忽略。在整个圆上对 \(-4/z\) 求导后按 Laurent 级数取系数，给出
\[
 -4(-1)^k k!2^{-n} m!\, \frac{2^{m+k+1}}{(m+k+1)!}.
\]
其模与 \(4\cdot 2^{-k}k!R^{-k-1}\) 渐近相等，由 \(k^2=o(n)\) 即得。

## 另一种情形与有理根

当 \(k\ge1\)，\(b_{n,k}(r)\) 对 \(r\) 是仿射函数。其斜率记为 \(B_{n,k}\)。由
\(f(\sqrt z)+f(-\sqrt z)=-\sum_{j\ge1}z^j/(j(2j)!)\)
以及 \(f(z)=\int_0^1(1-e^{-tz})dt/t\)，有
\[
 B_{n,k}=2^{1-k}
 \left(
 \sum_{j=k}^{n}
 \frac{(j-1)!}{(j-k)!}\frac{m!}{(n-j)!}\frac{2^{k-j}}{(2j)!}
 +(-1)^{k-1}\int_0^1 t^{k-1}(1-t/2)^m\,dt
 \right).
\]
后一个积分至多 \(1/k\)。对于 \(0<\beta<1/2\)，有
\[
 \log B_{n,k}=(1+o(1))\sqrt R .
\]
事实上用 \(m!/(n-j)!\le m^{j-k}\) 及 \((j-1)!/(j-k)!\le n^k\)，把正和与 \(\cosh \sqrt R\) 比较，得到上界 \(e^{\sqrt R+O(k\log n)}\)。下界取 \(j=\lfloor \sqrt R/2\rfloor\)，此时 \(m!/(n-j)!\ge m^{j-k}e^{-O(1)}\)，由 Stirling 公式得到 \(e^{\sqrt R-O(k\log n)}\)。此处 \(k\log n=o(\sqrt R)\)。

因此每个充分大的 \(n\) 都得到一个精确的有理根
\[
 r_{n,k}=-b_{n,k}(0)/B_{n,k},\qquad
 \gamma-r_{n,k}\sim (-1)^{k+1}\frac{8k!(n-k)!}{(n+1)! B_{n,k}} .
\]
它从两侧逼近的方向由 \(k\) 的奇偶性决定。若固定 \(r\ne\gamma\)，则 \(b_{n,k}(r)\sim(r-\gamma)B_{n,k}\)。变阶差分下的估计仍有 \(\log|\gamma-r_{n,k}|=-(1+o(1))\sqrt{n/2}\)。要把它用于无理性，还需要研究这个比值约分后的分母。
