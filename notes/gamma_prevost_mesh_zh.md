# 满足逆矩与对数约束的调和数值间距

固定 \(\lambda>1\)。取整数 \(D\to\infty,\ m\ge1,\ m\log(m+2)=o(D)\)。在整数下标 \(D\le n\le\lambda D\) 上考虑满足
\[
 \sum w_n=0,\qquad \sum w_n v_p(n)=0\ (\forall p),\qquad
 \sum w_n/n^j=0\ (1\le j\le m)
\]
的整数权重。令 \(A(w)=\sum w_n H_{n-1}\)。这些有理数构成非零循环群 \(h\mathbb Z\)，其中 \(h=u/v>0\) 既约，满足
\[
 \log u=O_\lambda(m\log(m+2)),\qquad
 \log v=(\beta(\lambda)+o(1))D,\qquad
 \beta(\lambda)=\left|\bigcup_{k\ge1}(1/k,\lambda/k)\right|.
\]
这里竖线为长度。

## 分子的一个消元界

固定两个相邻整数 \(a,b=a+1,\ b/a<\lambda\)。记
\[
 f(n)=H_{bn-1}-H_{an-1},\quad
 G(n)=n^m f(n),\quad J=[D/a,\lambda D/b]\cap\mathbb Z.
\]
对 \(n,\ldots,n+m+1\in J\)，有 \(\Delta^{m+1}G(n)\in h\mathbb Z\)，由[连续差分权重](gamma_prevost_square_scale_zh.md)得到。先将 \(h\mathbb Z\) 理解为实际像，暂时允许零群。取前 \(m+1\) 个点插值出次数至多 \(m\) 的多项式 \(Q\)，则 \(G(n)-Q(n)\) 在整个 \(J\) 上属于该群，由差分递推可知。

写
\[
 f(n+1)-f(n)=\sum_{l=0}^{b-1}\frac1{bn+l}-\sum_{l=0}^{a-1}\frac1{an+l}=U(n)/V(n),
\]
其中 \(V\) 取全部线性因子的乘积。\(V(-1/b)=0,\ U(-1/b)\ne0\)，因为该极点只出现一次。
对有相邻两点的 \(n\)，多项式
\[
 P(n)=n^m(n+1)^mU(n)-
 V(n)\big(n^m Q(n+1)-(n+1)^m Q(n)\big)
\]
取值属于该群，因为可将 \(Q\) 换回 \(G\)，替换后的值为零。令 \(s=2m+a+b\)，其次数至多 \(s\)。取连续的 \(s+1\) 个节点作插值，可知
\[
 s!b^s P(-1/b)=s!b^s(-1/b)^m(1-1/b)^mU(-1/b)
\]
属于该群，因为各个插值权重乘 \(s!b^s\) 后都是整数。此数是非零整数且绝对值至多 \(\exp(O_\lambda(m\log(m+2)))\)。这就证明群非零及分子界。

## 分母

由总质量为零，所有值的分母都整除 \([D,\lambda D]\) 内整数的最小公倍数。素数定理给出上界指数 \(\beta\)，因为固定 \(\delta>0\) 后只须看 \(p>\delta D\)，此时 \(p^2>\lambda D\)，且可能出现的倍数编号 \(k\) 有界。小素数的贡献至多 \(\delta D+o(D)\)。

反过来取有限个 \(k\) 和各个区间 \((1/k,\lambda/k)\) 内的紧子区间。若 \(p/D\) 落入该子区间，取固定充分大的 \(a,\ b=a+1\)，使 \(b>k\)，且 \(n_0=\lfloor kp/b\rfloor+1\) 及其前 \(m+1\) 个位置均在 \(J\)。在从 \(n_0-m-1\) 到 \(n_0\) 的块里，只有最后一个 \(f(n)\) 的求和区间包含一个 \(p\) 的倍数 \(kp\)。这是因为 \(a n_0<kp\)，且 \(a\) 充分大时 \(a(n_0-m-1)>(k-1)p\)。又 \(b>k\) 保证 \(0<n_0<p\)。故最后的差分对 \(p\) 的赋值恰为 \(-1\)，即 \(p\mid v\)。用素数定理并穷尽这些区间即得下界。
## 单位质量与强制分母

设将总质量改为 1 的权重存在。对 \(\lambda=5/4\) 且 \(D\) 为[平方尺度](gamma_prevost_square_scale_zh.md)时已得到存在性。记一组解的调和数值为 \(R_0\)，\(L={\rm lcm}(1,\ldots,\lfloor\lambda D\rfloor)\)，则所有调和数值恰为
\[
 R_0+h\mathbb Z=\left\{\frac{a+Gk}L:k\in\mathbb Z\right\},\qquad
 a=LR_0,\quad G=Lh\in\mathbb Z.
\]
写 \(\alpha=\lambda-\beta\)。当 \(\lambda=5/4\)，
\[
 \alpha=\sum_{j=1}^3(1/j-5/(4(j+1)))=23/48,\qquad
 \beta=37/48.
\]
对位于间隙 \(\lambda D/(j+1)<p<D/j\) 中的素数，若 \(j\) 固定且 \(D\) 大，每个 \(n\) 的 \(pH_{n-1}\equiv H_j\bmod p\)，因 \(p^2>\lambda D\)。所以 \(p\mid G,\ p\nmid a\)。全部间隙素数的对数和为 \((\alpha+o(1))D\)。故所有单位质量解都有
\[
 \log\operatorname{den}(R)\ge(\alpha-o(1))D,\quad
 \log G=(\alpha+o(1))D,\quad \log\gcd(a,G)=o(D).
\]
## 精度和既约分母之间的交换

对任意 \(0\le t\le\beta\)，选 \(M\mid L\) 与 \(G\) 互素，且 \(\log M=(t+o(1))D\)。确实所有 \(p\mid L\) 且 \(p\nmid G\) 的素数乘积有对数 \((\beta+o(1))D\)，由间隙素数整除 \(G\)、\(\log G\) 上界及高次幂总权重为 \(o(D)\) 得到。逐一选取即可。

令 \(k\) 在使得 \(a+Gk\equiv0\bmod M\) 的剩余类中变化。调和数值形成步长 \(Mh\) 的等差数列，既约分母均整除 \(L/M\)。因此可以在任一给定实数的两侧分别找到距离介于 \(Mh\) 和 \(2Mh\) 之间的值，其
\[
 \log\operatorname{den}(R)\le(\lambda-t+o(1))D,\quad
 -\log|\gamma-R|=(\beta-t+o(1))D
\]
（后一式取目标为 \(\gamma\)）。这一结论也适用于任意实目标，所以仅凭这个精度不能区分有理数与无理数。若要比既约分母倒数更精确，仍需额外的算术信息。
## 平方尺度时分子恰为 1

若 \(D\ge K_\lambda (m+1)^2\)，常数充分大，则 \(u=1\)。由分子界证明中的显式非零整数，\(u\) 的每个可能素因子 \(p\) 都满足 \(p\le C_\lambda(m+1)\)。固定首节中的 \(a,b\)。取小常数 \(\delta>0\)，令 \(P=p^e\) 是不超过 \(\delta D\) 的最大 \(p\) 幂。于是 \(P>\delta D/p\)，可令 \(P/(m+1)\) 超过任意预先给定的常数，且 \(e\ge1\)。

令 \(lP\) 落入 \(((1+\epsilon)bD/a,(\lambda-\epsilon)D)\)，其中固定 \(\epsilon>0\) 使区间非空。取足够小的 \(\delta\) 可同时令 \(b\nmid l\)。令 \(x=lP/b,\ n_0=\lfloor x\rfloor+1\)。在距离 \(x\) 至多 \(m+3\) 的实区间内，\(bn\) 只经过一个 \(P\) 的倍数，\(an\) 不经过任何 \(P\) 的倍数。后者因为 \({\rm dist}(al/b,\mathbb Z)\ge1/b\)。所有相关整数都属于 \(J\)。

于是该处的 \(f(n)\) 在模 \(p^{1-e}\mathbb Z_{(p)}\) 意义下等于常数加 \(\mathbf1_{n\ge n_0}/(lP)\)。常数乘 \(n^m\) 在 \(m+1\) 阶差分中消失。若 \(p\nmid n_0\)，取以 \(n_0\) 为末点的差分块，只有末点贡献跳跃。否则取 \(n_0-1\) 为首点的块，减去跳跃后的常数，只留下首点。两种情况下差分赋值都是 \(-v_p(lP)\le-e\)，故 \(p\mid v\)。由于 \(u,v\) 互素，这排除了全部可能的分子素因子。





