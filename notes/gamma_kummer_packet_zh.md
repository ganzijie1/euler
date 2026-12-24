# 同一根分支上的嵌入比例与高度

令 \(N\) 趋于无穷，\(K\) 为任意数域，\(z,u\in K^\times,\ z=3u^N\)。假设 \(\delta\) 比例的嵌入 \(\sigma:K\to\mathbb C\) 满足
\[
 |\sigma(u)-1|\le C/N .
\]
这里 \(C\) 固定，且 \(u\) 不是单位根。如果 \(\delta\ge N^{-3/4}\)，则有绝对常数 \(c_0>0\)，对充分大的 \(N\)
\[
 h(z)+\log3\ge c_0 N\delta^2\log N .
\]
其中 \(h\) 为绝对对数高度。结论与扩域次数无关。

## 一个整数多项式

令 \(D=\lceil 64/\delta\rceil\)，
\[
 F_D(X)=\prod_{j=1}^{D-1}(1-X^j)^{D-j},\qquad
 r=D(D-1)/2,\qquad m=\deg F_D=(D^3-D)/6 .
\]
在单位圆上，\(|F_D(X)|\) 等于节点 \(1,X,\ldots,X^{D-1}\) 的范德蒙德行列式绝对值。由 Hadamard 界、最大模原理和倒数多项式，
\[
 |F_D(X)|\le D^{D/2}\max(1,|X|)^m .
\]
在指定嵌入上，由 \(|1-X^j|\le j|1-X|\max(1,|X|)^{j-1}\)，可换成
\[
 |F_D(X)|\le(CD/N)^r\max(1,|X|)^m.
\]
在有限处系数整性给出系数因子 1。将乘积公式用于非零代数数 \(F_D(u)\)，
\[
 m h(u)\ge \delta r\log(N/(CD))-(D/2)\log D.
\]
因 \(D\le65N^{3/4}\)，充分大时 \(\log(N/(CD))\ge(\log N)/5,\ \log D\le\log N,\ \delta(D-1)\ge63\)。故右边至少为 \(5D\log N\)，再由 \(Nh(u)=h(z/3)\le h(z)+\log3\) 即得。

## 对比较参数的限制

在[普通纤维的尝试](gamma_kummer_limit_zh.md)中，若要求 \(N\asymp k\) 且同一个 \(N\) 次根在整个嵌入集合内都选取近 1 的分支，则
\[
 1+h(z)+\log k\le \delta\sqrt k
\]
不可能成立。该式给出 \(\delta\gg(\log N)/\sqrt N\)，而上述下界给出 \(\delta\ll1/(\sqrt N\log N)\)。这计算了高度指数 \(1/2\) 下的障碍。若根分支随嵌入任意改变，或只要求轨道张成相同的空间，这个推导没有给出矛盾。
