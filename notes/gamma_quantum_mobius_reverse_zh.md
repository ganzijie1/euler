# 从收敛级数的末端恢复四个有限处取值

按[七元组](gamma_quantum_mobius_evenodd_zh.md)取 \(x=1/2\)。令 \(a_i=1/(16^i i!^2)\)，置
\[
 I_h=\sum_{i=0}^h a_i,\quad v_h=\sum_{i=0}^h 2i a_i,\qquad
 C_{h-1}=\frac12\sum_{i<h}\frac{a_i}{2i+1},\quad
 M_{h-1}=\frac12\sum_{i<h}\frac{a_i}{(2i+1)^2}.
\]
这些有理数在实数处趋于 \(I,v,C,M\)。固定奇素数 \(p\)，令 \(m=p^k,\ h=(m-1)/2\)，则
\[
 \frac1{a_h}(I_h,v_h,C_{h-1},M_{h-1})
 \longrightarrow (U,-U-DU,-DV/2,V/2)\big|_{z=1}
 \qquad\text{于 }\mathbb Q_p .
\]
右边按[有限处级数](gamma_quantum_mobius_global_zh.md)取值。四个极限在各有限处共同满足的有理多项式关系只有零关系，见[共同关系计算](gamma_quantum_mobius_independence_zh.md)。

## 倒序计算

对 \(0\le j\le h\)，有
\[
 a_{h-j}/a_h=16^j(h^{\underline j})^2
 \longrightarrow 16^j((-1/2)^{\underline j})^2
 =((2j)!/j!)^2=c_j.
\]
这些数的赋值至少为 \(2v_p(j!)\)，因为 \(h^{\underline j}=j!\binom hj\)。倒序后的导数系数 \(2(h-j)\to-1-2j\)，在两个原函数中 \(j\ge1\)，故分母 \(m-2j\) 的赋值恰为 \(v_p(j)\)。因而尾项赋值至少为 \(2v_p(j!)-2v_p(j)\)，一致趋于无穷。逐项取极限即可。

## 一个实端和有限处表现不同的比值

取
\[
 D_h= I_h M_{h-1}- C_{h-1}^2.
\]
实端极限为 \(IM-C^2\)，由正权重和 Cauchy 不等式严格为正。有限处 \(D_h/a_h^2\) 趋于 \(UV/2-(DV)^2/4\)。该式在无穷多个素数上非零，于这些素数处 \(v_p(D_h)=2v_p(a_h)+O_p(1)\)。同样，对上述四个截断的任何非零有理齐次多项式，次数为 \(d\) 时在无穷多个素数上有赋值 \(d v_p(a_h)+O_p(1)\)。

这里两个原函数各省去末项。若保留 \(i=h\)，归一化后分别多出 \(1/(2m)\) 和 \(1/(2m^2)\)，将不再有上述有限极限。
