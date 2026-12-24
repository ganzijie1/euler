# 素数对数的实平移与四十五阶正定检验

记 \(r_p=H_p-\log p\)，\(p\) 为奇素数。在假定 [OpenAI 的 Schanuel 预印本结论](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 时，素数对数代数独立。因此在它们生成的实数子域上可以取域自同构
\(\sigma_p(\log p)=\log p+\log 2\)，固定其他素数对数。这里只使用域运算，不要求与指数函数交换。

用[整数矩阵](gamma_mixed_pair_zh.md)的 \(c_j(r)\) 和 \(32h_j-c_j(r)\)。平移前，对任何固定阶数，当 \(p\) 充分大时两矩阵均正定。这由 \(r_p\to\gamma\) 和正定的开性直接得到。更定量地，若[分辨率推导](gamma_mixed_width_zh.md)成立，则矩阵大小可取 \(\lfloor\exp(\sqrt p)\rfloor\)，因为 \(0<r_p-\gamma<1/p\)，而可行区间的两侧宽度均为 \(\asymp (\log p)/p\)。

平移后，对每个 \(p\ge 513\) 有
\[
 \sigma_p(r_p)\le H_{512}-10\log 2<-1/9.
\]
第一步由 \(H_n-\log n\) 严格递减，第二步只要用 \(2\operatorname{arctanh}(1/3)\) 的前六项。[整数程序](check_gamma_mixed_shift.py)在 \(r=-1/9\) 时计算 \(9c_j\) 的前 45 个顺序主子式。前 44 个严格正，第 45 个负，绝对值为 16300 个二进制位，带符号行列式模 \(1000000007\) 为 \(282091649\)。因参数减小时沿负定方向移动，平移后的 45 阶矩阵有负方向。

以上失效只涉及保持实序的要求。若要利用域作用破坏假设中的等式 \(\gamma=u/v\)，仍须证明某种等式传递。正定性在平移中丢失不能证明该等式传递。
