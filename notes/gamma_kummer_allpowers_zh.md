# 任意固定幂次高度下的 Kummer 逼近指数

以下以 [OpenAI 曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 为前提。记其实系数域为 \(K\)。固定有限素数集 \(S\)，\(M\to\infty\) 的全部素因子都在 \(S\) 内。

若 \(x\in K\setminus\mathbb Q\) 为正数，对任意固定 \(\theta>0\)，有
\[
 \boxed{\displaystyle
 \min_{1\le u,v\le M^{1+\theta}}
 |M\log(u/v)-x|=M^{-1-2\theta+o(1)}.}
\]
若 \(\gamma\) 有理，取 \(x=\log3-\gamma\)，上式即给出[固定端点](gamma_kummer_fixedheight_zh.md) \(3(v/u)^M\) 的最佳精度。反之，对任何固定 \(\theta>0\) 和任一固定 \(S\)，若能证明其衰减指数偏离这个值，即足以排除 \(\gamma\) 有理。取 \(x=\gamma\) 时结论的适用条件包括 \(\gamma\in K\setminus\mathbb Q\)，这一点尚不清楚。

## 同时使用多次幂

更一般地，设
\[
 f(M)=\alpha M+\beta+\sum_{i=1}^J c_i M^{-i}+O_J(M^{-J-1})
\]
对任意固定 \(J\ge1\) 成立，系数均在 \(K\) 中，且 \(\alpha\) 无理。则对任意 \(A,\delta>0\)，充分大时所有整数 \(1\le d\le M^A\) 及 \(b\in\mathbb Z\) 都有
\[
 d\,|df(M)-b|>M^{-\delta}.
\]
假设有无穷多个反例，则 \(|b|\ll dM\)。固定 \(J>2A+1\)，取整数向量
\[
 (d M^j,b M^j)_{0\le j\le L}
\]
其中 \(L>J\) 稍后确定。每个有限位取坐标形式，乘积至多 \(\prod_{j=0}^L M^{-2j}\)。在无穷位保留每对的第一项，第二项对 \(j<J\) 保持不变，对 \(j\ge J\) 改取
\[
 M^j b-d\left(\alpha M^{j+1}+\beta M^j+
 \sum_{i=1}^J c_i M^{j-i}\right).
\]
为了容纳 \(M^{L+1}d\)，给原向量另添此单个坐标，在所有位取原坐标形式。它对总乘积至多贡献 \(d\)。所有形式线性独立，系数符合上述定理。

每个 \(j<J\) 的坐标对在各处合计至多贡献 \(O(M^{2A+1})\)。每个 \(j\ge J\) 的坐标对至多贡献
\(M^{-\delta}+O(M^{2A-J-1})\ll M^{-\min(\delta,1)}\)。
取充分大的固定 \(L\)，总乘积为 \(O(M^{-1})\) 或更小，向量高度至多 \(O(M^{L+1+A})\)。由子空间定理，无穷子列上有固定非零有理多项式对 \(P,Q\) 使 \(dP(M)+bQ(M)=0\)。必有 \(Q\ne0\)，故 \(b/(dM)=-P(M)/(M Q(M))\) 的有限极限是有理数，与极限为 \(\alpha\) 矛盾。

## 应用于临界点

取 \(f(M)=(e^{x/M}-1)^{-1}\)，其首项为 \(M/x\)，所需展开来自 Bernoulli 数。令 \(d=u-v\)。只需考察 \(M\log(u/v)\in[x/2,2x]\)，于是 \(d>0,\ v\asymp_x Md,\ d\ll_x M^\theta\)。由中值定理
\[
 |M\log(u/v)-x|\asymp_x\frac{|v-df(M)|}{Md}.
\]
上节立即给出下界。反向取 \(T=\lfloor c_xM^\theta\rfloor\)，\(c_x>0\) 充分小，Dirichlet 逼近给出 \(1\le d\le T\) 和 \(|v-df(M)|\le1/T\)。上节又迫使 \(d\ge M^{\theta-o(1)}\)。于是在高度范围内取得所需上界。
