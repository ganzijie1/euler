# 闭路矩的局部整格

取奇素数 \(p\ge5\)，记 \(e=p-1,\ y=(x^e-1)/p,\ s=\lfloor n/e\rfloor\)。对所有顶点为正有理 p 单位的闭路，取其未归一化矩向量 \((\sum x^k)_{-1\le k\le n}\) 的 \(\mathbb Z_p\) 线性包 \(\Lambda\)。对任意候选向量，以 \(\mathcal L\) 表示按其坐标对相应 Laurent 多项式取值的线性泛函。则该向量属于 \(\Lambda\) 当且仅当以下各项都是 p 整。

1. \(\mathcal L(x^a\binom yj)\)，其中 \(-1\le a\le e-2,\ j\ge0,\ a+ej\le n\)。
2. \(\mathcal L(T_s(y))/p^{s+1+v_p(s!)}\)，其中
\[
 f(y)=\log_p(1+py),\quad
 b_j=\Delta^j f(0),\qquad
 T_s(y)=\sum_{j=1}^s b_j\binom yj .
\]

## 为什么只多一个对数检验

设 Laurent 多项式 P 在所有闭路上的和均 p 整。由长度 1,2,3 的闭路可知，\(P(x)\bmod\mathbb Z_p\) 在有理 p 单位上给出乘法群到 \(\mathbb Q_p/\mathbb Z_p\) 的同态。由连续性及稠密性可延拓到 \(\mathbb Z_p^\times\)。阶与 p 互素的单位根映到零。其余部分由 \(x\mapsto\log_p(x^e)\) 同构于 \(p\mathbb Z_p\)，后者的连续同态由生成元 p 的像决定。故对某个 \(c\in\mathbb Q_p\)，
\[
 P(x)-c f(y)\in\mathbb Z_p\quad(x\in\mathbb Z_p^\times).
\]
反之此条件足够，因为比值沿闭路相乘为 1。

把 P 按模 e 的幂分为 \(x^a P_a(y)\)，每个 \(P_a\) 为多项式。对全部 e 次单位根作投影，除 \(a=0\) 外均要求 \(P_a\) 在 \(\mathbb Z_p\) 上取整值，而 \(a=0\) 只需 \(P_0-cf\) 取整值。这里 y 可遍历全部 p 进整数。由差分展开，多项式整值等价于其二项式基系数 p 整。

## 对数差分的精确阶

对所有 \(j\ge1\)，有
\[
 v_p(b_j)=j+v_p((j-1)!).
\]
从差分的积分公式得到形式恒等式
\[
 b_j=(-1)^{j-1}p^j(j-1)!
 \int_{[0,1]^j}(1+p(t_1+\cdots+t_j))^{-j}dt .
\]
该积分意为按 p 的形式幂级数逐个单项式作有理积分。每个总次数 l 的单项式只损失 \(\sum v_p(l_i+1)\le l/(p-1)\) 层，故收敛且常数项外均被 p 整除。形式公式本身可先把 p 换成充分小的实参数得到，再比较系数。

因此 \(f=\sum b_j\binom yj\) 一致收敛，等式先在非负整数成立再用稠密性。由 \(P_0\) 次数至多 s，余项整值恰要求 \(v_p(c)\ge-s-1-v_p(s!)\)，且 \(P_0-cT_s\) 整值。这样得到闭路整格的全部对偶生成元。有限自由模上取双对偶即得结论，亦可由 Smith 标准形逐坐标验证。

## 素数与截断阶数同阶时

将[闭路目标](gamma_cm_dickmanpairwalk_zh.md)代入 \(\mathcal L(x^k)=M_k\)。固定 s 为正整数，令 \(p\to\infty,\ s=\lfloor n/(p-1)\rfloor\)。则最小的 \(d\ge0\) 使 \(p^d(M_k)\in\Lambda\) 是 \(s+1\)。

确实，模 p 计算有
\[
 \mathcal L(T_s)\equiv
 \sum_{j=1}^s\frac{(-1)^{j-1}}j\mathcal L((x^e-1)^j)
 \equiv-H_s\pmod p .
\]
这是因为 \(\mathcal L(x^{ie})\) 对固定 \(i\ge1\) 被 p 整除，且由差分公式 \(b_j/(p^jj!)\equiv(-1)^{j-1}/j\)。固定有理数 \(H_s\) 对充分大 p 为单位。第二项检验恰要求 \(s+1\) 层。第一项中 \(j\le s\) 时，由 \(v_p(M_k)\ge-1\) 至多要求 \(j+1\) 层。唯一可能的 \(j=s+1\) 来自 \(a=-1\)，此时所有 \(M_{ie-1}\) 均 p 整，因为分母中的 \(c+ie-1\equiv c-i-1\) 对固定 i 及充分大 p 为单位。故局部指数精确。

这给真实整数闭路的长度提供必要条件。局部充分性只在允许任意 p 进系数及任意有理 p 单位顶点时成立，不包含非负性和全局高度约束。


