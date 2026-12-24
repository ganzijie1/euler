# 任意形式参数的 Gamma 微分秩下界

假设[奇数 ζ 值的代数独立性](https://arxiv.org/html/2612.20550v1#S1)。以下给出一个有限阶版本。令 \(L=\mathbb C((z))\)，\(\mathcal B\) 为[系数域超越次数有限的 Laurent 级数](gamma_twisted_derivations_zh.md)，用 \(\partial\) 表示通常的 z 导数。

取非零 \(g_1,\ldots,g_r\in z\mathbb C[[z]]\)，平方两两不同，令 \(Y_i=\Gamma(1+g_i)\)。对任意非负整数 \(m_i\)，在 \(\Omega_{L/\mathcal B}\) 内以下形式线性独立，
\[
 \omega_{i,k}=d(\partial^kY_i)-
 \sum_{a=0}^k\binom ka\partial^{k-a}(Y_i'/g_i')d(\partial^a g_i),
 \qquad 0\le k\le m_i .
\]
因此
\[
 \operatorname{trdeg}_{\mathcal B}\mathcal B(\partial^k g_i,\partial^kY_i:i\le r,\ k\le m_i)
 \ge \sum_i (m_i+1).
\]
这里 d 是域的 Kähler 微分，区别于 \(\partial\)。

## 把导子合并为一个映射

取含所有奇 ζ 值的超越基。和[系数导子](gamma_twisted_derivations_zh.md)一样，\(\Delta_n\) 只在第 n 个奇 ζ 值上取 \(-n\)，其余基元素取零。定义
\[
 \mathcal V=\prod_{n\ge3,\ n\ {\rm odd}} L\ \big/\ \bigoplus_{n\ge3,\ n\ {\rm odd}}L,\quad
 \Delta(f)=[(\Delta_n f)_n].
\]
任何 \(f\in\mathcal B\) 的全部系数都在有限个超越基元素的代数闭包内，故 \(\Delta\) 为取值于 L 向量空间 \(\mathcal V\) 的 \(\mathcal B\) 导子。即使每个 \(\Delta_n\) 都不是 \(\mathcal B\) 导子，这个商映射仍然给出 \(\Omega_{L/\mathcal B}\to\mathcal V\) 的 L 线性映射。

在此映射下
\[
 \omega_{i,k}\longmapsto [(\partial^k(g_i^nY_i))_n].
\]
这是因为 \(\Delta_n\) 对全部充分大的 n 消去 \(\gamma,\pi\)，且 \(g_i\) 的正阶保证逐项代入为有限计算。像的线性独立性由[指数多项式](gamma_twisted_derivations_zh.md)直接得到。另一方面各 \(\omega_{i,k}\) 都在所列有限组元素的微分张成空间内，故得超越次数下界。

## 具体的嵌套

取 \(g_1=z,\ g_{i+1}=\Gamma(1+g_i)-1\)。这些输入阶数为一，首项系数 \((-\gamma)^{i-1}\) 的绝对值互异。对每个 i 取同一个 m。由于 \(g_1\in\mathcal B\)，其余输入及导数已经出现在前面的输出及导数中。故下界恰为全部输出的数量，所有正次迭代及其各阶导数在 \(\mathcal B\) 上代数独立。

## 对首阶系数的局限

对任意复常数 c，替换为
\[
 H_c(w)=e^{(\gamma-c)w}\Gamma(1+w).
\]
它满足 \(H_c'(0)=-c\)。全部微分形式的证明保持原样，因为 \(\Delta_n\) 对充分大的奇数 n 消去 c。特别取 \(c=1/2\)，输入迭代的绝对值仍逐次递减，上述代数独立性也保持。因此这个秩结论本身允许有理首阶系数。
