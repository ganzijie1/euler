# 混合线性形式中收敛修正项的有限处首项

使用[奇偶截断](gamma_quantum_mobius_firstjet_zh.md)与[混合公式](gamma_quantum_mobius_mixed_zh.md)。令
\[
 E_{m-2}=\frac12\sum_{i=0}^{m-2}\frac{b_i}{2i+2},\quad
 R_m= I_h E_{m-2}-C_{h-1} B_{m-1},\qquad
 L=U DU_1-U_1 DU-U^2 .
\]
实端 \(R_m\to IE-CB\)。固定奇素数 \(p,\ m=p^k,\ h=(m-1)/2\)，则
\[
 \lim_{k\to\infty}\frac{2R_m}{m a_h b_{m-1}}
 =\left(U_1 DV-U(4z^2 L+V)\right)\Big|_{z=1}
 \quad\text{于 }\mathbb Q_p.
\]
右边在无穷多个素数上非零。

## 差商

记 \(c_j(q)=[z^{2j}]G_q\)。偶、奇两组的归一化原函数 \(2 C_{h-1}/a_h,\ 2E_{m-2}/b_{m-1}\) 依次为
\[
 \sum_{j=1}^{h}\frac{c_j(m)}{m-2j},\qquad
 \sum_{j=1}^{m-1}\frac{c_j(2m)}{2m-2j}.
\]
前式可补至 \(m-1\)，因中间已有零因子。两个分母的赋值都为 \(v_p(j)\)。差商逐项极限合法，理由与前篇相同，额外损失至多 \(2v_p(j)\) 层。零阶极限为 \(-DV(1)\)，一阶为
\[
 -\left.\left(\sum_{j\ge1}\frac{c_j'(0)}{2j}z^{2j}+V(z)\right)\right|_{z=1}.
\]
由前篇两个微分方程直接得 \(D(4z^2L)=U_1\)，且 \(4z^2L\) 常数项为零。代入行列式差商即得。

## 六个形式级数的代数独立性

前篇证明 \(U,DU,U_1,DU_1\) 代数独立。以下证明可以再加入 \(DV,V\)。沿用 \(W,P=\theta W,W_1\)，记 \(P_*=\theta W_1+W\)。相应的四变量导子为
\[
 \theta W=P,\quad \theta P=x^2W-x,\quad
 \theta W_1=P_*-W,\quad \theta P_*=x^2W_1-P.
\]
记 \(\Delta=WP_*-PW_1\)，故 \(\theta\Delta=xW_1\)。齐次部分为去掉 \(-x\) 的导子 \(\partial_0\)。其基本矩阵由齐次贝塞尔基本矩阵和 \(\ell=\log x\) 构成，第二列变量加上 \(\ell\) 倍第一列变量即变成相同的齐次贝塞尔系统。因此对齐次多项式 \(F\) 满足 \(\partial_0 F=a(x)F\) 时，沿用[多尺度证明](gamma_quantum_mobius_scales_zh.md)中的不变量论证，得到 \(F=c(x)\Delta^k\)。这里齐次群为 \({\rm SL}_2\times\mathbb G_a\)，无非平凡乘法特征。

所需的一次方程为 \(\partial_0 R=x(\alpha W+\beta W_1)\)。在 \(\mathbb C(x,\ell)\) 上改用第二列加 \(\ell\) 倍第一列。若 \(\beta\ne0\)，比较新第二列系数得 \((\theta^2-x^2)b=-\beta x\)；若 \(\beta=0,\alpha\ne0\) 则由第一列得到相同形式。它在 \(\mathbb C(x,\ell)\) 中无解。事实上按 \(\ell=\infty\) 展开，若最高幂为正，其系数满足齐次方程且为非零有理函数，矛盾。若最高幂为零，则得到有理函数特解，亦矛盾。最高幂为负无法产生常数项。

于是四变量多项式中没有非常数的稳定因子。否则归一化最高部分为 \(\Delta^k\)，低一次部分满足 \(\partial_0 R=-kxW_1\Delta^{k-1}\)。依次除去 \(\Delta\) 即归结到上述一次方程。为验证每次都能除去，将新第二列置为常数倍的第一列，在 \(\mathbb C(x,\ell)\) 上只剩一个奇数次齐次不变量，故为零。这里加入 \(\ell\) 后齐次贝塞尔群仍为 \({\rm SL}_2\)。

同理在四个函数生成的有理函数域中，若 \(\theta R=\alpha+\beta xW\)，则分母极点必不存在。若次数大于二，最高两次比较同上。二次部分只能为常数倍的 \(\Delta\)，一次部分便要求解上面的一次方程，故 \(\beta=0\) 且二次项为零。常数项给出 \(\alpha=0\)。按[原函数与迹的论证](gamma_quantum_mobius_independence_zh.md)依次加入 \(DV,V\) 即得六元组的代数独立性。

六个级数连同 1 构成有理微分系统，1 是常点。每个级数的算术条件已在各自的证明中核对。应用 [Bertrand、Chirskii、Yebbou 定理 1.1 与注记 1.4](https://www.numdam.org/item/AFST_2004_6_13_2_241_0.pdf#page=6) 即知首项在无穷多个有限处非零。
