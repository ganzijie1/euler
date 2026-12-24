# 从 Schanuel 的平移方法到欧拉常数的进展

尚未证明欧拉–马歇罗尼常数 \(\gamma\) 无理。这是研究稿，推导尚未独立审稿，未认定首创性。

## 可以明确指出的缺口

[OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)引言第 160 至 179 行使用相对路径的算术轨道。[周期比较预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)第 2958 至 2984 行的固定直线判据要求同一对象上的比较同构 \(c_U\)、满足轨道张成条件的行 \(e\) 以及代数向量。它排除的是非零代数向量 \(v\) 满足
\[
 e(c_U^{-1}v)=0.
\]
把 \(\gamma=a/b\) 当作反证假设，只给出 \(b\gamma-a=0\)。现有构造若把 \(\gamma\) 换成随 \(D\) 变化的积分 \(I_D\)，只能得到 \(bI_D-a\to0\)。这里构造的每个有限层的 \(I_D\) 是代数数加一个非零且不等于 1 的代数数的对数，由 Hermite–Lindemann 定理可知它本身超越。故在有理假设下也不可能有某个有限层直接给出零值。

## 正反两个检验

1. [一阶上同调](gamma_residue_h1_zh.md)给出可计算的扭类。在一段连续 \(N\) 层上，它的阶恰为 \(p^N\)。[分圆对数投影](gamma_residue_sen_zh.md)在极限中给出非平凡平移，但该二维扩张不是 Hodge–Tate 表示。
2. [Kummer 平移](gamma_residue_affine_zh.md)改用代数端点，获得通常的几何扩张。[全共轭逼近](gamma_residue_allfiber_zh.md)使每个分支都趋向 \(\gamma\)。[有理对照](gamma_residue_rational_limit_zh.md)使每个分支都趋向 \(1/2\)。两种极限都可同时具有全部二进平移、相同的误差上界、相同的高度主项和每层[相同的矩阵像](gamma_residue_norm_zh.md)。逐个伽罗瓦元上的作用仍有区别。检验程序为 [verify_gamma_residue_fiber.py](verify_gamma_residue_fiber.py)。

## 另一路的有限证书

[整数多项式](gamma_residue_lp_zh.md)精确验证了
\[
 0<142-246\gamma\le
 \frac{3942660157691922107336273}{797058328752427087096307700}
 <0.00494652 .
\]
在规定的非负 Bernstein 系数、分层留数和端点条件下，表示次数 241 是最小值。此结论不涉及一般有理逼近的最佳性。[标准库独立检验](verify_gamma_residue_certs.py)不读取 \(\gamma\) 的近似值。需要无穷多个严格正且趋于零的整数线性形式才能沿此路推出无理性。

以上研究说明哪些条件尚不足以推出目标。其他研究和验证程序见[总记录](gamma_central_report_zh.md)。

## 同一个端点塔能否排除有理极限

[同塔的两个显式求和](gamma_residue_same_tower_zh.md)共用同一对数，分别趋于 \(\gamma\) 和 0。进一步，[完整迹相容构造](gamma_residue_coherent_zh.md)固定 \(a_n=(10/17)^{1/2^n}\) 和 \(U_n=1-a_n\)。对任意实数 \(c\)，存在代数数 \(A_n\) 满足
\[
 \operatorname{Tr}_{n/n-1} A_n=A_{n-1},\quad
 N_{n/n-1} U_n=U_{n-1},\quad
 h(A_n)=n\log2+o(1),\quad
 |\log U_n+A_n-c|\le2^{-n^2/2+O(n)} .
\]
其中 \(n\log2\) 是初值为 1 时的高度下界。对照使用给定实数 \(c\) 选择系数，并没有从未知常数中无条件提取有理逼近。[球算术检验](verify_gamma_residue_coherent.py)验证到 \(n=13\)。

[分支计数](gamma_residue_branches_zh.md)说明这一构造中的高精度只发生在很少的嵌入上。针对整段实端点，[差商估计](gamma_residue_sampling_zh.md)又限制了一套系数能达到的精度。现有推导没有同时给出周期比较所需的精度、足够的嵌入质量以及小高度。
