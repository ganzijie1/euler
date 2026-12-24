# 三条边界能限制什么样的有理线性变化

令 \(L_p=\log p\)，只取奇素数。设 \(V\) 是所有 \(\gamma^a\prod_p L_p^{b_p}\) 的有理线性张成空间，次数均非负且每个单项式只用有限个素数。对 \(\lambda:V\to\mathbb C\) 施加要求
\[
 u_d(l)=\lambda((\gamma+\log l)^d)
\]
对每个 \(d\) 均满足[三条边界的指数增长界](gamma_bernoulli_oddpoly_zh.md)。则这一要求等价于存在复数 \(c_{a,b}\)，使
\[
 \lambda(\gamma^aL_{p_1}\cdots L_{p_b})
 =c_{a,b}L_{p_1}\cdots L_{p_b}.
\]
这里仍需这些指定值尊重实数中已有的所有有理线性关系。

确实 \(u_d\) 满足次数 \(d+1\) 的混合乘法差分消失，故为 \(P_d(\log l)\)。代入任意 \(l=\prod p_i^{n_i}\)，比较非负整数格上的多项式系数，得 \(c_{d-b,b}=[x^b]P_d(x)/\binom db\)。反过来用[Mellin 极限](gamma_bernoulli_oddmellin_zh.md)即可。

## 一阶极限交换的准确代价

在一阶空间 \(V_1=\operatorname{span}_{\mathbb Q}\{1,\gamma,L_p\}\) 上，限定 \(\lambda(1)=0,\lambda(L_p)=L_p\)。令 \(b_m\) 为距 \(2m^{3/2}\) 最近的奇整数之一，且
\[
 Z_m=2\left(\sum_lF_m(l)\log l-\log b_m\right).
\]
则 \(Z_m\to\gamma\)，且 \(\lambda(Z_m)=Z_m\)。存在这样的 \(\lambda\) 能与此极限交换，当且仅当
\[
 \gamma\notin\mathbb Q^\times+\operatorname{span}_{\mathbb Q}\{L_p\}.
\]
事实上交换要求 \(\lambda(\gamma)=\gamma\)。若 \(\gamma=q+\ell\)，其中 \(q\ne0\) 有理且 \(\ell\) 为上述对数的有理组合，就有矛盾。否则将 \(\gamma\) 和全部 \(L_p\) 固定、把 1 映为零是良定义的，因非零有理数无法等于代数数的对数。这也解释了为何用一阶极限交换作为前提会把无理性预先带入论证。

## 高次同时交换

若再要求 \(\lambda\) 为保持 1 的环同态，且所有 \(L_p\) 被同一实数 \(t\) 缩放，则对每个已知属于定义域的中心化矩极限 \(M_j\)，交换要求 \(\lambda(M_j)=t^j M_j\)。尤其要有 \(\lambda(\gamma)=t\gamma\)，二阶还要求 \(\lambda(\zeta(2))=t^2\zeta(2)\)。三条边界只刻画离散项的增长，未保证这些交换。
