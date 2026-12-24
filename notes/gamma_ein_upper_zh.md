# 单位根端点的共轭判据

令 \(U\) 为所有虚部为正的单位根，取
\[
 B=\overline{\mathbb Q}\big(e^\alpha,\operatorname{Ein}(\beta):
 \alpha,\beta\in\overline{\mathbb Q},\ \beta\notin U\cup\overline U\big).
\]
这里 \(\overline U\) 表示逐点复共轭。采用 [DLMF 6.2.4](https://dlmf.nist.gov/6.2.E4) 的主支公式，若 \(\xi=e^{i\pi r}\in U,\ 0<r<1\)，则
\[
 E_1(\xi)=\operatorname{Ein}(\xi)-\gamma-i\pi r .
\]

若 \(E_1(\xi),\ \xi\in U\) 在 \(B(\pi,\gamma)\) 上有任意非平凡代数关系，则 \(\gamma,\pi\) 在 \(B\) 上代数独立。特别地，若 \(\gamma\) 为代数数，则这些上半圆的 \(E_1\) 值在 \(B(\pi)\) 上全部代数独立。

证明借鉴 [Krisman 预印本的共轭计数](https://hexagonmath.org/pdf/2612.01939v1#page=3)。取关系涉及的 \(m\) 个不同端点，\(B\) 在复共轭下稳定。由[端点独立性](gamma_ein_value_orbit_zh.md)，对应的 \(2m\) 个整函数值 \(\operatorname{Ein}(\xi),\operatorname{Ein}(\bar\xi)\) 在 \(B\) 上代数独立。对底域中任意有限多个指数参数，可先取它们的有理线性基并清分母。由主支公式与共轭关系，这两组在 \(B(\pi,\gamma)\) 上分别至多贡献 \(m-1\) 个超越次数。因此
\[
 2m\le 2m-2+\operatorname{trdeg}_B B(\pi,\gamma).
\]
这也说明无论欧拉常数是否有理，至多从 \(U\) 中删去一个端点就能得到在 \(B(\pi,\gamma)\) 上的独立族。

## 最小情形

若 \(E_1(i)\) 在 \(B(\pi)\) 上代数，则上述论证立即推出欧拉常数超越。此时还有
\[
 2\gamma=\operatorname{Ein}(i)+\operatorname{Ein}(-i)-E_1(i)-E_1(-i).
\]
但已知的复共轭公式本身含有下半圆端点。还没有得到只含上半圆端点的所需关系。
