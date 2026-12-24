# 普通纤维的满秩轨道与指数周期的极限

[Fresán 与 Jossen 的命题 12.8.7](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283)用普通纤维 \(H^1(\mathbb G_m,\{1,z^2\})\) 识别指数动机扩张的非平凡性。[OpenAI 的比较论文](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)在固定直线判据中要求指定行的算术轨道及相容的比较系统。下面考察把普通纤维取极限的做法。

## 一个固定的局部作用

对正有理数 \(z\) 取从 1 到 \(z^2\) 的正实路径以及正向环路。标记路径行记为 \(e\)，环路行为 \(l\)。路径行的普通周期坐标可取为 \((1,2\log z)\)。在二进 Kummer 塔中，路径行按
\[
 \sigma e=e+\kappa_{z^2}(\sigma)l,\qquad \sigma l=\chi_2(\sigma)l
\]
变换。这里取正实的相容二次幂根，\(\chi_2\) 是分圆特征。若 \(v_3(z)=1\)，在固定的 3 处惯性群上，\(\chi_2=1\)，\(\kappa_{z^2}=2\kappa_3\)。这是因为任意 3 进单位的 \(2^n\) 次根都在最大非分歧扩张中，可先在剩余域取根再用 Hensel 引理提升。\(3^{1/2^n}\) 在最大非分歧扩张上有次数 \(2^n\)，由赋值的分母可见，且该扩张已含 \(2^n\) 次单位根。故平移参数恰好遍历 \(2\mathbb Z_2\)。限制到任意固定有限扩域后仍含某个共同的开子群。于是路径行满秩，并且该惯性作用对所有这样的 \(z\) 相同。

## 同一个算术极限可对应任意实数极限

固定任意实数 \(c\)，令 \(N=2^j\)，\(B=\lceil e^N\rceil\)。选正整数 \(u,v\) 均不被 3 整除，满足
\[
 |v-B|\le1,\qquad |u-v\exp((c/2-\log3)/N)|\le 1 .
\]
令 \(z_j=3(u/v)^N\)。则
\[
 v_3(z_j)=1,\qquad 2\log z_j=c+O_c(Ne^{-N}),\qquad
 h(z_j)\le N^2+O_c(N)
\]
其中 \(h\) 为对数高度。此外，在整个绝对伽罗瓦群上
\[
 \kappa_{z_j^2}=2\kappa_3+2^{j+1}\kappa_{u/v}.
\]
故沿给定标记，二进矩阵作用一致收敛到 \(z=3\) 的作用。每个固定张量次数下仍然如此，实比较矩阵的极限却可以带有任意指定的 \(c\)，包括 1。即使任意指定实精度与任意指定有限二进精度，也可通过增大 \(B\) 分别达到。

这不与固定直线判据冲突。该构造分别给出一列不同纤维的实比较与算术作用。要在极限处使用原判据还需要相容的几何呈示，尤其要使选定的算术作用与极限处的比较矩阵属于同一个系统。单凭矩阵逐项收敛和一致的满秩轨道无法证明这一点。

## 二进精度随高度变化

对正有理数 \(z\)，如要求全体伽罗瓦元上的 Kummer 坐标满足
\(\kappa_{z^2}\equiv 2\kappa_3\bmod 2^{j+1}\)，则 \(z/3\) 的正 \(2^j\) 次根被绝对伽罗瓦群固定。令 \(N=2^j\)，于是 \(z/3=(u/v)^N\)，其中 \(u,v\) 互素。若 \(z\) 留在固定正实紧区间且 \(z\ne3\)，则 \(|u/v-1|\ll1/N\)。由 \(|u-v|\ge1\) 得 \(v\gg N\)，故
\[
 h(z)\ge N\log N-O(N).
\]
这一量级可以达到。把上一构造中的 \(B\) 改为 \(\lceil N\log N\rceil\)，实误差为 \(O(1/\log N)\)，对数高度至多为 \((1+o(1))N\log N\)。

[比较论文的实际轨道估计](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)使用 \(m=\lceil\log_2 k\rceil\) 级的轨道检验。若额外要求在这一级与固定的 \(z=3\) 算术作用相同，上面下界给出 \(h(z)\gg k\log k\)。这与同一文中包质量 \(\delta\le1\) 下的 \(1+h+\log k\le\delta k^\alpha,\ \alpha<1\) 不相容。这里全体 Kummer 坐标相同是对本逼近方法加的条件，论文没有要求任意两个纤维的算术作用相同。
