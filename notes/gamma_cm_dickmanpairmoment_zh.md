# 二阶对数矩的精确超越次数

沿用[复共轭](gamma_cm_dickmanpairconj_zh.md)的底域 B、对数 \(z_j\) 和 Schanuel 前提。令
\[
 U(z)=\exp\left(\int_0^\infty e^{-t}((\log t-z)^2-\log^2 t)dt\right)
     =\exp(z^2+2\gamma z).
\]
对任意 k 个下标，考虑 \(U(z_j),U(-z_j)\) 在 \(B(\gamma)\) 上的超越次数。它在 \(\gamma\) 有理时恰为 k，无理时恰为 \(2k\)。因此一侧的 \(U(z_j)\) 总是代数独立。取 \(z=\log2+i\pi\) 就有一个只含两个积分的判据。

## 证明

记 \(t_1,\ldots,t_{2k}\) 为原对数及其共轭，将其扩为全部代数数对数空间 V 的有理基。这些变量代数独立。若 \(\gamma\) 有理，则 \(\exp(2\gamma t_j)\) 是代数数，\(\exp(t_j^2)\) 由 Schanuel 在 B 上代数独立，因为平方项模 V 有理线性独立。

现在假设 \(\gamma\) 无理。考察 \(t_j^2,\gamma t_j\) 模 V 的有理线性关系。每条非平凡关系写成
\[
 \gamma L=Q+A,\qquad
 L=\sum l_jt_j\ne0,\quad Q=\sum q_jt_j^2,\quad A\in V,
\]
系数有理。若存在两条独立关系，则 L 与另一线性式 \(L'\) 非比例。由交叉相乘及唯一分解，L 整除 \(Q+A\)，所以 \(\gamma=c+H\)，其中 c 有理，H 是非零有理齐次线性式。于是 \(HL,HL'\) 都是对角二次式。这不可能。任选 H 中系数 \(h_i\ne0\) 的一个变量，所有 \(j\ne i\) 的混合项给出 \(l_j=-h_j l_i/h_i\)，故 L 至多有一个自由度。

若有一条关系，则 \(\gamma\in B\)。若没有，加入 \(\gamma\) 至多损失一个超越次数。因此 Schanuel 在两种情况下都给出 \(4k\) 个 \(\exp(t_j^2),\exp(\gamma t_j)\) 在 \(B(\gamma)\) 上的超越次数至少 \(4k-1\)。使用乘积与商，换成 \(U(t_j),U(-t_j)\) 只涉及有限次开根。由共轭对称，原来的 \(2k\) 个值必代数独立。

## 还缺的下界

公式只用了 \(\int_0^\infty e^{-t}\log t\,dt=-\gamma\)。若把密度换为 \(c e^{-ct}\)，\(c>0\)，同一证明把 \(\gamma\) 换成 \(\gamma+\log c\)。取 \(c=e^{q-\gamma}\) 便能实现任意有理数 q，积分仍正权且质量为 1。因而要排除秩为 k 的情况，须利用原密度的归一化尺度。
