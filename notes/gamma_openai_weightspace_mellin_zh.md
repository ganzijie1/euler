# 一个显式的权空间 p 进 Mellin 积分

## 定义

固定奇素数 p。令 ψ: Z_p → μ_p 是由 Dwork splitting function 给出的加法特征，令 ω: Z_p^× → μ_{p−1} 是 Teichmüller 特征，并写

    x = ω(x) ⟨x⟩,       ⟨x⟩ ∈ 1 + p Z_p.

对 a = 0, …, p−2，在 s ∈ p Z_p 的邻域定义

    G_{p,a}(s) = ∫_{Z_p^×} ψ(x) ω(x)^(−a) ⟨x⟩^s dx.

这里的积分必须理解为 Volkenborn 型积分。不能把它称为对所有连续函数都平移不变的 p 进 Haar 积分。对适用函数，取

    ∫_{Z_p} f(x) dμ_V(x)
      = lim_{N→∞} p^(−N) Σ_{x=0}^{p^N−1} f(x),

并用下面的差分定义单位部分的积分：

    ∫_{Z_p^×} f(x) dμ_V(x)
      = ∫_{Z_p} f(x) dμ_V(x)
        − p^(−1) ∫_{Z_p} f(p y) dμ_V(y).

指数项定义为

    ⟨x⟩^s = exp(s log_p⟨x⟩).

因为 log_p⟨x⟩ ∈ p Z_p，这个 Volkenborn 积分在 s = 0 附近给出 p 进解析函数。

## 特殊值

ψ 只依赖 x mod p，所以在 s = 0 时，每个剩余类 r + p Z_p 的质量是 p^(−1)。因此

    G_{p,a}(0)
      = p^(−1) Σ_{r=1}^{p−1} ψ(r) ω(r)^(−a)
      = p^(−1) τ_p(ω̄^(−a)).

Gross–Koblitz 公式于是给出

    G_{p,a}(0) = −p^(−1) π^a Γ_p(a/(p−1)).

这一步是严格的有限层识别。原始公式见
[Gross–Koblitz](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf#page=2)。

## 权空间斜率

对 s 求导可以在积分号内进行，得到

    G'_{p,a}(0)
      = ∫_{Z_p^×} ψ(x) ω(x)^(−a) log_p⟨x⟩ dμ_V(x).

由于 Gauss 和不为零，可以定义归一化斜率

    L_{p,a} = G'_{p,a}(0) / G_{p,a}(0).

这是一个真正的权空间导数，而不是把离散参数 a 做形式差分。它是当前 p 进比较中可以直接计算和检验的局部量。

## 与 Γ_p 导数的准确缺口

Gross–Koblitz 公式只确定 G_{p,a}(0) 的值。它没有自动确定

    L_{p,a}  ?=  某个 Γ_p'/Γ_p 的特殊值。

要得到这样的等式，必须证明 s ↦ G_{p,a}(s) 是同一个 Dwork F-crystal 在权空间中的解析延拓，并且该延拓与 Gross–Koblitz 的特殊化相容。这个证明需要控制角色族的过收敛半径和边界项，目前尚未建立。

## 与 Euler 扩张坐标的目标关系

如果 M(γ) 的 filtered-φ 比较对象能被上述权空间族实现，那么最具体的目标是证明

    u_p = L_{p,a} + c_{p,a}

或证明 u_p 是有限个 L_{p,a} 的代数线性组合，其中 c_{p,a} 是 Tate 归一化项。此后才可以利用 Γ_p 的对数导数或 Bharadwaj 的剩余类差值结果。

目前这份构造的确定成果是

    有限 Dwork 特殊值已识别，权空间导数已定义，
    二者与 u_p 的比较仍待证明。
