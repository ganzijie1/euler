# 三列行列式给出的精确整数格

沿用[显式三列](gamma_quantum_explicit_zh.md)，记
\[
 M=(J!)^2/h!,\qquad T=\sum_{i=0}^{2J-1}(-1)^i i!,\qquad C=2H_J+H_h.
\]
对 \(i=0,1,2\)，令 \((q_i^*,p_i^*,t_i^*)=\mathcal D^i(q,p,t)\)。则
\[
 J!\,(q_i^*,p_i^*,t_i^*-Cq_i^*)\big|_{x=1}
\]
是整数格 \(\{(u,v,w)\in\mathbb Z^3:v\equiv Tu\bmod M\}\) 的一组基。

## 第三列的调和数

写 \(q_j=[x^j]q\)。有
\[
 t(x)=\sum_{j=0}^J q_j(2H_j+H_{J+h-j}-2H_{J-j})x^j.
\]
事实上，取 \(l=j+1\)，前文在 \(l>J+1\) 使用的系数公式对每个非对角项同样成立。对下标 \(i\ge l\) 的项，所用恒等式变成
\(\sum_{a=0}^l(i-l+a)!/a!=(i+1)!/((i-l+1)l!)\)。
对角项在 \(e^{-x}p\) 的贡献为 \(-q_j H_l\)。因而
\[
 [x^j]t=q_j H_l+\frac{(-1)^l}{l!}
 \lim_{z\to l}\left(R(z)-\frac{(-1)^j q_j(j+1)!}{z-l}\right).
\]
对去掉极点后的乘积求对数导数就得到公式。

令 \(Q_j=J!q_j\)。它被 \(j+1,\ldots,J\) 的乘积整除，也被 \((J-j)!\) 整除。再由
\[
 Q_j=\binom Jj^2\frac{(J+h-j)!}{h!}
\]
可知 \(Q_j(H_{J+h-j}-H_h)\) 为整数。因此 \(J!(t-Cq)\) 的全部系数为整数。微分算子保持该性质，因为第三列减 C 倍第一列与 \(\mathcal D\) 相容。

## 阶乘同余

写 \(u_j=j!q_j\)，有
\[
 \sum_j(-1)^ju_j z^j
 =[y^h](1+y)^h(1+y-z)^J
 =\sum_{a=0}^h\binom Ja\binom ha(1-z)^{J-a}.
\]
形式级数 \(q\widehat F\) 的第 \(-l\) 项系数为
\[
 (-1)^l l!\sum_j(-1)^j u_j\binom{j+l}l .
\]
将生成多项式代入 \(z=1+y\)，再乘 \((1+y)^l\) 取 \(y^l\) 项。每个非零项要求 \(l\ge J-a\)，因此 \(l!\binom Ja\) 是 \(J!/h!\) 的整数倍。乘以 \(J!\) 后所有负次项系数均是 M 的整数倍。非负次项直接由定义有 \(J!p\) 整系数。

作用 \(\theta-x\) 保持 Laurent 系数的整除性，故三行的 \(J!(p_i^*-q_i^*\widehat F)\) 全部系数都被 M 整除。由于 \(M\mid (2J)!\)，将 \(\widehat F\) 截到 \(2J-1\) 后上述同余仍逐项成立，代入 1 得所需同余。

最后三行的行列式为 \(-M\)，而该格的指数恰为 M，故三行生成整个格。
