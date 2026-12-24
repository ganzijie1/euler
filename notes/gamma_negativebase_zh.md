# 一个负底数幂的判据

令
\[
 L=\overline{\mathbb Q}\big(\{u:e^u\in\overline{\mathbb Q}^{\,\times}\},\{e^a:a\in\overline{\mathbb Q}\}\big).
\]
以下判据采用 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 所述的超越次数命题。对任意实数 x，取
\[
 Z(x)=\exp(x(\log 2+i\pi)).
\]
若 x 有理，Z 是代数数。若 x 无理，则 Z 在 \(L(x)\) 上超越。因此对欧拉常数，证明 \(Z(\gamma)\) 超越、证明它不属于 E 值环的单位群、证明它在 \(L(\gamma)\) 上超越，都与无理性等价。这里用到[单位分类](https://hexagonmath.org/pdf/2611.01208v1#page=2)。单独将 Z 换成 \(e^x\) 没有这种等价性，例如 \(x=\log 2\)。

## 证明

若 Z 在 \(L(x)\) 上代数，则其共轭亦然，故
\(e^{x u},e^{x v}\) 都在该域上代数，其中 \(u=\log 2,\ v=i\pi\)。先取平方的乘积或商再开方即可。将两条关系用到的有限多个代数数对数的有理线性空间取基 \(u,v,u_3,\ldots,u_m\)，将用到的代数指数参数取有理基 \(a_1,\ldots,a_n\)。这些对数与代数参数合起来线性无关，因为非零代数数的指数超越。

由 Schanuel，m 个对数与 n 个 \(e^{a_i}\) 代数独立。记合并的原始线性空间为 W，设在 W 之外加入 \(xu,xv\) 时有理维数增加 r。再次用 Schanuel，超越次数至少 \(m+n+r\)，而上界只有 \(m+n+1\)，故 \(r\le1\)。于是某个非平凡组合
\[
 x(cu+dv)\in W,\qquad c,d\in\mathbb Q
\]
成立。因分母非零，x 属于这些对数生成的代数系数有理函数域。超越次数上界由此降为 \(m+n\)，故 \(r=0\)。

这给出 \(xu=A,\ xv=B\)，其中 A,B 是以诸对数为变量、常数项代数、一次系数有理的仿射多项式。代数独立性将 \(vA=uB\) 提升为多项式恒等式。互素性给出 \(A=qu,B=qv,\ q\in\mathbb Q\)，故 x 有理。

## 不含欧拉常数符号的表达式

令 \(I=\int_0^\infty e^{-t}\log t\,dt\)。则
\[
 Z(\gamma)=\exp\left(-I\left(\int_1^2\frac{dt}{t}
       +4i\int_0^1\frac{dt}{1+t^2}\right)\right).
\]
这只将目标写成积分指数。没有证明此数超越或它不能成为 E 值环的单位。

## 周期域上的版本

用 [Long–Le Blanc 第 1、8 节](https://hexagonmath.org/pdf/2612.01535v1) 的结论和其中依赖的外部输入作前提。记 \(F_1\) 为 1-动机周期和多重 zeta 值生成域的代数闭包，\(\mathcal L\) 为所有非零代数数的对数。则 L 可换成 \(F_1(\exp(\overline{\mathbb Q}))\)。

事实上令 \(a_i\) 如前，相对秩公式给出
\[
 \operatorname{trdeg}_{F_1} F_1(x,e^{a_i},e^{xu},e^{xv})\ge n+r,
\]
其中 r 是 \(xu,xv\) 模 \(\mathcal L+\langle a_i\rangle_{\mathbb Q}\) 的有理秩。这里微分形式均由左边有限个坐标的微分张成。若 Z 在所述扩大域加入 x 后代数，仍有 \(r\le1\)。一次关系推出 \(x\in F_1\)，继而 \(r=0\)，照前面比较 \(vA=uB\) 即可。

记 \(F_{\rm KZ}\) 为全部普通周期生成域的代数闭包。在该域上，对任意 \(x\in F_{\rm KZ}\cap\mathbb R\) 亦有同一结论，因为这时参数全在该域，可直接用该文第 8.3 节的结果。更一般地，若
\(Z\) 代数于 \(F_{\rm KZ}(e^{a_i},x)\)，却超越于 \(F_{\rm KZ}(e^{a_i})\)，则 x 代数于 \(F_{\rm KZ}(e^{a_i},Z)\)，从而也代数于 \(F_{\rm KZ}(e^{a_i},e^{xu},e^{xv})\)，可用第 8.3 节，同样推出 \(x\in\mathbb Q\)，矛盾。剩余情形是 x 不在普通周期代数闭包中但 Z 在加入指数后的域上代数。若用第 8.4 节的 Hypothesis G，也可将其排除。目前不能假定 \(\gamma\in F_{\rm KZ}\)。
