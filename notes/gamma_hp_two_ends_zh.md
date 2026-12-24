# 同一平移参数在零点和无穷远的联合估计

以下为研究推导，需独立复核。取 \(F=n!\)，\(c\in[0,1]\cap\mathbb Q\)，\(\log\operatorname{den}(c)=o(n\log n)\)。沿用[平移参数](gamma_hp_half_zh.md)的符号，记
\[
 Y_0=(1,U,V)^t,\quad X_c=e(\operatorname{Ein}(1)-c),\quad
 T(u)=F^2\sum_{j\ge0}\frac{(-1)^j j!}{((n+1+j)!)^2}u^j,
 \quad Y_\infty=(1,-T(1),T(1)+T'(1))^t .
\]
设 \(b=(b_0,x,y)\) 为非零整数行，\(bY_0=0,\ |b|_\infty\le F^{1/2+o(1)}\)。则
\[
 |bY_\infty|=F^{1/2+o(1)}.
\]
关键是下界。它排除在最短关系的阶乘尺度上，另一个配对又小了某个固定阶乘幂的可能性。

## 两个解

记 \(D_z=\theta-z(n-\theta)^2\)，\(\theta=z\,d/dz\)，\(f=-z^{-1}T(1/z)\)。由[尾项方程](gamma_hp_tail_linear_zh.md)有 \(D_z f=1\)，且 \((1,f,\theta f)^t\) 在 1 等于 \(Y_\infty\)。另一个解为 \(P+(u+\log z)Q\)。对同一行 \(A,B,C\) 令
\[
 H_0=A+B(P+tQ)+C(\theta P+Q+t\theta Q),\qquad
 H_\infty=A+Bf+C\theta f .
\]
两式均使用[平移递推](gamma_hp_half_zh.md)的 \(\mathcal D=z^2\partial_z+z\partial_t\)。给行递推一次恰好将这两个式子同时变为 \(\mathcal D H_0,\mathcal D H_\infty\)。

取 \(r\ge2\) 固定，\(q=r+1,\ D=3r+1\)，三列参数次数上限分别为 \(r,r-1,r-1\)。对 \(z\) 的次数均至多 \(m\)。要求
\[
 z^L\mid H_0,\quad [z^j]H_\infty=0\quad(m-K<j\le m).
\]
参数取
\[
 m=\lfloor\mu n\rfloor,\quad K=\lfloor\kappa n\rfloor,\quad
 L=\lfloor Dm/q-K-\delta n\rfloor,\quad
 0<\kappa<\mu,\quad 2r\mu/q<1+\kappa .
\]
\(\delta>0\) 最后取充分小。这样 \(L\le n+m\)。
## 整性及联合节点

仍用 \(i!\) 基。无穷远条件在次数 \(j\ge0\) 的系数除以 \(j!\) 后，来自 \(i>j\) 的项除符号和一次因子外为
\[
 \frac{i!}{j!}\frac{(i-j-1)!(n!)^2}{((n+i-j)!)^2}
 =\frac{\binom ij}{(i-j)\binom{n+i-j}{n}^2}.
\]
故用 \(\operatorname{lcm}(1,\ldots,n+m+1)^3\) 可清全部分母。由 \(D(m+1)-q(L+K)\gg n\) 仍得 \(e^{O(n)}\) 以内的非零整数系数解。

对 \(m-K+1\le j\le L-1\)，取两式系数之差。用[导数插值](gamma_hp_three_zh.md)的 \(N=n+m,R_i\)，当 \(0\le j<i\) 时
\[
 R_i(j)=0,\qquad
 \binom Nj^2 j!R_i'(j)=(-1)^{i-j-1}\frac{(i-j-1)!(n!)^2}{((n+i-j)!)^2}.
\]
这是 \(-[z^{j-i}]f\)，乘 \(j-i\) 后给出另一列。故[差分证明](gamma_hp_krylov_zh.md)的全部导数方程在这段连续节点上成立，包括那些低于或等于 \(m\) 的节点。令 \(l=L-m-1+K,\ k=2m+2-l\)，把节点起点换成 \(m-K+1\)，相应将差分公式中的 \(n\) 换成 \(n+K\)。有
\[
 l>(r-1)k+\Omega(n),\qquad n+K>rk+\Omega(n).
\]
若所有 \(W_i\) 都为零，则 \(B=C=0\)，同时 \(L>m\) 迫使 \(A=0\)。因此仍由额外节点证明 \(H_0\) 的 \(t^r\) 项非零。

## 两端给出的秩

取前 \(d\) 行，\(d\) 为轨道秩。由零点证明，所有满阶子式在零点至少消失 \(qL\) 阶。在无穷远，把 \(q\) 个常数分量列换为 \(H_\infty\) 的各参数系数。这是三角变换，变换及其逆在无穷远有界，因为 \(f,\theta f=O(1/z)\)。新列第 \(i\) 行在无穷远为 \(O(z^{m-K+i})\)，其余列第 \(i\) 行为 \(O(z^{m+i})\)，行号从 0 开始。任取 \(d\) 列至少包含 \(\max(0,q-D+d)\) 个新列，乘逆变换得原满阶子式的次数上界。因此
\[
 qL\le dm+d(d-1)/2-\max(0,q-D+d)K .
\]
取 \(q\delta<\mu-\kappa\)，即得 \(d=D\)。行列式在 1 处的消失阶至多 \(Dm+D(D-1)/2-q(L+K)\)，递推到 \(J=q\delta n+O_r(1)\) 阶就能在 1 取满秩，再令 \(t=-c\) 投影到三列。
## 行列式下界

清参数分母，得到张成三维的整数行 \(a_i\)，\(i\le J\)。有
\[
 |a_i|_\infty\le F^{\mu+2q\delta+o(1)},\qquad
 |a_iY_\infty|\le F^{\mu-\kappa+2q\delta+o(1)}.
\]
第二式可直接在初始 \(H_\infty\) 上施行 \(\mathcal D^i\)。非负次数 \(j\le m-K\) 的系数由卷积式至多 \(j!e^{O(n)}\)，递推并在 1 求值的代价至多 \((O_r(n))^J\)。负次数 \(-v\)，\(v\ge1\) 的系数至多为 \(e^{O(n)}(n+v)^2/v!\)，因为 \(T\) 的第 \(a\) 个系数绝对值至多 \(1/a!\)，而 \(j!/(v+j-1)!\le v/v!\)。递推后逐项乘至多 \((v+J+r)^J\)，总和至多 \(e^{O(n)}n^J\)，可用 \((1+v/n)^J\le e^{Jv/n}\) 求和。

用 \(b\) 与两条辅助行组成非零行列式。由零点整除性，模至少为 \(F^{D\mu/q-\kappa-\delta-o(1)}\)。改用 \(Y_\infty\) 作首列，得
\[
 F^{D\mu/q-\kappa-\delta-o(1)}\le
 |bY_\infty| F^{2\mu+4q\delta+o(1)}
 +F^{1/2+2\mu-\kappa+4q\delta+o(1)}.
\]
取 \(\mu>(r+1)/(2(r-1))\) 后第二项可被吸收，只要 \(\delta\) 充分小。取 \(r\) 充分大，\(\mu=1/2+2/(r-1)\)，\(\kappa=5/(r-1)\)，满足全部严格条件。令 \(\delta\downarrow0\) 再令 \(r\to\infty\)，得下界。上界直接由 \(Y_\infty\) 一致有界得到。

## 最短关系的变化

取 \(D'=xq_n+yn^2q_{n-1},\ E'=xs_n+yn^2s_{n-1}\)。由[加权高度](gamma_hp_half_weight_zh.md)，\(|D'|=F^{3/2+o(1)}\)。精确式 \(D'X_c-E'=-e bY_\infty\) 给出
\[
 |X_c-E'/D'|=F^{-1+o(1)} .
\]
所以对每个固定 \(\lambda>1\)，每个充分大的 \([N,\lfloor\lambda N\rfloor]\) 中必有一次相邻最短关系变化。否则共同有理数在两端的误差指数分别为 \(-1+o(1)\) 和 \(-\lambda+o(1)\)，均以 \(N!\) 为底，矛盾。
