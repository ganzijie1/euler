# 从留数整格的逆极限到分圆特征的对数

用[连接同态](gamma_residue_h1_zh.md)的记号。此处把 \(M_{m,n}\) 看成模 \(p^n\) 的指数上的整数值函数，要求每个模 \(p^{m-1}\) 的类中函数值之和为零。因为这是对乘 \(D\) 的映射取对偶后的核。层间采用把每个函数沿指数纤维求和的映射，与前文的膨胀映射方向相反。

## 显式余循环

置 \(q=p^{m-1}\)，令 \(\nu=\sum_{i=0}^{q-1}\delta_i\)，其中 \(\delta_i\) 是点质量。把它投影到每层。前文 \(u_n\) 可取为模 \(p^n\) 上的常函数 \(p^{-N}\) 减去 \(\nu\)，这里 \(N=n-m+1\)。它在每个模 \(q\) 的类上求和为零。因此
\[
 b_n(a)=\nu-a_*\nu,\quad a\in(\mathbb Z/p^n)^\times
\]
代表 \(\kappa_n\)。沿纤维求和时这些函数严格相容。取逆极限，得到 \(G=\mathbb Z_p^\times\) 在
\[
 M=\{\text{有界 }\mathbb Z_p\text{ 值测度，每个模 }q\text{ 的类上质量为零}\}
\]
上的连续余循环 \(b(a)=\nu-a_*\nu\)，其中使用逆极限拓扑。它在更大的全部有界测度空间上是余边界，在 \(M\) 上则非平凡。

## 对数投影

令
\[
 \ell(\mu)=-\frac1{\varphi(q)}\int_{\mathbb Z_p^\times}\log_p x\,d\mu(x).
\]
这是到平凡表示 \(\mathbb Q_p\) 的连续线性映射，因为单位群的质量在 \(M\) 中为零。连续性也可由用局部常函数一致逼近对数看出。直接得到
\[
 \ell(b(a))=\log_p a .
\]
拉回到绝对伽罗瓦群，写 \(\chi_p\) 为分圆特征。由此得到非分裂表示
\[
 \rho(g)=\begin{pmatrix}1&\log_p\chi_p(g)\\0&1\end{pmatrix}.
\]
非分裂是因为平凡系数的每个余边界都为零，而 \(\log_p\chi_p\) 不恒零。

## Sen 算子的限制

该表示经由分圆塔，故在给定基上 Sen 算子就是
\[
 \frac{\log\rho(g)}{\log_p\chi_p(g)}
 =\begin{pmatrix}0&1\\0&0\end{pmatrix}
\]
其中 \(g\) 充分接近 1 且分母非零。由[Sen 判据，习题 15.5.4(3)，第 287 页](https://math.stanford.edu/~conrad/papers/notes.pdf#page=287)，这是非 Hodge–Tate 表示。任意有限扩张上同样如此。作为对比，[Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)在代数端点使用代数簇的相对同调。此处没有得到能把 \(\gamma\) 解释为该表示周期的比较同构。

限制也适用于任意有限维 Hodge–Tate 系数 \(V\) 以及从 \(M\) 到 \(V\) 的连续等变线性投影。所得余循环经由 \(\mathbb Z_p^\times\)，值落在 \(V^{\ker\chi_p}\) 中。这个子表示仍为 Hodge–Tate，在充分小的开子群上由 Sen 算子的半单性分解为整数幂特征。对非零权 \(k\)，交换律给出
\[
 (a^k-1)b(c)=(c^k-1)b(a),
\]
故取 \(a^k\ne1\) 即为余边界。零权部分的连续加法同态只能是对数的向量倍数。若非零，上述二维非 Hodge–Tate 表示就出现在对应扩张的子商中。因此这个投影产生的扩张若要求自身也是 Hodge–Tate，则必分裂，先在开子群分裂后用有限群平均即可。
