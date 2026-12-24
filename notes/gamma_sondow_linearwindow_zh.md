# 在二阶窗口中一次系数已能校正有理项

固定 \(J=2^l\)，整数 \(|B|\le J,\ |T|\le J^2\)，\(a\) 的分母整除 \(\operatorname{lcm}(1,\ldots,18J)\)。在某个绝对常数范围 \(cJ\le j\le C J\)，考虑整数权重
\[
 \sum b_j=B,\quad \prod [j(j+1)]^{b_j}=2^T,\quad
 \sum b_j(6H_j-1/(j(j+1)))\equiv a\bmod1 .
\]
最小最大系数 \(h\) 满足
\[
 J^3 d\ll h\ll J+J^3d,\qquad d=\|6B\gamma+3T\log2-a\|.
\]
对 \(|B|\le J^{2-\epsilon}\) 也成立，常数允许依赖固定的 \(\epsilon>0\)。

## 构造

用[显式构造](gamma_sondow_explicitwindow_zh.md)的 \(A_j,P_j\)。先用 \(B A_J\)，乘积为 \(2^{2lB}\)。若 \(T\) 奇，加入 \(\sum_{j=J}^{2J-1}(e_{2j+1}-e_{2j})\)。剩余二次幂指数为偶数，通过 \(P_j\) 在 \(J\le j<2J\) 平均分摊。如此一范数 \(O(J^2)\)，最大系数 \(O(J)\)。若 \(|B|\) 允许达到 \(J^{2-\epsilon}\)，改用[元组分配](gamma_sondow_fullscale_zh.md)实现权重和，选 \(1/(k+1)<\epsilon/2\)，仍有这两个界。

由积分上界，初始有理项与目标余数相距至多 \(d+O(J^{-2})\)。循环使用 \(P_j-P_{2j}\)，每轮有理项改变 \(\asymp J^{-3}\)，直至相距 \(O(J^{-4})\)，最大系数增加 \(O(J+J^3d)\)。

现在用 \(P_J-P_{J+1}\)。它的有理值绝对值为 \(\asymp J^{-5}\)。事实上按[积分缩放](gamma_sondow_finitewindow_zh.md)，在积分中加入 \(1-xy\) 并用支配收敛得
\[
 I_j-I_{j+1}\sim4c_0 j^{-5}.
\]
常数来自令 \(u=a+b\) 后的 Gamma 积分比值。再加入一个 \(1-xy\) 得二阶差分 \(O(j^{-6})\)，故 \(L_j-L_{j+1}\sim4c_0 j^{-5}\)。因此所需差为 \((1-2^{-4})4c_0J^{-5}(1+o(1))\) 的绝对值。用 \(O(J)\) 次可把余差缩至 \(O(J^{-5})\)。此时所有下标仍小于 \(18J-1\)。应用[一次有理修正](gamma_sondow_linearrepair_zh.md)即可。下界由积分的绝对值估计。

## 两个用途

* 对 \(T=1,a=0\)，若 \(\gamma\) 无理，则对每个固定 \(0<\epsilon<1\)，无穷多个二幂上存在 \(|B|\le J^{2-\epsilon}\)、\(h\ll_\epsilon J^{1+\epsilon}\) 的解。取 \(6\gamma\) 的收敛分母 \(q\)，选最小的 \(J\) 使 \(J^{2-\epsilon}\ge q\)，再用有理网格逼近。若 \(\gamma\) 有理，则高度至少为常数乘 \(J^3\)。
* 采用[OpenAI 二进估计](gamma_sondow_openaiwindow_zh.md)时，可直接取 \(T=2^{\lceil\log_2\sqrt J\rceil}t\)，\(1\le |t|\le J,\ 1\le|B|\le J,\ a=0\)。无条件得到 \(h\le J^{2+o(1)}\)，有理假设下 \(h\ge J^{2-o(1)}\)，无理假设下无穷多个尺度 \(h\ll J\)。证明与原文的二变量抽屉法相同，但可令两个变量的范围都达到 \(J\)。

仍未无条件证明后一组条件下 \(h\ll J^{2-\delta}\) 对某个固定 \(\delta>0\) 在无穷多个尺度成立。
