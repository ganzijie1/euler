# 分圆塔给出的完整提升

对奇素数 \(\ell\)，置 \(u(g)=\log_\ell\chi_\ell(g)/\log_\ell(1+\ell)\)。让 \(G_{\mathbb Q}\) 在
\(V=\mathbb Z_\ell+\mathbb Z_\ell\theta\) 上按 \(g(\theta)=\theta-u(g)\) 作用。此处 \((1-\phi)\theta=1\)，\(\phi\) 是独立的系数 Frobenius。这种作用取自分圆特征。

存在 \(G_{\mathbb Q}\) 的连续 \(V(1)\) 值一阶余循环 \(C\)，在 \(\ell\) 外非分歧，满足
\[
 (1-\phi)C=\kappa_\ell.
\]
以下只构造该方程的解，并未识别为 Anderson 特定分支。

## 有限层和相容性

令 \(L_r=\mathbb Q(\zeta_{\ell^{r+1}})\)，其群为 \(\Delta\times\mathbb Z/\ell^r\)，其中 \(\Delta\) 是 Teichmüller 子群，第二个投影为 \(u\bmod\ell^r\)。取 \(K_r=L_r^\Delta\) 和
\[
 y_r=N_{L_r/K_r}(1-\zeta_{\ell^{r+1}}).
\]
这是 \(\ell\) 外的单位，且 \(N_{K_r/\mathbb Q} y_r=\ell\)。在每一层按[局部提升公式](gamma_anderson_local_zh.md)取各个共轭的 \(\ell^r\) 次根 \(z_i\)，调整一项使其乘积为已选的 \(\ell^{1/\ell^r}\)，置
\[
 C_r(g)=\sum_i(\theta-j)\otimes \frac{g z_i}{z_j},
 \qquad j=i+u(g)\bmod\ell^r .
\]
同一置换计算给出余循环与投影公式。在 \(\ell\) 外每个局部点，分圆塔非分歧，对单位开 \(\ell^r\) 次根也非分歧，所以余循环在这些惯性群为零。

每层具有给定投影且满足此分歧限制的解集有限。两解之差是普通 Kummer 余循环，在 \(\ell\) 外赋值均为 \(\ell^r\) 的倍数，故对应类由 \(\ell\) 的指数模 \(\ell^r\) 决定，余边界也有限。取无限相容路径即得整余循环。

## 局部几何限制

在 \(G_{\mathbb Q_\ell}\) 上，\(V\) 经分圆塔分解。其 Sen 算子在 \(1,\theta\) 基上有唯一非对角元 \(-1/\log_\ell(1+\ell)\)，平方为零而自身非零。按[Sen 检验](gamma_residue_sen_zh.md)它在任意有限局部扩域上都不满足 Hodge–Tate 条件。Tate 扭曲只平移特征值，保留了非零幂零部分。因此这个构造产生的一阶扩张无法直接作为光滑代数簇上同调的子商送入比较定理。

另一方面若 \(u=0\)，取 \(C=\theta\kappa_\ell\) 即可。只保留这条平移方向得到普通 Kummer 类。对奇素数 \(\ell\)，在 \(\ell\) 外非分歧的 \(\mathbb Q_\ell(1)\) 值类都是该类的倍数，按有理数模 \(\ell^r\) 次幂取赋值即可证明。因此在固定标量模型中没有第二条独立的一阶方向。

## 两维系数作用的穷尽

在 \(G_{\mathbb Q_\ell}\) 上令 \(\theta\mapsto\theta-u(g)\)，其中 \(u\) 是任意连续加法特征，暂将系数扩到 \(\mathbb Q_\ell\)。这是固定常数 1 且与 \(\phi\) 交换的全部线性作用，因为 \(\phi\) 在 \(V\) 上是一个非平凡的幺幂 Jordan 块。

按局部类域论和 \(\mathbb Q_\ell^\times\) 的分解，\(u=a u_{\rm nr}+b u_{\rm cyc}\) 是非分歧及上述分圆方向的线性组合。对给定的 \(\kappa_\ell\)，存在完整提升当且仅当 \(a=0\)。确实，若写 \(C=B+\theta\kappa_\ell\)，则 \(B\) 的余边界方程右侧对 \(u\) 线性。可减去 \(b\) 倍的分圆解，若 \(a\ne0\)，除以 \(a\) 就与[非分歧障碍](gamma_anderson_local_zh.md)冲突。若 \(a=0\)，分圆解的常数坐标乘以 \(b\) 就给出解。

所以同时要求完整提升和 Hodge–Tate 条件，唯一选择为 \(u=0\)。此结论对全群投影已指定的情形成立。若只预先规定在分圆核上的投影，同样可先减去余边界。这里用到 [Sen 半单性判据](https://math.stanford.edu/~conrad/252Page/handouts/galoisrep.pdf#page=143)。结论限定于这个两维系数模型及其给定的 Frobenius 作用。
