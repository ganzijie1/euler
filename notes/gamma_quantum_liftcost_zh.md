# 平方同余所需的最小二次型

取[六项公因数](gamma_quantum_content_zh.md)中的 \(X_i=(a_i,b_i,d_i)^\top,\ j\le i\le j+5\)。在整系数齐次二次型
\[
 P(x,y,z)=u x^2+vxy+w xz+s yz,\qquad (u,v,w,s)\ne0
\]
中，要求存在同一个整数 T，使
\[
 P(X_i)\equiv T b_i^2\pmod{M_i^2}
\]
对全部六项成立。则最小系数高度为 \(M_j^{1/2+o(1)}\)。去掉的两项中 \(y^2\) 可并入 T，\(z^2\) 已自动满足同余。

## 下界

由[六项恢复](gamma_quantum_squarelift_zh.md)，在 \(H_j\) 的整格上，\(P-Ty^2\) 的系数乘某个 \(D\le j^{O(1)}\) 后被 \(M_j^2\) 整除。此处 D 只依赖于阶梯和 j，混合项若用对称矩阵表示可以增乘 2。代入
\[
 x=M_j a-T_j b-C_jM_j c,\quad y=b,\quad z=M_jc
\]
取 \(ab,bc\) 的系数，得到
\[
 M_j\mid D(v-2uT_j),\qquad
 M_j\mid D(s-wT_j-C_j(v-2uT_j)).
\]
若 \((u,v)\ne0\)，则 \(D(v-2uX)\) 是非零一次以下整多项式，在交错阶乘和处模 \(j!\) 消失。若 \((u,v)=0\)，改用 \(D(s-wX)\)。由[交错阶乘和的一次高度下界](gamma_cm_dickmanpairmixedbinary_zh.md)及 \(\log(j!)\sim\log M_j\)，得到所需下界。

## 只用两项的上界

置 \(B=\operatorname{lcm}_{i=j}^{j+5}M_i\)。有 \(M_j\mid B,\ B\mid M_j\prod_{l=1}^5(j+l)^2\)，故 \(B=M_j j^{O(1)}\)。取 \(T_*=T_{j+5}\)。在 \(0\le r,s\le\lfloor\sqrt B\rfloor\) 的整数对中比较 \(s-rT_*\bmod B\)，取一对不同点之差 \((w,s)\) 得
\[
 B\mid s-wT_*,\quad \max(|w|,|s|)\le\sqrt B .
\]
此时 \(P=z(wx+sy)\) 在第 i 阶代入得到
\[
 P(X_i)=M_i c\left[wM_i a+(s-wT_i)b-wC_iM_i c\right].
\]
因 \(M_i\mid T_*-T_i\)，第二项满足要求。为处理 \(C_i\) 的分母，把整个 P 乘以 \(\operatorname{lcm}(1,\ldots,j+5)=\exp(O(j))\)。取 \(T=0\) 即可。这些解的 \(xz\) 项非零，但没有指定非零余数。

## 指定含 x 的二元部分

甚至可以要求 \((u,v)\ne0\)。照上一步取 \(B\mid v-2uT_*\)，高度 \(O(\sqrt B)\)，令 \(P=ux^2+vxy\)，\(T=uT_*^2-vT_*\)。写
\[
 P-Ty^2=u(x+T_*y)^2+(v-2uT_*)(x+T_*y)y .
\]
由于 \(x+T_*y\) 在各阶整格代入后属于 \(M_i\operatorname{lcm}(1,\ldots,j+5)^{-1}\mathbb Z\)，把 P 与 T 同乘该最小公倍数的平方即可满足所有同余。上界不变。

## 实数端的限制

若把一次小误差乘 \(b_j\) 再乘高度 H，只用绝对值估计，要使结果比 \(M_j^2\) 小任意固定多项式因子，可用的 H 至多在 \(\exp((\sqrt2+o(1))\sqrt j)\) 附近。上述高度下界远大于这个量。这个比较只排除依赖逐项绝对值上界的方案，仍允许在实数端做系数之间的消去。
