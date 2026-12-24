# 奇偶截断的首个分离项

取奇素数 \(p,\ m=p^k,\ h=(m-1)/2\)。沿用[偶截断](gamma_quantum_mobius_reverse_zh.md)的 \(I_h,v_h,a_h\)。在 \(x=1/2\) 记
\[
 b_i=-\frac{1}{2\cdot4^i((2i+1)!!)^2},\quad
 B_{m-1}=\sum_{i<m}b_i,\qquad t_{m-1}=\sum_{i<m}(2i+1)b_i .
\]
定义 \(D=z\,d/dz\) 及
\[
 G_q(z)=\sum_{j\ge0}4^j\prod_{l=0}^{j-1}(q-1-2l)^2z^{2j},
 \quad U=G_0,\quad U_1=\left.\partial_qG_q\right|_{q=0}.
\]
则在 \(p\) 进域中
\[
 \lim_{k\to\infty}\frac{B_{m-1}v_h-I_ht_{m-1}}{m a_h b_{m-1}}
 =(U DU_1-U_1 DU-U^2)(1).
\]
对无穷多个 \(p\)，该极限非零，因而左边分子的赋值恰为 \(v_p(a_h b_{m-1})+k+O_p(1)\)。分子在实端趋于 \(C(1/2)>0\)。

## 倒序和差商

记 \(T_q=(q-1)G_q-DG_q\)。偶截断归一化后是 \((G_m,T_m)(1)\)。奇截断归一化后是 \((G_{2m},T_{2m})(1)\)，因为
\[
 b_{m-1-j}/b_{m-1}=4^j\prod_{l=0}^{j-1}(2m-1-2l)^2 .
\]
两组的截断终点分别为 \(h,m-1\)。奇截断往后的级数没有自动终止。因此此处第二组仅按截断理解。对整数 \(q\)，每个乘积至少含 \(\lfloor j/p\rfloor\) 个被 \(p\) 整除的因子，因子再平方。故尾项从 \(j=m\) 起赋值至少 \(2\lfloor m/p\rfloor\)，除以 \(m\) 后仍趋于零。各乘积对 \(q\) 的一阶差商可逐项取极限，因为替换单个因子时，两段乘积至多共损失两个整除层。于是差商极限为 \(U_1 T_0-U(\partial_q T_q)_{q=0}\)，即得公式。

## 四个函数

写 \(x=1/(2z),\ \theta=x\,d/dx,\ W=U/x,\ W_1=U_1/x\)。由
\[
 G_q=1+4z^2(D+1-q)^2G_q
\]
得到
\[
 (\theta^2-x^2)W=-x,\qquad
 (\theta^2-x^2)W_1=-2\theta W .
\]
取 \(\ell=\log x\) 作为微分不定元的原函数，\(\theta\ell=1\)。则 \(Y=W_1+\ell W\) 满足 \((\theta^2-x^2)Y=-x\ell\)。

考虑包含齐次基本矩阵、\(\ell\) 和两列特解 \(W,Y\) 及其 \(\theta\) 导数的 Picard–Vessiot 域，可在形式微分域的扩张中取基本矩阵而保留上述特解。齐次贝塞尔群为 \({\rm SL}_2\)，对数群为 \(\mathbb G_a\)，无公共非平凡商，故这两个块的联合群为直积。固定这两个块的核为两份标准表示中的加法子群。它在第一份上的投影非零。否则 \(W\) 的仿射变换会通过直积群分解。限制到 \({\rm SL}_2\) 后，约化性保证特解仿射空间有不动点，标准表示无不变向量保证该点唯一。交换的对数群也固定它，故产生有理函数特解，与[极点比较](gamma_quantum_mobius_independence_zh.md)矛盾。

该投影因标准表示不可约而满。又 \(\ell\mapsto\ell+c\) 的提升使 \(Y\mapsto Y+cW+\) 齐次解，故核在剪切 \((a,b)\mapsto(a,b-ca)\) 下稳定。相减得到整份第二标准表示，核因而是全部四维平移。故 \(W,\theta W,W_1,\theta W_1\) 在 \(\mathbb C(x)\) 上代数独立。

## 有限处取值

有 \([z^{2j}]U_1=-c_j(2H_{2j}-H_j)\)，其中 \(c_j=((2j)!/j!)^2\)。除以 \((2j)!\) 后只需再用调和数的分母。故 \(1,U,DU,U_1,DU_1\) 满足[全局关系定理的算术条件](gamma_quantum_mobius_global_zh.md)，线性系统唯一有限奇点为零。对其二次单项式连同常数和一次项应用 [Bertrand、Chirskii、Yebbou 的定理 1.1 和注记 1.4](https://www.numdam.org/item/AFST_2004_6_13_2_241_0.pdf#page=6)，得到所需的非零结论。
