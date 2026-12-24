# 同时保持正核、最优下标与高阶矩独立性

在[整段有理投影](gamma_elliptic_sharprate_zh.md)中取 \(s=\ell,\ n=2^\ell,\ U=\sqrt{n\ell}\)。给定
\[
 e^{-0.9U}\le\gamma-r\le e^{-0.54U},\qquad r\in\mathbb Q,
\]
可进一步要求正核 \(K\) 的高阶积分矩
\[
 J_j=\int_0^\infty t^{2j}K(t)\frac{2t\,dt}{e^{2\pi t}-1},\qquad j>0,
\]
中任意至多 \((1/2-o(1))n/\log n\) 项在模去 \(\mathbb Q+\mathbb Q\gamma\) 后有理线性无关。采用 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 中的不等式时，这些项在 \(\overline{\mathbb Q}(\gamma)\) 上代数独立。可同时对所有充分大的 \(\ell\) 作此选择，并在每组内不超过上述项数时跨组独立。选择的 \(r\) 可随组改变。

## 扰动保持正性

从两个核的凸组合开始。总权重为 1，调和值为 \(r\)，零阶矩 \(J_0=\gamma-r\) 不变。用 \(a_0=1600\) 的节点集 \(I\)，\(m=\lfloor U/40\rfloor\)。选取 \(n/2<p<n\) 中未在这两个核的支撑中作为素因子出现的所有素数。删去的素数至多为 \(O(U)=o(n/\log n)\)，因为每个下标至多含一个这样的素因子。

用[增加一个节点](gamma_elliptic_sharpinterval_zh.md)的公式，记新增节点为 \(u\) 时的向量为 \(v(u)\)，其调和值为 \(T(u)\)。对每个所选 \(p\) 加入
\[
 \epsilon\left(v(p)-\frac{T(p)}{T(m)}v(m)\right)
\]
其中 \(\epsilon>0\) 为充分小的有理数，前文已经保证 \(T(m)\ne0\)。每个向量在 \(t=0\) 的核为 \(O(t^{2m})\)，在无穷处为 \(O(t^{-4})\)。基准核在原点的 \(2m\) 阶首项严格为正，因为凸组合中 \(a_0=1600\) 的系数严格为正。无穷处首项是 \(t^{-2}\)。故扰动核与基准核之比有界，可使整体正性与多项式权重上界均保留。

## 分离素数对数

由[Binet 矩公式](gamma_quantum_bessel_dense_rank_zh.md)，\(J_j\) 是 \(1,\gamma,\log q\) 的有理线性组合，其中 \(q\) 取素数。在所选 \(p\) 处，只有 \(p,2p\) 两个下标贡献，故 \(\log p\) 的系数为
\[
 (-1)^j(1-4^j)p^{2j}\epsilon
 \frac{p^{2m}}{\prod_{i\in I}(p^2-i^2)} .
\]
任意一组不同正阶数与等量素数组成的矩阵可逆，由广义 Vandermonde 行列式即得。前面各组未用到本组的素数，因为前组下标虽可达 \(n\)，其所有下标都是不超过 \(n/2\) 的整数或这些整数的两倍。故跨组矩阵呈分块三角形。

素数对数在模去有理数后有理线性无关。若 \(\gamma\) 是这些对数和 1 的有理线性组合，仅需避开固定有限多个素数。在 Schanuel 假设下，所有素数对数代数独立。若 \(\gamma\) 在其生成域上代数，也只需在基域中预先放入固定有限多个对数即可。两种情况均可用上述矩阵得出结论。

此构造允许精确指定零阶积分与所有有理条件，同时产生数量无界的高阶独立坐标。对 \(\gamma\) 自身仍缺少一个必然增加超越次数的理由。
