# 有限支撑下清除全部节点分母的下界

[多倍伸缩](gamma_tree_many_repair_zh.md)构造的质量为一，全部 \(1,\ldots,n-1\) 阶倒数矩为零，支撑在 \([1,N]\)，\(N=\lceil n(\log n)^2\rceil+O(n)\)。对满足这些条件的任意有理节点权重，若全部分母整除 \(b\)，则
\[
 \log b\ge n\log n-2n\log\log n-O(n).
\]
这是[偶次矩下界](gamma_inverse_mass_zh.md)的直接变形。取整数权重 \(w_j\) 为原权重乘 \(b\)。对 \(2N/n<p\le n\) 的素数置 \(a=\lfloor N/p\rfloor,\ k=n-1-a\)。则
\[
 b=\sum_{j\le N}w_j\prod_{l=1}^a(1-pl/j)\prod_{l=1}^k(1-l/j).
\]
若 \(p\mid j\)，第一乘积为零。其余情形第二乘积赋值不低于 \(v_p(k!)\)，因为分子为连续整数之积。故
\(v_p(b)\ge n/p-N/p^2-2\)。
对素数加权求和即可。由此，全部节点分母的最佳对数阶数已确定为 \(\Theta(n\log n)\)。最终输出的分母可能更小，此估计没有排除求和时的抵消。
