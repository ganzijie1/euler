# 每个矩阵尺寸只需检查一个有理候选

沿用[线性长度判据](gamma_gompertz_linear_test_zh.md)中的 \(T_n(c)\)，令 \(h=w-n,\ D_n=2^{\lfloor3\sqrt n\rfloor}\)。取 \(c_n\) 为分母不超过 \(D_n\) 且最接近 \(p_h/q_h\) 的既约分数，出现平局时任取一个。则
\[
 \gamma\notin\mathbb Q\iff
 2^{\lfloor(13/2)n^{3/2}\rfloor}T_n(c_n)>T_n(0)
 \quad\text{对无穷多个 }n\text{ 成立}.
\]

事实上 \(p_h/q_h\) 是一个 Rayleigh 商。由[全谱端点](gamma_gompertz_shift_law_zh.md)，所有特征值以及这个商到 \(\gamma\) 的距离至多 \(e^{-4.8\sqrt n}\)，对充分大 \(n\) 成立。若 \(\gamma\) 有理，最终它是允许的候选，其他分数与其相距至少 \(D_n^{-2}>2e^{-4.8\sqrt n}\)。故最终 \(c_n=\gamma\)，判据中的不等式最终不成立。若 \(\gamma\) 无理，前篇已给出无穷多个 \(n\) 使全部候选满足该不等式。

进一步，对充分大 \(n\) 以及任意允许候选，若不等式失败，由末子式的比值下界得某个特征值到候选的距离至多 \(O(2^{-6.5\sqrt n})\)。故它距 \(p_h/q_h\) 小于 \(D_n^{-2}/2\)，必为 \(c_n\)。

[纯整数程序](verify_gamma_gompertz_single.py)用连分数选出候选，Hermite 标准形计算最大公因数。在 \(n=4,8,\ldots,32\) 上八次比较均为真。该程序未读取 \(\gamma\) 的数值。
