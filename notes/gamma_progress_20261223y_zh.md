# Bessel 尾积分的代数独立性与正则张量子商的限制

本轮尚未证明欧拉常数无理。主要结果是下列研究推导，仍需独立审阅。所用的原函数独立性计算与 Siegel–Shidlovskii 取值定理不依赖 Schanuel 猜想。

## 明确的实数结论

对有理数 \(0\le b\le1\)，定义
\[
 U_b=\int_1^\infty e^{-(1+b^2)x}I_0(2bx)\frac{dx}x.
\]
\(U_0=E_1(1)\)。[单尺度计算](gamma_positive_besselind_zh.md)和[多尺度推导](gamma_positive_besselmany_zh.md)给出全部 \(U_b-U_0\)（\(b>0\)）联合代数独立。不全为零的有理线性组合若系数和为零，则无理性指数为 2。若 \(\gamma\) 有理，单个 \(U_b\) 的无理性指数也必须为 2。若 \(\gamma\) 代数，全部 \(U_b\) 必须联合代数独立。这些必要条件还未被推翻。

[第二列解的加入](gamma_positive_besseljoint_zh.md)进一步给出
\[
 \frac{K_0(2r)}{I_0(2r)}-E_1(r),\qquad r\in\mathbb Q_{>0}
\]
联合代数独立。上面两类差值的独立性来自相同的 \(-\gamma\) 被消去。没有做独创性认定。

## OpenAI 路线中的比较问题

[正则子商分类](gamma_positive_besselregular_zh.md)表明这组指数、Bessel 和一次原函数系统经过有限次张量、直和、对偶、子商后，在无穷远正则的对象只剩对数系统。若子商在有理数上定义，则可在有理函数域内化为对数系统。[平移计算](gamma_positive_besselshift_zh.md)构造了同时平移所有衰减解积分常数的作用，它在每个正则子商上平凡。这个作用改变无穷远的衰减条件。仍缺少[普通周期轨道方法](gamma_openai_period_scope_zh.md)在不规则边界上所需的算术比较。

## 对直接逼近的限制

[四点行列式](gamma_positive_cross_zh.md)给出 Laguerre 逼近最简分母的阶乘量级下界，前 X 个下标允许 \(O(\log X)\) 个例外。[二进圆盘计算](gamma_positive_tree_zh.md)对去修正差分的最简分母给出指数下界，也只留下 \(O(\log X)\) 个可能例外，另有[阶乘下界的计数](gamma_positive_sieve_zh.md)。两项结论均未排除稀疏的无限子列。[双极限构造的 G 函数限制](gamma_quantum_convg_zh.md)适用于具有固定多项式递推的两列表示。
