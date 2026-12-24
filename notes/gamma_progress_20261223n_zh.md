# 欧拉常数研究进展｜有理生成函数与素数对数的秩

接续[调和数余项](gamma_progress_20261223m_zh.md)。本轮还没有证明 \(\gamma\) 无理。以下研究推导需要独立复核。

## 舍入模拟与矩条件

[矩条件](gamma_harmonic_moment_rigidity_zh.md)保证收敛且有适当分母限制的调和数修正最终恒定。它可排除一些[有理极限模拟](gamma_harmonic_rational_model_zh.md)，但允许有理常数偏移。

## 消去对数会怎样影响欧拉常数系数

令 \(a_{n,k}\) 是有理权重，考虑
\[
 E_n=\sum_{k\ge1} a_{n,k}(H_k-\log k-\gamma).
\]
若二元生成函数为 \(P(z,t)/Q(z,t)\)，且 \(Q(z,0)=Q(0,t)=1\)，则[有限多个素数对数](gamma_harmonic_rational_weights_zh.md)只能在 \(\sum_k a_{n,k}\) 最终为零时容纳所有行的对数和。[固定多项式幂](gamma_harmonic_power_log_zh.md)还允许实系数，并给出多项式系数递推的判据。

## 无条件的秩估计

若总权重无穷多次非零，令 \(c_{n,p}=\sum_k a_{n,k}v_p(k)\)。[素数首次出现的位置](gamma_harmonic_prime_pivots_zh.md)对每个充分大素数满足按剩余类给出的线性公式，且
\[
 \operatorname{rank}(c_{n,p})_{n\le N}\sim\kappa N/\log N,\qquad \kappa>0.
\]
从每个首次出现新素数的行选取一个代表素数。所有这些行的 \(E_n\) 模代数数至多有一维有理线性关系。任何一个非零关系都会推出 \(\gamma\) 超越，尚未发现这样的关系。

## 使用 Schanuel 预印本的步骤

若采用 [OpenAI 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)的独立性结论，则[前 \(N\) 行的余项超越次数](gamma_harmonic_lucas_log_zh.md)和素数矩阵秩相差至多一，前者也渐近于 \(\kappa N/\log N\)。即使 \(\gamma\) 有理，此渐近式仍成立。要利用这个差距，须确定是否真的少了一维。
