# 阶乘同余格中可达到的逼近精度

设 \(F=n!\)，\(\Lambda_n\) 为[阶乘同余格](gamma_hp_convex_zh.md)。对 \(1<h<2\) 令
\[
 M(h,Z)=\min_{(D,E)\in\Lambda_n,\ 1\le D\le F^h}|DZ-E|.
\]
则对[联合限制](gamma_ein_hp_graded_adelic_zh.md)中的 \(Z=Z_c\)，有
\[
 M(h,Z_c)=F^{2-h+o(1)}.
\]
任何达到极小值的向量都满足 \(D=F^{h+o(1)}\)。

上界来自 \(\Lambda_n\) 的指数 \(F^2\)。将 \(j(Z_c-u_n)\) 模 \(F^2\) 的值放在周长 \(F^2\) 的圆上，取 \(0\le j\le\lfloor F^h\rfloor\)，相邻两点的最小间距至多 \(F^2/(\lfloor F^h\rfloor+1)\)。相减便得到所需向量。

若向量满足上界，\(E=O(F^h)\)。由前文逆矩阵估计有 \(X\le F^{h-1+o(1)}\)，又 \(|W|=|DZ_c-E|/e\)。取 \(\alpha>h-1\)，取 \(0<\sigma<1-\alpha\)。前文行列式给出
\[
 F^{2\alpha+\sigma}\le F^{o(1)}(XF^{\alpha+\sigma}+|W|F^{2\alpha}).
\]
从而 \(|W|\ge F^{\sigma-o(1)}\)。令 \(\sigma\) 从下方趋近 \(2-h\) 得下界。若 \(D\le F^{h-\delta}\) 在某子列成立，则取 \(1<h'<h\) 且 \(h'>h-\delta\)，与 \(M(h',Z_c)\) 的下界矛盾。

## 临界尺度

令 \(G=eE_1(1)\)。如果 \(\gamma\) 有理，取 \(c=\gamma\) 便有 \(Z_c=G\)。在格中始终有向量 \((q_n,s_n)\)，且
\[
 q_n=F\exp(2\sqrt n+O(\log n)),\qquad
 |q_nG-s_n|=F\exp(-2\sqrt n+O(\log n)).
\]
故即使把上述首阶公式形式外推到 \(h=\log q_n/\log F\)，所得两项 \(\sqrt n\) 系数依旧吻合。外推本身并未得到证明。

更直接地，对任意实数 \(Z\) 及整数 \(Q>0\)，圆上抽屉论证无条件给出
\[
 \min_{(D,E)\in\Lambda_n,\ 1\le D\le Q}|DZ-E|
 \le F^2/(Q+1).
\]
在 \(Q=q_n\) 处，试图把这个极小值的下界提高到 \(F\exp((-2+\varepsilon)\sqrt n)\) 对任意固定 \(\varepsilon>0\) 都不可能。若要分辨 \(Z_c\) 和 \(G\)，可加入对某个特定方向的约束。
