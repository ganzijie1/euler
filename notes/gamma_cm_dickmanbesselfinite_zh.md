# 加入有限素数后的变参数下界

对于 \(1\le x\le C m^2\) 的正整数，固定 \(C>0\)，令 \(r_m=S_m(x)/I_m(x)\) 为[贝塞尔截断比](gamma_cm_dickmanbesselroots_zh.md)。可把[实端下界](gamma_cm_dickmanbesseluniform_zh.md)加强为
\[
 \log\operatorname{den}(r_m)\ \ge\
 \tfrac12 m\log m-2m\sum_{p\mid x}\frac{\log p}{p-1}-O_C(m).
\]
特别地，和式一致为 \(o(\log m)\)。取 \(Y=(\log m)^2\)，小素数部分用全部 \(2\le j\le Y\) 求和至多 \(O((\log Y)^2)\)，大素数部分至多 \((\log x)/(Y-1)\)。

## 截断矩阵

取 \(N=\lfloor m/4\rfloor,\ K=4N\)，构造[整矩阵](gamma_cm_dickmanbesselmatrix_zh.md)。写
\(V_m=(I_m,\theta I_m,S_m,\theta S_m)^t\)，在乘矩阵之前取截断。令 \(a/q=r_m\) 既约，取三行矩阵及末行 \((-a,0,q,0)\) 于 x 构成非零整数行列式 J。将第一列换为该矩阵乘 \(V_m(x)\)，得 \(I_m(x)J\)，新列最后一项严格为零。

其余三项作为 x 的多项式均被 \(x^K\) 整除，因为截断没有改变 K 阶以下的系数。乘上
\(D=(m!)^2\operatorname{lcm}(1,\ldots,m)\)
后所有系数均为整数。故
\[
 x^K\mid D I_m(x) J.
\]
对 \(p\mid x\) 满足 \(v_p(x)\ge 2/(p-1)\) 的情形，\(I_m(x)\) 为 p 进单位，因为 \(v_p(j!)<j/(p-1)\) 对正 j 成立，所有非常数项均被 p 整除。唯一可能遗漏的是 \(p=2,v_2(x)=1\)，对应损失至多 \(K\log2\)。于是
\[
 \log|J|\ge K\log x-2m\sum_{p\mid x}\frac{\log p}{p-1}-O(m).
\]
这里最小公倍数对数为 \(O(m)\)。

## 实端

由[矩阵元的逐项估计](gamma_cm_dickmanbesseluniform_zh.md)，记 \(B=\exp(2N\log N+O_C(N))\)，矩阵各元在 x 处至多 B。对 \(0\le i\le N\) 及 \(0\le j\le m\)，行系数与截断系数的乘积在取值后至多
\[
 B (x/N^2)^i(x/N^2)^j e^{O_C(N)}
\]
因为 \(N^{2j}/(j!)^2\le e^{2N}\)，导数和调和数只多出多项式因子。合并后 \(i+j<K\) 的部分全消失，其余部分的模至多
\(B(x/N^2)^K e^{O_C(N)}\)，在 \(x/N^2>1\) 时也成立，因为底数有界且总次数为 \(O(N)\)。按新列展开，利用 \(I_m(x)\ge1\)，得到
\[
 |J|\le q\,B^3(x/N^2)^K e^{O_C(N)}.
\]
与有限处下界比较，\(K\log x\) 完全消去，余下 \(2K-6N=2N\)，证毕。

此处的有限处约束只用了整多项式的精确整除，未对无穷级数作 p 进求和。
