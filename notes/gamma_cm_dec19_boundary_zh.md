# 从 Schanuel 的局部作用到欧拉常数的实边界

截至 2026 年 12 月 19 日，本轮推导尚未证明欧拉常数无理。以下结果是研究笔记，未经过独立审稿，未判断首创性。

## 要证明的那一步

借鉴 [OpenAI 预印本中的留数与仿射群论证](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)，设
\[
 Y(x)=x\exp(-\operatorname{Ein}(x)),\qquad E(x)=\exp(1-e^{-x}).
\]
实边界值为 \(Y_\infty=e^{-\gamma},\ E_\infty=e\)。若 \(\gamma=a/b\)，则 \(Y_\infty^bE_\infty^a=1\)。所以只需证明以下特定性质。若有整数 \(a,b\) 使这个等式成立，则令 \(Y_\infty\) 作一阶乘法变化而固定 \(E_\infty\) 后，等式仍在一阶成立。因为变化率为 b，此性质会迫使 \(b=0\)。

[素数迭代笔记](gamma_cm_dickmanvertical_zh.md)在函数域中构造了这一乘法方向。到实边界还缺一个比较定理。对 m 个尺度分离共同方向所需的最小极点阶为 \(\sum_{j=1}^m p^j\)。单尺度时，模 p 的普通幂级数恰在第 p 阶失去可解性。改用加法坐标能保留展开，但同一个竖直导子作用为零。[Non-periods 第 8.1 问](https://hexagonmath.org/pdf/2612.01765v2#page=30)也把非正则比较列为待解决方向。

## 可独立检验的部分

[反函数](gamma_cm_dickmaninverse_zh.md)把 \(e^{-\gamma}\) 表为有理级数 g 的实半径。[多尺度定理](gamma_cm_dickmanscales_zh.md)用高阶同余证明了不同正有理尺度的 g 和一阶导数在指定形式级数域上的代数独立性。[对照构造](gamma_cm_dickmancrt_zh.md)同时保持正测度和这些首层同余，却可以让实半径的对数取有理数。因此还需要原微分方程的额外信息。

[有理矩阵判据](gamma_cm_dickmanray_zh.md)从 g 得到实代数数 \(s_m\)。无理性等价于对无穷多个 m，开区间 \((s_m,s_m+2/m^2)\) 含有分母至多 m 的有理数。前 20 阶有 18 次成立，尚无无穷多次成立的证明。

[根次端点](gamma_cm_rootorders_zh.md)给出另一个充分条件。若 \(E_1(1)\) 在代数数、代数数的指数和所列矩形积分生成的域上代数，则 \(\gamma\) 超越。已有趋向 \(E_1(1)\) 的矩形积分序列，所缺的是有限代数关系。

## 额外假设下的限制

[九组等距端点](gamma_cm_ninepairs_zh.md)使用近期 E 函数线性独立性度量。在 \(\gamma\) 有理的假设下，18 个指定实数的共同分母 B 的逼近误差不能沿无穷子列小于 \(B^{-22/9-\epsilon}\)（任取固定正 \(\epsilon\)）。目前的[投影构造](gamma_cm_dickmanproject_zh.md)没有达到这样的精度。

[素数幂选择](gamma_cm_primepowers_zh.md)中同时保留素数对数的结论另用了 Schanuel 命题。前述函数域内的局部计算不需要假定该命题。

