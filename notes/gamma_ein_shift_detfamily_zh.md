# 行列式的起点平移与完整的局部对数导数

固定素数 p，\(n=p^h\)，令
\[
 R_h(x)=\frac{(p(n+x))_{pn}}{p^n(n+x)_n}
 =\prod_{\substack{0\le j<pn\\p\nmid j}}(pn+px+j).
\]
这是两层[移位矩阵](gamma_ein_shift_log_zh.md)行列式的商。在 \(x\in\mathbb Z_p\) 处，
\[
 \frac{\log_p R_h(x)}{pn}\to
 \frac{\Gamma_p'(px)}{\Gamma_p(px)}.
\]
事实上对非负整数 x 有
\[
 (-1)^{pn}R_h(x)=\frac{\Gamma_p(2pn+px)}{\Gamma_p(pn+px)}.
\]
由连续性扩至 \(\mathbb Z_p\)，取对数差商得到极限。这里的导数也可由[Morita 插值公式](gamma_ein_dworkdirect_zh.md)逐项差商验证。由差商关于基点的一致收敛，整盘上的点值收敛一致。更具体地，Newton 展开的第 j 项差商的赋值下界由 \(v_p(j!)-\lfloor\log_p j\rfloor\) 加上系数赋值得到，即使在 2 处也线性增长。用全部 \(p\) 个剩余类的函数方程可恢复所有 \(\mathbb Z_p\) 上的对数导数。

复端在 x 的任意固定紧集上，取因子的主对数之和，Stirling 公式给出
\[
 \frac{\log R_h(x)}{pn}
 = (1-1/p)(\log(pn)+2\log2-1)+O_{p,x}(1/n).
\]
起点依赖保留在低一阶，
\[
 \log R_h(x)-\log R_h(0)\to(p-1)x\log2.
\]
因为对每项作一次展开，余项总和为 \(O_{p,x}(1/n)\)，而单位下标倒数和趋于 \((1-1/p)\log2\)。这里的实端归一化消去了与 \(\gamma\) 有关的一阶常数。
