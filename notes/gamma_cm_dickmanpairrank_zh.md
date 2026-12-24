# 两个指数坐标检测有理线性独立性

本节以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 中的 Schanuel 结论为前提。设
\[
 K=\mathbb Q(e,e^e),\qquad Y(x)=\{\exp x,\exp(ex)\}.
\]
对任意复数族 \(x_j\)，条件 1 推出条件 2。

1. 1 和全体 \(x_j\) 在有理数域上线性独立。
2. 对每个 j 可以从 \(Y(x_j)\) 选出一个数，使所得全族在 K 上代数独立。

这里按下标计数。单个数 x 的情形说，x 无理等价于两个指数中至少一个在 K 上超越。此处无理表示不属于有理数域。

## 有限维估计

给定有限个数，令 \(H=\langle 1,x_1,\ldots,x_m\rangle_{\mathbb Q}\)，\(d=\dim_{\mathbb Q}H,\ r=\dim_{\mathbb Q}(H+eH)-d\)。则
\[
 \operatorname{trdeg}_{K} K(Y(x_j):1\le j\le m)\ge d-1.
\]
首先 \(\dim_{\mathbb Q(e)}\mathbb Q(e)H\le r\)。为此取 \(H+eH\) 模 H 的 r 个代表组成一个基，记其张成为 W。归纳得
\[
 H+eH+\cdots+e^k H\subseteq H+W+eW+\cdots+e^{k-1}W .
\]
若有 l 个 \(\mathbb Q(e)\) 线性独立元在 H 中，其各自乘以 \(1,e,\ldots,e^k\) 得到 \(l(k+1)\) 个有理线性独立元，因为 e 超越。故 \(l(k+1)\le d+kr\)，让 k 趋向无穷即得。取含 1 的基，得到 \(\operatorname{trdeg}_K K(x_j:j)\le r-1\)。

对 \(1,e,x_j,ex_j\) 用 Schanuel，所得参数和指数的总超越次数至少 \(d+r\)。K 贡献至多 2，加入参数再贡献至多 \(r-1\)，即得下界。

## 同时选择

条件 1 意味着任意有限个二元集合的并的超越次数至少为集合个数。以下用归纳说明可同时选取。若某个非空真子族达到等号，先在该子族中选出独立代表。该子族的其余元素在所选代表上代数，扩充底域后剩余子族仍满足下界。若无等号，先在首个集合任选一个在底域上超越的元素，加入底域后其余子族至多损失一个超越次数。单个集合情形直接成立。对可数族取有限选择树的无限分支。一般族可用有限离散空间乘积的紧性，每条有限独立性要求都是闭条件。

单次选择对一般族没有逆命题。取 \(x_1=x_2=x\)，可选使 \(\exp x,\exp(ex)\) 在 K 上代数独立的 x，因为每个非零多项式给出的指数和频率互异，零点至多可数。若只取单个数，逆命题成立，因为对有理 x 两个坐标都是 K 中元素的根式。

## 应用于欧拉常数的正向平移

取[加法极限](gamma_cm_dickmanprimeadditive_zh.md)
\[
 D_n=\gamma-\tfrac12\operatorname{Ein}(-in),\quad n=0,1,\ldots .
\]
因正下标虚部有理线性独立，所有正下标能同时各选一个指数坐标，使所得全族在 K 上代数独立。允许加入零下标后，这种选择存在当且仅当 \(\gamma\notin\mathbb Q\)。正向由 \(1,D_0,D_1,\dots\) 线性独立得到，反向由 \(D_0=\gamma\) 的单点情形得到。

等价地，可以问能否选择坐标 \(y_n\in Y(D_n)\) 及固定 K 的复数域自同构，使 \(y_n\mapsto y_{n+1}\) 对所有非负整数成立，且正下标的所选族代数独立。若全族独立，向负下标再补可数多个独立元，扩为超越基，平移双向序列并固定其余基，再延拓到代数闭包。反之将任何有限关系向前移动一步即可。

正下标的结论只保证每个下标可以取其一。零下标缺少的仍是排除两个坐标同时在 K 上代数。
