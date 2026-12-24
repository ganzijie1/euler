# 在三进合流中固定对数项

取 \(b=3^k,\ d=2\cdot3^{k-1}\)，\(j=d,\ldots,2d-1\)。对 \(M_i=2^i/b\) 使用[有理参数连接常数](gamma_cm_laguerrebetakummer_zh.md)，记其有理部分为
\[
 R_i=\sum_{0<h\le 2^i,\ h\equiv 2^i\bmod b}b/h.
\]
令
\[
 Z_k=\frac1{d^2}\sum_{j=d}^{2d-1}\big((j+d)R_j-jR_{j+d}\big).
\]
则
\[
 Z_k-\tfrac12\log 3-\gamma\sim\frac{2b}{d}\,2^{-d}.
\]
这些参数满足 \(v_3(1/M_i)=k\)，故相应微分方程在 3 处合流。对数项在整个序列上固定。

## 对数的消去

2 模 \(3^k\) 的阶为 d，由 \(v_3(4^{3^m}-1)=m+1\) 归纳即得。因此两个下标 j 和 \(j+d\) 的分圆部分相同，分子对数项被 \((j+d)j-j(j+d)=0\) 消去。对所有可逆剩余类平均时，单位根阶为 3 的两项各得到 \(-1/2\) 的系数，高阶的系数为零。故唯一剩下的对数为 \(-\log(3)/2\)。

实端用 \(H_M-\log M=\gamma+1/(2M)+O(M^{-2})\)。主项为
\[
 \frac{b\,2^{-d}}{2d^2}
 \sum_{i=0}^{d-1}2^{-i}\big(2d+i-2^{-d}(d+i)\big).
\]
括号加权和渐近于 \(4d\)，余项可忽略。

## 约分后的分母

置 \(X=2^{3d-1}\)。在 \(X/2<p\le X\) 中满足 \(p\equiv X\bmod b\) 的素数，只有最后一项的分母可能含 p，且正好一次。其系数的分子不含 p，故
\[
 \log\operatorname{den}(Z_k)\ge
 \sum_{X/2<p\le X,\ p\equiv X\bmod b}\log p .
\]
这里 b 为 \(O(\log X)\)，由算术级数素数定理的 [Siegel–Walfisz 范围](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html)，右侧渐近于 \(X/(2d)\)。即使合并成固定对数，实端精度的负对数只与 d 同阶。
