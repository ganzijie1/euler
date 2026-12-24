# 混合函数除法的正积分

[Fischler 与 Rivoal 的猜想 3](https://arxiv.org/pdf/2301.13518#page=6)讨论在 1 消失的混合函数能否除以 \(z-1\)。令
\[
 G(z)=\int_0^\infty\frac{e^{-t}}{z+t}\,dt,\quad
 F_b(z)=\sum_{n\ge0}(H_n-b)z^n/n!,\quad \delta=G(1).
\]
在右半平面有 \(F_b(z)-G(z)=e^z(\log z+\gamma-b)\)。直接将 \(e^z\) 乘以 \(\operatorname{Ein}(z)-b\) 并展开即可验证 \(F_b\) 的系数。对 \(b=\gamma\)，
\[
 \frac{e^z\log z}{z-1}=\int_0^\infty e^{z(1-u)}G(u)\,du.
\]
交换积分后用 \(\int_0^\infty((z+t)(1+t))^{-1}dt=\log z/(z-1)\)，或使用 \(G(u)=\int_0^\infty e^{-ut}dt/(1+t)\)。

把积分在 1 处分开。前段给出整个函数 \(\sum A_n z^n/n!\)，后段给出 Stieltjes 变换
\[
 A_n=\int_0^1 x^n G(1-x)\,dx,\qquad
 \int_0^\infty \frac{e^{-t}}{(1+t)(z+t)}dt
 =\frac{\delta-G(z)}{z-1}.
\]
因此
\[
 A_n=n!\left(\delta+\gamma\sum_{j=0}^n\frac1{j!}
 -\sum_{j=1}^n\frac{H_j}{j!}\right).
\]
在 \(\gamma\) 有理的假设下，想从这里得到算术除法，仍需控制 \(\delta\)。

## 消去 \(\delta\) 后的完整形式

对 \(P\in\mathbb Z[x]\)，令 \(Q=-\sum_{j\ge0}P^{(j)}\)，则 \(Q'-Q=P\)，且 \(Q\in\mathbb Z[x]\)。因为 \(G(1-x)'=-G(1-x)+1/(1-x)\)，分部积分得
\[
 \int_0^1 P(x)G(1-x)\,dx=
 -Q(0)\delta-Q(1)\gamma-\int_0^1\frac{Q(x)-Q(1)}{1-x}\,dx .
\]
上端极限用 \(G(u)+\log u\to-\gamma\)。最后一项是有理数，分母整除 \(\mathrm{lcm}(1,\dots,\deg Q)\)。在整数多项式上 \(Q\leftrightarrow P\) 是双射，消去 \(\delta\) 等价于 \(Q(0)=0\)。若还要求保留 \(\gamma\)，则
\[
 1\le|Q(1)|=\left|\int_0^1 e^{1-x}P(x)\,dx\right|.
\]
所以 \(\int_0^1|P(x)|G(1-x)\,dx\ge\delta/e\)。变号抵消是该形式取得小值的必要条件。

## 符号变化与正交性

设 \(P\) 在 \((0,1)\) 恰好变号 \(s\) 次，且与次数小于 \(s\) 的所有多项式正交（常权）。若 \(Q(0)=0,\ Q(1)\ne0\)，有
\[
 \left|\int_0^1 P(x)G(1-x)\,dx\right|
 \ge \frac{s!}{e}\int_0^\infty\frac{e^{-t}}{(1+t)^{s+1}}dt.
\]
令 \(W\) 为以全部变号点为单根的首一多项式，\(PW\) 定号。对 \(G(1-x)\) 和 \(e^{1-x}\) 分别减掉变号点上的插值多项式。前者余项为
\[
 W(x)\int_0^\infty\frac{e^{-t}}{(1+t-x)\prod_{W(u)=0}(1+t-u)}dt ,
\]
后者余项绝对值至多 \(e|W(x)|/s!\)。比较积分并用 \(|Q(1)|\ge1\) 即得。对于 \(s=0\) 用空乘积及零插值多项式。若 \(s\ge1\)，把 \(t\) 限制在 \([0,1/s]\) 后，右端至少为 \(e^{-4}(s-1)!\)。因此只达到正交条件所需最小变号数的方案也不能产生趋零形式。

若 \(P\) 次数至多 \(s+1\)，与次数低于 \(s\) 的多项式正交，且满足 \(Q(0)=0,\ Q(1)\ne0\)，则上述下界自动成立。确实正交性要求变号至少 \(s\) 次，而若次数 \(d\) 等于变号数，则所有根在 \((0,1)\)。此时归一化为首一后
\[
 \int_1^\infty e^{-x}P(x)\,dx\ge d!/e,\qquad
 \left|\int_0^1 e^{-x}P(x)\,dx\right|\le1-1/e.
\]
当 \(d\ge2\) 两者无法相消，与 \(\int_0^\infty e^{-x}P(x)dx=-Q(0)=0\) 矛盾。一次时唯一可能的根为 1，零次无解。因此恰好变号 \(s\) 次。

