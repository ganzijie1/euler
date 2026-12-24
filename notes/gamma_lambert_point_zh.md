# 单组主特征导数的条件超越次数

采用 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的不等式。对[代数轨迹](gamma_lambert_hull_zh.md)中固定的 \(d\)，可排除一个有限素数集，使得其余素数组成的每个有限集 \(S\) 都有
\[
 \operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(G_S)
 =\min(d,r_d+|S|).
\]
这里计算每组坐标本身的超越次数。与点集闭包相比，每个确定的素数只有其对数能增加超越次数。

素数对数代数独立。从中取有限个，使 \(g\) 在这些对数生成域上的超越次数达到最小。由超越次数加法公式，其余所有对数在这组对数及 \(g\) 生成的域上代数独立。将所取的指标排除即可。

因此 \((g,(\log p)_{p\in S})\) 在 \(X\times\mathbb A^{|S|}\) 上为泛点。对每个固定 \(p\)，加入曲线
\[
 x\longmapsto(f_j(1/p)x^j)_{1\le j\le d}
\]
时，若原像闭包未充满空间，取光滑点的切空间及一个非零湮灭线性形式。该形式作用于曲线的导向量，所得多项式不恒为零，因为各 \(f_j(1/p)>0\) 且次数互异。因此像维数增加一。逐个素数相加便得结论。

特别地，不论 \(\gamma\) 是否有理，去掉 \(d\) 个允许的素数后，前 \(d\) 阶数据已经代数独立。若只去掉一个素数，前两阶数据出现非平凡代数关系当且仅当 \(\gamma,g_2\) 均为代数数。
