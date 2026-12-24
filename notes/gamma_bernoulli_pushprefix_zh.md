# 逐层消去负前缀

取整数 \(s>0,a\)，记 \(\delta=s\gamma-a\)。在
\[
 0<\delta\le1,\quad s\to\infty,\qquad s\delta\log s\to\infty
\]
的条件下，置 \(R=s/\delta,\ X\sim2\sqrt{R\log R}\)。存在固定 \(0<c<C\) 和支撑在 \([cX,CX]\) 上的整数列 \(w\)，满足
\[
 \sum w_n=s,\quad \prod n^{w_n}=1,\quad
 \sum w_n f_n=a,\quad 0\le\sum_{n\le m}w_n\ll s\log X.
\]
这保留了给定的 \(s,a\)。先前[最小支撑结果](gamma_forest_optimal_zh.md)给出最大节点的一阶渐近式。这里还控制最小节点与最大节点的比例。

## 初始列

采用[一次前缀中的正基准](gamma_bernoulli_singlepositive_zh.md)的 \(P_0\)，改取偶整数 \(A\sim X/15\)，\(B\sim X/4\)，\(L\) 为 \([A,2A)\) 内的二次幂，\(j=\log_2 L\)。仍有 \(v,js-v\asymp js\)。记 \(D_n=z^n-z^{2n},\ V_n=D_{n+1}-D_n\)。在 \(P_0\) 上加 \(O(X)\) 倍的 \(V_{\lfloor X/3\rfloor}\)，可将投影余量舍入到 \(O(X^{-3})\)。此时分母整除 \(2L_X\)，故在尺度 \(2X\) 使用[线性部分和界](gamma_bernoulli_linearprefix_zh.md)精确修正。全部修正的部分和绝对值为 \(O(X)\)。

为使初始正项位于所有投影修正之前，若上述线性修正的支撑下端常数过小，需把 \(A\) 再向下移动。具体取固定 \(0<\alpha<\min(1/15,c_0/4)\)，其中 \(c_0\) 是线性修正在尺度 \(2X\) 时相对 \(X\) 的下端，改取偶数 \(A\sim\alpha X\) 及相应的 \(L,j\)，从头插值。这只增大上侧插值极限 \(1/(128\alpha^2\log2)\)，仍有 \(v,js-v\asymp js\)。初始列在 \([A,2A)\) 上的部分和至少为 \(v\)，且
\[
 v/X\asymp\sqrt{s\delta\log R}\longrightarrow\infty .
\]

## 消去高位的负数

把列的部分和看成整数序列，\(\mathbf e_i\) 表示该序列上的单位向量。由[单位分数](gamma_bernoulli_doublepositive_zh.md)公式，
\[
 F(V_n)=1/d_n,\quad d_n=4n(n+1)(2n+1),\qquad
 \operatorname{prefix}(V_n)=-\mathbf e_n+\mathbf e_{2n}+\mathbf e_{2n+1}.
\]
令 \(h=\lfloor n/2\rfloor,\ G=\gcd(d_n,d_h)\)。则
\[
 K_n=(d_n/G)V_n-(d_h/G)V_h
\]
保持质量、乘积与调和投影。因 \(n=2h\) 或 \(2h+1\)，有 \(G\gg n^2\)。例如前者共有因子 \(4h(2h+1)\)，后者共有因子 \(4(h+1)(2h+1)\)。两个乘数均为 \(O(n)\)。向上加 \(K_n\) 会同时增加 \(2n,2n+1\) 两处的前缀，只可能减少 \(n\) 和与之配对的另一处前缀，减少量不超过增加量的常数倍。

从最大下标起，依次处理每对 \(2n,2n+1\)，直到 \(n=A\)。两处若有负数，就加入恰好使二者都非负的最少非负整数倍 \(K_n\)。新减量只作用在较低一层，且因 \(A\) 偶数不会落在 \(A\) 以下。按 \([2^jA,2^{j+1}A)\) 分层，每层每点只收到有界个上一层的修正。层数为固定常数，初始负部为 \(O(X)\)，每次向上取整多付至多 \(O(X)\)。归纳得到最终在底层的总损失仍为 \(O(X)\)，故被 \(v\) 吸收。新支撑下端至少为 \(A/2\)，上端至多多出两个节点。

若只对下方收敛分数使用该结论，可以按[二次前缀](gamma_bernoulli_doublepositive_zh.md)乘一个正整数使 \(1\le s\delta\le4\)。这仍然依赖无穷多个下方逼近，不能据此排除有理性。
