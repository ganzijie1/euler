# 接近平方尺度的对数与逆矩同时消去

对任意固定 \(0<\epsilon<1/4\)，令 \(m\) 为充分大偶数。取
\[
 L=\lceil m^\epsilon\rceil,\quad A=100L,\quad B=\lceil m^{2+\epsilon}\rceil,\quad D=AB.
\]
可在 \([D,5D/4]\) 内实现整数权重，和为 1，全部素数对数系数和前 \(m\) 个逆矩均为零。两种误差方向都可实现，且
\[
 -\log|\gamma-R|\sim 2\epsilon m\log m,\qquad
 \log\operatorname{den}(R)\asymp D .
\]
故消去阶数可达到下标的任意固定略小于 \(1/2\) 的幂次。

沿用[直接构造](gamma_prevost_cubic_cluster_zh.md)，倍率在 \([A,A+2L+4]\)，行下标在 \(I=[B,1.1 B]\)。初始权重用固定 \(k>(2+2\epsilon)/\epsilon\) 对互异素数，每对在 \([D^{1/k},1.04^{1/k}D^{1/k}]\) 内构造三角形，保证所有素数幂因子小于 \(L\)。对 \(p\le 2L+2\) 用原来的单行几何级数方法。

## 倍率比生成的群

令 \(p>2L+2,\ U=\min(p,m^2),\ \delta=\epsilon/10\)。在 \(\mathbb F_p^\times\) 中由所有不被 \(p\) 整除的允许倍率的比值生成的子群，阶至少为 \(U^{1-\delta}\)。
取固定整数 \(t>4/\epsilon\)，令 \(Y=U^{(1-\delta/2)/t}\)。取整数 \(v\) 靠近 \(100.4 L/Y\) 且 \(p\nmid v\)，因 \(Y=o(L)\)，可使 \([vY,1.01vY]\) 包含于倍率区间。对 \([Y,1.01Y]\) 内各素数 \(l\)，取倍率 \(vl\)。它们两两之比生成的群中，固定分母后可取任意 \(t\) 个素数的乘积作为分子。这些积至多 \(1.01^t U^{1-\delta/2}<p\)，不同多重集合给出不同元素。由素数定理，群阶至少
\[
 \gg_t Y^t/(\log Y)^t\ge U^{1-\delta}.
\]
因此对 \(1\le j<U^{1-\delta}\)，某个倍率对的差 \(a^{-j}-b^{-j}\) 为单位。用[单个矩的插值](gamma_prevost_fivehalves_zh.md)即可实现该阶。

## 较大阶的系数赋值

若 \(U^{1-\delta}\le j\le m\)，必有 \(U=p,\ p\le m^{1/(1-\delta)}\)。记 \(K=m+1\)，\(p^e\le K<p^{e+1}\)。若 \(K/p^e\le p^{1-\delta}/4\)，取 \(k=K\)，否则取 \(k=p^{e+1}\)。于是
\[
 k\le4Kp^\delta,\qquad 4k^2<|I|
\]
对充分大 \(m\) 成立，因 \(2\delta/(1-\delta)<\epsilon\)。
取[局部构造](gamma_prevost_full_moments_zh.md)的 \(k\) 个下标 \(n_i\)。其中至多 \(p^{1-\delta}/4\) 个不被 \(p\) 整除，因为其数目为 \(\lfloor k/p^{\lfloor\log_p k\rfloor}\rfloor\)，增加至 \(p^{e+1}\) 时该数为 1。插值多项式
\[
 \lambda_i(x)=\lambda_i(0)\prod_{l\ne i}(1-n_l x)
\]
的 \(j\) 次系数赋值至少为 \(j-p^{1-\delta}/4\ge3j/4\)，因为每个乘积中至少有这么多个含 \(p\) 因子。用 \(a=100L,b=101L\) 时 \(v_p(a^{-j}-b^{-j})\le j\log_p101<j/2\)。因此除去倍率差后仍为 \(p\) 整，按系数实现指定矩即可。多余的矩无需指定。

## 合并与误差

交换行用的 \(v\) 在 \([B/A,1.05B/A]\) 中选 \(m\) 个不同整数，因 \(B/A\gg m^2\) 足够。取整方法与立方尺度时相同。首项绝对值为 \(D^{-m-2}\exp(2m\log m+O(m))\)。保留项的相对误差为 \(O((18m^2/D)^2)=o(1)\)。尾项至多
\[
 B^m e^{O(m)}(4m/D)^{3m+2}=\exp(-(1+5\epsilon)m\log m+O(m)).
\]
分母结论仍由 \(5D/8<p<D\) 给出。



