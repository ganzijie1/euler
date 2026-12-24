# Binet 矩行列式的素数分解

令 \(\Delta_r=\det(U_{i+j+1})_{0\le i,j<r}\)，\(\Delta_0=1\)，记 \(c_j=\binom{2j}j\)。由[二次幂处的 Legendre 基](gamma_pade_two_zh.md)立刻有
\[
 v_2(\Delta_r)=-2r-2\sum_{j<r}v_2(c_j).
\]
这是因为从单项式基换到 \(R_j(-t)\) 的三角矩阵对角元为 \(c_j\)，新矩阵乘 4 后行列式为奇单位。

对奇素数，令 \(d=(p-1)/2,\ r=Ld+a,\ 0\le a<d,\ b=\min(a,d-a)\)，定义
\[
 g_p(j)=1+v_p(2j+1),\qquad
 E_p=d\sum_{j<L}(g_p(j)+2v_p(c_j))
 +(2a-d)_+ g_p(L)+2a v_p(c_L).
\]
则
\[
 v_p(\Delta_r)\ge -E_p,\qquad
 v_p(\Delta_r)=-E_p\iff v_p(\Delta_b)=0.
\]
这里 \(2b\le d\)，所以 \(\Delta_b\in\mathbb Z_p\)。对 \(p=3,5\) 总是取等号。

## 证明

采用[稀疏矩](gamma_pade_all_blocks_zh.md)及多项式基
\(t^iR_j(Y)\)，其中 \(Y=(-1)^d t^d,\ 0\le i<d,\ i+jd<r\)。换基行列式的赋值为
\(d\sum_{j<L}v_p(c_j)+a v_p(c_L)\)。

对于稀疏矩 \(\mathcal V\)，两列 \((i,j),(i',j')\) 的配对仅在 \(i+i'=d-1,\ j=j'\) 时非零，此时为
\[
 -(-1)^d/(p(2j+1)).
\]
原矩 \(\mathcal U\) 仅增加 \(p\) 进整项。所有 \(j<L\) 的行都有配对，最后 \(j=L\) 有 \((2a-d)_+\) 行有配对。把每个有配对的行乘 \(p^{g_p(j)}\)，则模 \(p\) 每行只留下配对处的一个单位。未配对部分正是 \(j=L,0\le i<b\)。它的剩余方阵通过 \(\mathcal W=\mathcal U-\mathcal V\) 求值。对 \(p\ge5\)，[周期性](gamma_pade_all_blocks_zh.md)给出
\[
 \mathcal W(t^{i+i'}R_L(Y)^2)\equiv U_{i+i'+1}\pmod p ,
\]
因为 \(i+i'+1\le2b-1<d\)。当 \(p=3\) 时根本没有未配对行。因此归一化后模 \(p\) 行列式等于 \(\Delta_b\) 乘一个单位。

## 同时清分母的整数和增长率

将上述 \(2^{2r+2\sum v_2(c_j)}\) 与所有奇素数处 \(p^{E_p}\) 相乘得 \(M_r\)。则 \(M_r\Delta_r\) 为正整数，且
\[
 \log M_r=(4\log2+o(1))r^2 .
\]
这里是一个可用的公分母，尚未证明约分后的分母也有此主项。

事实上 \(p\le 4\sqrt r\) 的总贡献为 \(O(r^{3/2}\log r)\)，因为 \(v_p(c_j)\le \log_p(2j)\) 对 \(j>0\) 成立。更大的奇素数有 \(2L+1<p\)，于是
\(E_p=r-d\|r/d\|\)，其中 \(\|\cdot\|\) 是到整数的距离。\(p>4r+1\) 时为零。由素数定理，先截去 \(p<\varepsilon r\)，再令 \(\varepsilon\to0\)，得到
\[
 \lim r^{-2}\log M_r
 =\int_0^4(1-(x/2)\|2/x\|)dx
 =2\int_{1/2}^\infty\frac{t-\|t\|}{t^3}dt
 =2\sum_{k\ge0}\left(\frac1{k+1/2}-\frac1{k+1}\right)=4\log2.
\]
倒数第二步是分部积分。

[比较测度](gamma_pade_binet.md#a-comparison-measure-with-an-explicit-norm)把 \(\Delta_r\) 夹在 \(\prod_{j<r}(2j)!(2j+1)!/(8\cdot16^{2j})\) 及其 \(2^{-r}\) 倍之间。故
\[
 \log(M_r\Delta_r)=2r^2\log r+(2\log2-3+o(1))r^2.
\]
[核对程序](check_gamma_pade_gram.py)检查至 \(r=48\)，1149 个奇素数组合中有 18 个严格超过赋值下界，例如 \(r=16,p=43\) 时多出两次。
