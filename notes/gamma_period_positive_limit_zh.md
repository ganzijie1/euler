# 正多项式逼近下对数平移的两个极限

[Fresán 和 Jossen 的指数动机讲义第 12.8 节](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283)把 \(\gamma\) 与一个非平凡扩张联系起来，其中出现了参数对数。[OpenAI 周期预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)研究比较矩阵关系的轨道。下面检验一种把普通对数的平移传递到指数积分的方案。以下为研究推导，待复核。

## 两种逼近

对充分大整数 \(T\) 构造有理多项式 \(P_T(x)\)，在 \([0,1]\) 严格正，次数 \(O(T)\)，系数分子和公共分母均至多 \(e^{O(T)}\)。令
\[
 F_T(s)=T^s\int_0^1 x^s P_T(x)\,dx .
\]
有 \(F_T(j)=j!\) 对 \(0\le j\le M=\lfloor T/\log T\rfloor\) 成立，且在 \(\Re s>-1\) 内的任意紧集上一致满足
\[
 F_T(s)=\Gamma(1+s)+O(e^{-T/2}).
\]
这也给出任意固定阶导数的相同误差。

取 \(T=3^k\) 和 \(T=2\cdot3^k\)，两族都满足上述结论。现对所有有限阶系数作同一个代数替换
\(\log2\mapsto\log2+c,\ \log3\mapsto\log3\)。该替换在采用 Schanuel 预印本的假设下可对整个多项式环定义，对一次项仅需普通对数线性无关性。此处高阶采用形式系数替换，\(c\) 可取有理数。因积分因子是有理函数，替换后的两个极限分别为
\[
 \Gamma(1+s),\qquad e^{cs}\Gamma(1+s).
\]
一次导数给出 \(-\gamma\) 和 \(-\gamma+c\)。

## 构造与误差

先取 \(Te^{-Tx}\) 的 \(10T\) 阶 Taylor 多项式，再将每个系数四舍五入到 \(2^{-10T}\) 的整数倍得到 \(U\)。Taylor 余项至多 \(T(e/10)^{10T+1}\)，加上取整误差仍小于 \(e^{-5T}\)。各系数绝对值至多 \(Te^T+1\)。

对 \(\deg f\le M\) 定义
\[
 \Lambda(f)=\int_0^\infty f(x)Te^{-Tx}\,dx-\int_0^1 f(x)U(x)\,dx .
\]
对 \(0\le j\le M\)，\(\Lambda(x^j)\) 是有理数，分母整除
\(T^M 2^{10T}\operatorname{lcm}(1,\ldots,10T+M+1)\)。
由 \(x^j\le e^{M(x-1)}\) 在 \(x\ge1\) 成立，绝对值至多 \(3e^{-T}\)。

取
\[
 J_l(x)=\frac{(1-x)^{-T}}{l!}
 \frac{d^l}{dx^l}\{x^l(1-x)^{T+l}\}.
\]
由分部积分，这些多项式关于权 \((1-x)^T\) 正交，平方范数为 \(1/(T+2l+1)\)。具体地，莱布尼茨公式给出
\[
 J_l(x)=\sum_{a=0}^l(-1)^a\binom la\binom{T+l}a x^a(1-x)^{l-a}.
\]
其首项为 \((-1)^l\binom{T+2l}l\)，再用分部积分与贝塔积分即得范数。它有整系数，系数绝对值和不超过 \(4^l\binom{T+l}l=e^{o(T)}\)，在 \(l\le M\) 一致成立。

令
\[
 P_T(x)=U(x)+(1-x)^T\sum_{l=0}^M(T+2l+1)\Lambda(J_l)J_l(x).
\]
由正交性可知其前 \(M+1\) 个矩完全正确。公共分母和系数大小满足要求。修正项在 \([0,1]\) 至多为 \(e^{-T+o(T)}(1-x)^T\)，而 \((1-x)^T\le e^{-Tx}\)。结合 \(U\) 的误差即得严格正性。对紧集上的 \(s\)，积分误差由 \(T^{\Re s}\int_0^1x^{\Re s}dx\) 乘 \(e^{-T+o(T)}\) 控制，区间外指数尾亦为 \(e^{-T+o(T)}\)。这证明所列收敛性。

因此仅依靠实正性、精确的低阶矩、系数高度控制和指数收敛，并不能将普通对数的代数平移唯一延拓至该极限。若要用指数动机中特定的比较映射，需要补充一种区分这些逼近的相容性。
