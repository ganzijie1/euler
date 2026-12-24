# 保持前面各尺度调和值的逐层分母修正

令 \(N\) 为大偶数，\(d\ge2,\ m\ge1,\ d+m^2\le N\)，整数权重支撑在 \([1,N]\)。记
\[
 h_n=H_n-1/(2n),\quad A_j(w)=\sum_n w_n h_{jn},\qquad
 \|K_w\|_*=\int_0^\infty\left|\sum_n w_n\frac{t^2}{n^2+t^2}\right|
 \frac{2\,dt}{t(e^{2\pi t}-1)}.
\]
任选起始尺度 \(1\le k_0\le m\)。取 \(T\ge100m(d+m^2)\)。存在整数修正 \(z\)，使质量、对数和、前 \(d\) 阶倒数矩及所有 \(A_j,\ j<k_0\) 保持原值。对 \(k_0\le j\le m\)，所有 \(A_j(w+z)\) 的分母共同整除
\[
 Q=\operatorname{lcm}(1,\ldots,\lfloor T\rfloor)
 \prod_{p\le4m^2,\ p\ {\rm prime}}p^{\lfloor\log_p(2mN)\rfloor}.
\]
修正的代价满足
\[
 \|K_z\|_*\le\exp\left(-\frac{\log 2}{2m}T+
 O((d+m^2)\log N)\right),\qquad
 \log(1+\|z\|_1)=O(N+(d+m^2)\log N).
\]
隐常数绝对。这个结论扩展了[单尺度修正](gamma_inverse_repair_zh.md)。

## 一个只在指定尺度留下极点的差分

按递增顺序处理 \(k=k_0,\ldots,m\)。在第 \(k\) 步按降序处理 \(T<P=p^e<kN,\ p>4m^2\)。因 \(N\) 偶，端点 \(kN\) 不会是这些奇素数幂。写
\[
 P=2kB+s,\quad 1\le s<2k,\quad x=s/(2k),\quad
 D=\lfloor B/2\rfloor,\quad a=B-D.
\]
定义集合 \(E=\{r/(2j):1\le j\le k,\ 1\le r<2j\}\)，重复元素只取一次。设
\[
 R(X)=[X(X+1)]^d\prod_{u/v\in E\setminus\{x\}}(vX+u),
\]
其中分数既约。取 \(V_i=e_{2i+2}-e_{i+1}-e_{2i}+e_i\)，令
\[
 Z=\left.\Delta^D(R(i)V_i)\right|_{i=a}.
\]
因 \(2(B+1)\le N\)，支撑合格。每个 \(V_i\) 的质量和对数和均为零。乘上 \(R\) 后，倒数矩变为次数不超过 \(L=\deg R\le2d+k^2<D\) 的多项式。

从调和数定义直接展开得到
\[
 A_j(V_i)=\sum_{r=0}^{2j}\frac{c_r(-1)^{r+1}}{2ji+r},\qquad
 c_0=c_{2j}=1/2,\quad c_r=1\ (0<r<2j).
\]
因为 \(x\) 的既约分母为 \(2k\)，当 \(j<k\) 时全部极点消失。第 \(k\) 行仅留下 \(r=s\)，其符号为正。由差分公式
\[
 A_j(Z)=0\quad(j<k),\qquad
 A_k(Z)=R(-x)\frac{(-2k)^D D!}{\prod_{\ell=0}^D(P-2k\ell)}.
\]
对 \(u/v\ne x\)，非零整数 \(2ku-vs\) 的绝对值小于 \(4k^2\)，故 \(R(-x)\) 是 \(p\) 进单位。又 \(0<\ell\le D<P\) 时 \(v_p(P-2k\ell)=v_p(\ell)\)，故 \(v_p(A_k(Z))=-e\)。

对其余素数 \(q>4m^2\)，分母等差数列中每层 \(q^b\) 至多出现 \(\lfloor D/q^b\rfloor+1\) 次。扣除 \(D!\) 后只可能留下 \(q^b\le P\) 的层。故可加入绝对值至多 \(p/2\) 的整数倍 \(Z\) 消去当前层，不影响任何已处理的层。小素数直接用 \(2jn\le2mN\) 控制。

## 实端代价

核展开成四个 \(R(i)y^2/((i+c)^2+y^2)\) 的带符号项，\(c=0,1,\ y=t,t/2\)。多项式部分经差分消失。两极点的留数绝对值为 \(y|R(-c\pm iy)|/2\)，其中
\[
 |R(-c\pm iy)|\le (4m)^L t^d(1+t)^{L-d}.
\]
按[部分分式估计](gamma_inverse_repair_zh.md)，每个简单极点的差分绝对值至多 \(1/(a\binom BD)\)。积分在 \(t<1\) 用 \(e^{2\pi t}-1\ge2\pi t\)，其余用指数衰减，得到
\[
 \|K_Z\|_*\le 2^{-B}\exp(O((d+m^2)\log N)).
\]
由 \(B>T/(2m)-1\)，总次数和各次乘数均为 \(N\) 的多项式，得所述上界。高度由 \(\|Z\|_1\le4\cdot2^D\max_{a\le i\le B}|R(i)|\) 即得。

[精确分数检验](verify_gamma_bt_binetscales.py)覆盖 33 组尺度、素数和素数幂参数，核对了倒数矩、低尺度零值及指定尺度公式。
