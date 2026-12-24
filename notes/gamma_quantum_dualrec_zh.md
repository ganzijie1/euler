# 伴随矩阵的转移和整数距离分类

固定 \(h=J-1,\ n=0\)。记
\[
 F_J(x)=J!\begin{pmatrix}R_0(x)\\R_1(x)\\R_2(x)\end{pmatrix},\qquad
 \begin{pmatrix}A_J\\B_J\\D_J\end{pmatrix}=\operatorname{adj}F_J(1)
\]
为[显式三列](gamma_quantum_explicit_zh.md)和伴随矩阵。三个大写字母都表示三元行向量。这里保留原始 t 列。结论为
\[
 \left\{\alpha\in\mathbb R:\exists l\in\mathbb Z_{>0},\
 \|\ l\alpha D_J\ \|_{\mathbb Z^3}=O(e^{-\epsilon J})
 \text{ 对某 }\epsilon>0\right\}
 =\mathbb Q+\mathbb Q e^{-1}+\mathbb Q\operatorname{Ein}(1).
\]
到整数格的距离用最大范数。下文不需要右侧三个数的线性独立性。

## 整数性

令 \(M=J!J,\ C=2H_J+H_{J-1}\)。由[精确格基](gamma_quantum_exactbasis_zh.md)，第三列减 C 倍第一列后为整数矩阵。其前两列的二阶子式都被 M 整除。又 \(MC\) 是整数，因此恢复第三列后伴随矩阵的每个元素仍是整数。D 的三个元素都被 M 整除。

## 转移矩阵的有理高度

有 \(F_{J+1}(1)=P_J F_J(1)\)，其中 \(P_J\) 的每个条目是 J 的固定有理函数，对充分大 J 成立。证明时先保留 x。由 Cramer 法则，一个条目是将 \(F_J(x)\) 某行换成下一阶的一行所得行列式除以 \(-Mx^{2J+1}\)。将第二列换成零点余项列乘 \(e^x\)，所有条目在零点至少消失 \(2J+1\) 阶。因此这个比为多项式。

在无穷远，把第二列改为形式余项列。第一列和第三列的次数至多 \(J+1\)，第二列至多 1。因此行列式次数至多 \(2J+3\)，只需计算最高三项。先将第三列统一减去 C 倍第一列。对固定 \(a\ge0\)，在次数 \(J-a\) 处，第一列第零行系数是
\[
 \binom Ja^2 (J-1+a)!/(J-1)!.
\]
修正后的第三列系数还需乘
\(2(H_{J-a}-H_J)+H_{J-1+a}-H_{J-1}-2H_a\)。
它们都是 J 的固定有理函数，对下一阶也一样，因为两阶 C 的差为有理函数。其他行由 \(\mathcal D\) 得到，性质保持。

第二列除以 M 后，所需的有限个最高系数也都是 J 的固定有理函数。事实上在[精确同余证明](gamma_quantum_exactbasis_zh.md)中，对固定 l，求负 l 次项只涉及 \(J-a\le l\)，两个二项式化成 \(\binom J{J-a}\binom{J-1}{J-a-1}\)。外面的 \(J!/M=1/J\)。下一阶额外比值 \(M_{J+1}/M_J\) 仍为有理函数，微分至多两次只需多取两项。于是三个最高项都满足要求。代入 \(x=1\) 得证。

令 \(S_J=\operatorname{adj}P_J\)。伴随矩阵的三行都以右乘 \(S_J\) 从第 J 阶转到下一阶。其条目绝对值和公分母为 \(J^{O(1)}\)。

## 两个指数小的行向量

记 \(f=\operatorname{Ein}(1)\)。在 \(F_J(1)\) 中，用第三列加 \(e^{-1}\) 倍第二列、减 f 倍第一列得到零点余项列。[尺度估计](gamma_quantum_balancedbasis_zh.md)给出
\[
 A_J+fD_J=O(J^{O(1)}XZ),\qquad
 B_J-e^{-1}D_J=O(J^{O(1)}XZ).
\]
这里 \(X=(J! \binom{2J-1}{J-1}) e^{2\sqrt s}\)，
\(Z=M/(J!\binom{2J-1}{J-1})^2\)，故 \(XZ=\exp(-J\log4+O(\sqrt J+\log J))\)。这些就是换列后对应二阶子式的大小。反之 \(\|D_J\|_\infty\gg XY\)，由前两行的归一化二阶子式下界得到。

## 整数距离

右侧任意数在清分母后满足指数逼近，直接由两个行向量估计得到。反过来，设整数行 \(b_J=l\alpha D_J+O(e^{-\epsilon J})\)。那么
\[
 b_{J+1}-b_JS_J=O(J^{O(1)}e^{-\epsilon J}).
\]
左边各有理数的分母为 \(J^{O(1)}\)，故最终恒零。由伴随矩阵可逆，存在固定有理数 a、b、c，使得对充分大 J 有 \(b_J=a A_J+b B_J+cD_J\)。除以 D 的最大范数并比较即得 \(l\alpha=-af+b/e+c\)。
