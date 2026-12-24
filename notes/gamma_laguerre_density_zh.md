# 固定二次次数上限的整数多项式可行密度

给定正整数 \(b\)，问是否存在[整数阶乘基正多项式](gamma_laguerre_cone_zh.md) \(P_+,P_-\)，满足
\[
 B(P_\pm)=\pm b,\quad A(P_\pm)\in\mathbb Z,\quad A(P_+)+A(P_-)=1,\qquad
 \deg P_\pm\le 100 b^2.
\]
记答案为 \(E(b)\in\{0,1\}\)。则其自然密度存在，且
\[
 \lim_{T\to\infty}\frac1T\sum_{b\le T} E(b)=
 \begin{cases}
 1-\sqrt2\pi/5,&\gamma\notin\mathbb Q,\\
 (q-1-2\lfloor q\pi\sqrt2/10\rfloor)/q,&\gamma=p/q\text{ 既约}.
 \end{cases}
\]
因此密度超越、密度无理、序列不最终周期、\(\gamma\) 无理四个条件等价。

令 \(\theta=\pi\sqrt2/10\)。若 \(b\gamma\) 整数，两个严格正的误差都是整数且和为一，不可能。其余情形两个误差只能是 \(\{b\gamma\}\) 和 \(1-\{b\gamma\}\)。按[最低次数渐近式](gamma_laguerre_sharp_zh.md)，对固定 \(\epsilon>0\) 及充分大的 \(b\)，当 \(\|b\gamma\|>\theta+\epsilon\) 必可行，当 \(\|b\gamma\|<\theta-\epsilon\) 必不可行。无理情形用均匀分布，有理情形用有限等距网格，因 \(\theta\) 超越，无边界相等的网格点。故有理情形还给出最终周期性。

对每个 \(b\)，可行性是有限问题。次数固定时，由[积分下界](gamma_laguerre_degree_zh.md)，两多项式的质量有上界，非负多项式的质量等于其加权一范数，从而系数有界。也可直接用实闭域消元对整数线性泛函 \(A,B\) 对应的实多项式约束求出有理系数盒，因 \(0<\gamma<1\) 只需枚举 \(1\le A(P_+)\le b\)。然后枚举整数点，用实根隔离判定正性。

此处只能证明分情形的公式，尚未从有限问题的结构独立确定密度。
