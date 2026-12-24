# 一阶 Witt 方程在完整局部群上的提升障碍

这是对[Anderson 一阶方程](gamma_anderson_zh.md)的一项模型检验。必须区分系数 Frobenius 和 Galois 作用。以下只考察要求 Galois 群在 Witt 系数上通过剩余域自然作用的模型。

令 \(G=G_{\mathbb Q_\ell}\)，\(H=\ker\chi_\ell\subset G\)，\(u:G\to\mathbb Z_\ell\) 为非分歧加法特征，算术 Frobenius 取值 1。取 \((1-\phi)\theta=1\)，在 \(W[1/\ell]\) 中置
\[
 V=\mathbb Q_\ell+\mathbb Q_\ell\theta,\qquad
 g(\theta)=\theta-u(g).
\]
在 \(V(1)\) 上还要乘以分圆特征。则不存在连续 \(G\) 一阶余循环 \(C\) 使
\[
 (1-\phi)C|_H=\kappa_\ell|_H .
\]
即便允许 \(C\) 先取值在全部 \(W[1/\ell](1)\)，只要在全群满足 \((1-\phi)C=\kappa_\ell\)，它也必逐点落在 \(V(1)\) 而不可能存在。

## 不能提升的直接证明

写 \(C=b+\theta a\)。余循环等式为
\[
 a(gh)=a(g)+\chi_\ell(g)a(h),\qquad
 b(gh)=b(g)+\chi_\ell(g)b(h)-u(g)\chi_\ell(g)a(h).
\]
因 \(a-\kappa_\ell\) 在分圆核上为零，它通过分圆像分解。在该阿贝尔群上，选一个作用不为 1 的元素与任意元素交换即可证明这个余循环为余边界。减去 \(V(1)\) 中相应余边界，可令 \(a=\kappa_\ell\)。

选 \(M\ge0\) 使 \(\ell^M C\) 在基 \(1,\theta\) 下整值，取 \(r>M\)。限制至次数 \(\ell^r\) 的非分歧扩张 \(K_r\) 的绝对群 \(G_r\)。此时 \(u\equiv0\bmod\ell^r\)，所以 \(\ell^M b\bmod\ell^r\) 在该子群上给出普通 Kummer 类
\[
 B_r\in H^1(G_r,\mu_{\ell^r})=K_r^\times/(K_r^\times)^{\ell^r}.
\]
同样，\(\ell^M a\bmod\ell^r\) 给出 \(\ell^{\ell^M}\) 的类 \(A_r\)。

对任一算术 Frobenius 提升 \(s\)，完整余循环的限制类在共轭作用下不变，因为
\(sC(s^{-1}gs)=C(g)+(g-1)C(s)\)。
在基 \(1,\theta\) 上，\(s\) 除了通常的 Kummer 作用，还使第一坐标减去第二坐标。故
\[
 s B_r-s A_r=B_r .
\]
此处按加法记 Kummer 类。取 \(K_r\) 的归一化赋值模 \(\ell^r\)。因 \(s\) 保持赋值，且 \(\ell\) 在非分歧扩张中仍为素元，得到
\(0=\ell^M\bmod\ell^r\)，矛盾。

## 在原方程上的适用范围

上述命题排除了将自然的剩余域作用直接施加于完整局部余循环的做法。若 Galois 群只通过 Tate 扭曲作用、把 Witt 系数视作固定标量，则 \(C=\theta\kappa_\ell\) 本身就满足方程。其非平凡方向来自 \(\ell\) 的 Kummer 扩张。若只在分圆核上要求余循环，则上面扩张到全群的步骤也不能自动采用。因此该命题没有否定 Anderson 的构造。

[Baldassarri 论文摘要](https://ems.press/content/serial-article-files/39586?nt=1#page=1)明确区分了已进行的 Beta 比较与提出的 Gamma 比较。前者的两变量商会消去共同一次项，单独引用它无法拿到所需的 \(\Gamma'(1)\)。

## 一般输入的精确判据

对任意 \(x\in\mathbb Q_\ell^\times\)，存在取值在整格 \((\mathbb Z_\ell+\mathbb Z_\ell\theta)(1)\) 的完整余循环 \(C\)，使 \((1-\phi)C=\kappa_x\)，当且仅当 \(v_\ell(x)=0\)。必要性由上文同样的证明，把模 \(\ell^r\) 的赋值换成 \(\ell^M v_\ell(x)\)。

证明充分性。固定 \(r\ge1\)，取上述次数 \(\ell^r\) 的非分歧扩张 \(K_r\)。任一局部单位 \(x\) 都是其某个单位 \(y\) 的范数。确实，剩余域的乘法群范数满射，主单位逐层的范数是有限域的迹，也满射，逐层提升并利用完备性即可。

选嵌入的陪集代表 \(g_i\in G\)，\(i\in\mathbb Z/\ell^r\)，使 \(u(g_i)\equiv i\)，并选 \(\ell^r\) 次根 \(z_i\) 满足 \(z_i^{\ell^r}=g_i(y)\)。对 \(g\in G\) 写 \(j=i+u(g)\bmod\ell^r\)。在有限模中置
\[
 C_r(g)=\sum_i (\theta-j)\otimes\frac{g(z_i)}{z_j}.
\]
这里第二个因子为 \(\mu_{\ell^r}\)，其群运算按加法记号解释。因 \(g(\theta-i)=\theta-j\)，把两次置换合成即得余循环等式。且 \(1-\phi\) 把每个 \(\theta-j\) 送至 1，故投影为 \(\prod_i z_i\) 的 Kummer 余循环。调整一个 \(z_i\) 的根单位因子可令此积等于预先选定的 \(x^{1/\ell^r}\)。

对每个 \(r\)，所有给定投影的解之差都是 \(\mu_{\ell^r}\) 值余循环，形成有限集。因为 Kummer 类由 \(\mathbb Q_\ell^\times/(\mathbb Q_\ell^\times)^{\ell^r}\) 描述，余边界也有限。每一层都非空，约化把解送到较低层的解。有限分支树中取一条无限路径，得到相容的整余循环。这里无需假定预先选的各个 \(y\) 在塔中相容。

因此在此自然作用下可提升的子空间恰是单位方向。将 \(\ell\) 乘任意单位也无法解除障碍。
