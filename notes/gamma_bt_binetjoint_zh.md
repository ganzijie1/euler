# 多尺度有理修正的指数代价

沿用[分母分离](gamma_bt_binetsplit_zh.md)的记号，固定 \(m,\ 1\le k\le m,\ N\asymp d^2\)，\(d,N\) 均为偶数。对其中第 \(k\) 行的有理格 \(u_k/v_k\)，将差分阶数取为 \(D=Hd\)，其中 \(H=10m+10\)。若 \(|y|\le1,\ y\in(u_k/v_k)\mathbb Z\)，存在支撑于 \([c_m N,N]\) 的整数修正 \(z\)，质量、对数和及前 \(d\) 阶倒数矩为零，满足
\[
 A_j(z)=0\quad(1\le j<k),\qquad A_k(z)=y,\qquad
 \|K_z\|_*\le C_m k^d|y|+e^{-4d\log d},\qquad
 \log(1+\|z\|_1)=O_m(d\log d).
\]
常数允许依赖 \(N/d^2\) 的上下界。

## 用不同次数的差分分开各行

取 \(N_k=N\)，从后向前选偶数 \(N_{j-1}\sim N_j/(64m)\)，直到 \(N_0\)。在 \([1,N_0]\) 用 \(k\) 个整数列
\[
 V_r=\Delta^\ell[i^r(e_{2i}-e_i)]_{i=a},\quad
 r=d,d+2,\ldots,d+2(k-1),\quad
 \ell=Hd,\quad a=\lfloor\alpha d^2\rfloor .
\]
取固定 \(\alpha>0\) 足够小使 \(2(a+\ell)\le N_0\)，并使 \(\theta=H/(2\pi\alpha)\) 满足 \(\sin(\theta/j)\ne0\) 对所有 \(1\le j\le m\) 成立。差分消去对数和及所需倒数矩。

令
\[
 B_r=\frac{\ell!}{\prod_{i=a}^{a+\ell}i}\frac{2r!}{(2\pi)^{r+1}},
 \qquad F(t)=\Im\prod_{i=a}^{a+\ell}(1-\mathrm i t/i)^{-1}.
\]
按[相位估计](gamma_bt_binetrepairphase_zh.md)，各列可整体改变符号，使
\[
 A_j(V_r)/B_r=j^{-r-1}
 \int_0^\infty\!\![F(t/j)-2^{-r-1}F(t/(2j))]
 \frac{(2\pi)^{r+1}t^r}{r!(e^{2\pi t}-1)}\,dt .
\]
这里用 \(A_j(V_r)=-\int K_{V_r}(t/j)\,d\rho(t)\)。密度为形状 \(r+1\)、速率 \(2\pi\) 的 Gamma 密度加总质量 \(O(2^{-r})\) 的余项。故 \(t/d\) 依概率趋于 \(1/(2\pi)\)。在 \(t=O(d)\) 上，乘积模为 \(1+O(1/d)\)，相位为 \(t\sum i^{-1}+O(d^{-2})\)。由 \(|F|\le1\)，得
\[
 j^{d+1} A_j(V_{d+2b})/B_{d+2b}
 \longrightarrow \sin(\theta/j)j^{-2b},\qquad
 \|K_{V_r}\|_*\le 3B_r .
\]
极限矩阵是可逆对角阵乘以节点 \(j^{-2}\) 的 Vandermonde 矩阵。因此实系数可精确实现目标向量 \((0,\ldots,0,y)\)，且 \(\sum_r |c_r| B_r\le C_m k^d|y|\)。又 \(\log B_r=-(H-1)d\log d+O_m(d)\)。

## 取整后逐行精确复原

在每个 \(N_j,\ 1\le j\le k\) 上使用第 \(j\) 行差分格 \(u_j/v_j\)，阶数均为 \(Hd\)。记
\[
 P_0=\prod_{p\le4m^2,\ p\ {\rm prime}}p^{\lfloor\log_p(2mN)\rfloor},
 \quad B=P_0\prod_{j=1}^k u_j .
\]
前篇格估计给出 \(\log B=O_m(d)\)。凡整数权重 \(w\) 支撑在 \([1,N_{j-1}]\)，都有 \(BA_j(w)\in (u_j/v_j)\mathbb Z\)。确实，小素数分母由 \(P_0\) 消去，其余素数幂至多 \(2mN_{j-1}\le N_j/16\)，都整除 \(v_j\)。

将 \(c_r\) 取到最近的 \(B^k\) 倍数。所得各行误差至多 \(e^{-(H-1)d\log d+O_m(d)}\)。依次在第 \(j\) 步用 \(B^{k-j}\) 倍的第 \(j\) 行差分列修正误差。此前所有已用权重均为 \(B^{k-j+1}\) 的倍数，支撑不超过 \(N_{j-1}\)，故误差属于 \(B^{k-j}(u_j/v_j)\mathbb Z\)。末行也成立，因为 \(y\) 本身属于末行格。

按前篇相邻关系取整，复原大小为 \(E\) 的误差所需绝对积分至多
\[
 e^{2d\log d+O_m(d)}|E|+e^{-(H-2)d\log d+O_m(d)}.
\]
这也控制对每个后续行的扰动，因为 \(|A_i(z)|\le\|K_z\|_*/i\) 对零质量零对数修正成立。递推至多 \(m\) 次后，总额外代价至多 \(e^{-4d\log d}\)。各列及所需系数的对数高度均为 \(O_m(d\log d)\)，由 \(B_r\) 及前篇首列值的双向估计得到。

## 分母分离的改进

在前篇选取指定素数集合时，若 \(L_k=\log M_k\) 充分大且 \(L_k\ge C'_m d\)，可以把每行的绝对积分代价改进为
\[
 \exp\{-L_k+O_m(d+L_k/\log L_k)\}+e^{-4d\log d}.
\]
先按前篇处理 \(p^e>N/16\) 的层，再用 \(D=Hd\) 的格选改变量。容斥给出 \(|y|\le\exp\{-L_k+O_m(d+L_k/\log L_k)\}\)。代入本篇的修正界，\(k^d\) 被吸收到 \(e^{O_m(d)}\) 中。逐层处理的 \(e^{-\Omega_m(N)}\) 代价可直接吸收进第二项。

例如固定 \(0<\lambda<1\)，取 \(\log M_k=\lambda d\log d+O_m(\log d)\)。在 \(N\asymp d^2\) 内可以依次选取不相交的素数集合达到这一要求，由素数定理知可供使用的对数总量为 \(\asymp N\)。总修正代价至多 \(e^{-\lambda d\log d+O_m(d)}\)。这里与指定分母倒数之间仍有 \(e^{O_m(d)}\) 的损失。

[积分检验](verify_gamma_bt_binetjoint.py)用精确有理差分对照九个归一化积分，原列的符号因子为 \((-1)^{\ell+r/2}\)。另对三行矩阵计算了四个不同阶数的近似值。
