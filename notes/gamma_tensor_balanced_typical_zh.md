# 保持调和消去的平移与典型分母

对[配平的两个形状参数](gamma_tensor_balanced_zh.md)，改用
\[
 W_t f=Wf+f(n+1,n+t)-f(n,n+t)-f(n+1,n)+f(n,n).
\]
因为两个一阶差分在对数均值上都等于 \(1/n\)，仍有 \(W_t1=1,\ W_t\mathbb E\log R=-\gamma\)。写
\(A_d(t)=-W_t\mathbb E P_d(R)\)，\(D_d(t)\) 为既约分母。固定 \(d\sim\alpha n/k,\ \alpha>0\)，让整数 \(t\) 遍历任意长度 \(\asymp n\) 的区间且 \(n+t>0\)。则对比例趋于一的 \(t\)，
\[
 \log D_d(t)=(1+o(1))kd\log(n/d).
\]
以下是待独立核对的推导。

## 高次系数

原公式中的 \(S_j\) 改为
\[
 S_j(t)=S_j+\binom{n+j-1}{j-1}
 \left(\binom{n+t+j-1}j-\binom{n+j-1}j\right).
\]
故 \(A_d(t)\) 是 \(d\) 次多项式。记
\[
 \mathcal P=\{p>4d:\ p\mid\binom{2n-1}{d}\}.
\]
充分大的 \(n\) 时 \(16d^2>2n\)，所以对每个 \(p\in\mathcal P\)，唯一有 \(1\le i\le d\) 使 \(p\mid 2n-i\)，且赋值为一。对任意 \(j\le d\)，\(\binom{2n-1}j\) 的赋值为零或一。

因此 \(p^k A_d(t)\) 为 \(p\) 整系数多项式。其最高次项系数为
\[
 \frac{(-1)^d}{d}\binom{n+d-1}{d-1}
 \binom{n+d-1}d^{k-1}
 \left(\frac{p}{\binom{2n-1}d}\right)^k.
\]
这里 \(p\nmid n+j\) 对所有 \(0\le j<d\) 成立，因为 \(2j+i<4d\)。所以最高项为单位，至多 \(d\) 个剩余类会使分母的 \(p\) 因子损失。

## 平均损失

若区间长度为 \(L\)，损失 \(p\) 因子的参数比例至多 \(d/p+d/L\)。记
\[
 B(t)=\sum_{p\in\mathcal P,\ v_p(D_d(t))<k}\log p.
\]
有 \(\sum_{p\in\mathcal P}\log p=d\log(n/d)+O(d)\)，见[末项素因子](gamma_tensor_binary_scales_zh.md)。对 \(4d<p\le d\log k\) 用素数定理分段求和，得 \(\sum d(\log p)/p=O(d\log\log k)\)。对更大素数直接用 \(d/p\le1/\log k\)，得 \(O(d)\)。所以
\[
 \mathbb E_t B(t)=O(d\log\log k)=o(d\log(n/d)).
\]
对 \(B(t)\) 用 Markov 不等式，得所述典型下界。上界对所有 \(t\) 一致成立，因为各 \(\binom{2n-1}j\) 都整除 \(\binom{2n-1}d\operatorname{lcm}(1,\ldots,d+1)\)，其余分母至多再乘一次该最小公倍数。

## 实误差和例外参数的个数

取 \(0<\epsilon<1/4\)，限制 \(\epsilon n\le t\le2\epsilon n\)。同[配平时的差分恒等式](gamma_tensor_balanced_zh.md)，新增的误差正好是
\[
 n^{-1}\big(\mathbb E(1-R_{n,n+t})^d-\mathbb E(1-R_{n,n})^d\big).
\]
因此一致地有
\[
 d^{-1}\log|A_d(t)-\gamma|=J_+(1+t/n)+o(1),\qquad
 J_+(a)=\sup_{ae^x>1}\{\log(ae^x-1)-x^2/(3\alpha)\}.
\]
理由是正侧指数严格大于 \(J_+(1)\)，负侧指数严格小于 \(J_+(1)\)，主项符号为 \((-1)^d\)。对任意 \(t/n\) 收敛的子列用[端点估计](gamma_tensor_weighted_centers_zh.md)即可得到一致结论。取充分小的固定 \(\alpha\) 后，所有这些指数均为负数。

若 \(\log D_d(t)=O(d)\)，则对每个 \(p\in\mathcal P\) 除去保留全部 \(k\) 次幂的那些，其余均为前述多项式的根。保留的素数对数和为 \(O(d/k)\)。只取 \(2n-d<p<2n\) 的素数，它们都属于 \(\mathcal P\)。由经典素数定理的余项 \(\vartheta(x)=x+O(x/\log^2 x)\)，这些素数的对数和为 \((1+o(1))d\)。每个允许的 \(t\) 若满足 \(\log D_d(t)\le C d\)，就必须在其中总对数至少为 \((1-o(1))d\) 的素数上成为根。另一方面，每个素数对应至多 \(d\) 个这样的 \(t\)，因为区间长度小于 \(p\)。按 \(\log p\) 加权双计数，例外参数至多为 \((1+o(1))d\) 个。

[模素数筛选](verify_gamma_tensor_sieve.py)取 \(k=9,\ldots,14,\ d=\lfloor n/(12k)\rfloor,\ n/8\le t\le n/4\)。合计 4038 个参数，逐一计算那些确定保留的 \(p^k\) 的乘积，全部大于 \(2^{10d}\)。在 \(k=14\) 时，2049 个参数中最小的乘积对数约为 \(6920.2\)。这是所测有限参数的分母下界。
