# 欧拉–马歇罗尼常数的无理性研究

**研究状态**　本仓库尚未给出欧拉–马歇罗尼常数 $\gamma$ 无理性的证明。这里收录探索性笔记、条件性结论、计算数据和验证程序。早期推导可能在后续笔记中得到修正。

## 阅读路线

1. [周期与 Frobenius 比较的条件性路线](gamma_openai_route_latex/main.pdf)及 [LaTeX 源码](gamma_openai_route_latex/main.tex)讨论 Schanuel 猜想思路在指数周期中的适用范围。
2. [Schanuel 到 Euler 常数的最小桥接](notes/gamma_openai_schanuel_to_gamma_reduction_zh.md)给出严格的条件归约，并列出尚未建立的桥接。
3. [filtered-φ 扩张坐标](notes/gamma_openai_padic_invariant_model_zh.md)给出 Frobenius 与滤过合并后的基底不变局部参数。
4. [p 进局部差值目标](notes/gamma_openai_padic_difference_target_zh.md)把 Bharadwaj 的超越性结果接到该局部参数上。
5. [方形减三角的 Mellin 识别](notes/gamma_openai_mellin_identification_zh.md)把复周期精确写成 Γ 函数在 1 处的 Mellin 导数。
6. [Gross--Koblitz 层面的 p 进 Mellin 候选](notes/gamma_openai_grosskoblitz_mellin_zh.md)把有限域 Dwork Fourier 系数写成 Γ_p 特殊值，并标出离散到连续的缺口。
7. [权空间 p 进 Mellin 积分](notes/gamma_openai_weightspace_mellin_zh.md)定义特殊值和真正的权空间导数，明确两者的比较缺口。
8. [权空间斜率的 Bernoulli 展开](notes/gamma_openai_weightspace_expansion_zh.md)把导数化成有限 Fourier 权重与显式收敛级数。
9. [权空间局部项与 Diamond digamma](notes/gamma_openai_lambda_diamond_identity_zh.md)证明局部项等于外部区域的 Diamond p 进 digamma 值。
10. [Fourier 反演与局部超越性](notes/gamma_openai_fourier_isolation_digamma_zh.md)从全部角色导数抽出 G'_p(1/p)，并接入已知 p 进超越性。
11. [Dwork Gauss 包的几何对齐审计](notes/gamma_openai_dwork_alignment_audit_zh.md)区分裸 xy 和带角色边界扇区，列出嵌入 M(γ) 所需命题。
12. [裸 xy Mellin 族与 p 进 Euler 常数](notes/gamma_openai_trivial_xy_mellin_gamma_p_zh.md)证明二维无角色局部 Mellin 导数是 γ_p 的显式倍数。
13. [研究索引](notes/gamma_dwork_report_zh.md)汇集各条尝试。[Gregory 截断](notes/gamma_gregory_nearhalf_zh.md)介绍有理逼近与余项估计。
14. [多素数修正](notes/gamma_gregory_manylocal_zh.md)讨论约分后分母的素因子大小。[两段修正](notes/gamma_gregory_secondband_zh.md)还控制各项绝对误差之和。

## 还缺哪一步

设 $p$ 为素数，$A/B$ 为最简分数，满足 $p\nmid B$ 和 $A\equiv-B\pmod p$。若 $\gamma=a/d$，则对 $p\nmid d$ 有

$$
B\left|p\gamma-\frac AB\right|=\frac{|paB-dA|}{d}\ge\frac1d.
$$

因此需要让左边沿无穷子列趋于零。限制 $B$ 的素因子大小仍允许很高的幂次。多素数修正中的最后一次取整也能逼近任意给定实数，包括有理数。单凭这种精度和素因子范围无法推出无理性。

## 复核局部计算

在仓库根目录运行以下命令，需安装 Python、python-flint 和 SymPy。

```sh
python -m pip install python-flint sympy
python notes/verify_gamma_gregory_manylocal.py
python notes/verify_gamma_gregory_twosteps.py
python notes/verify_gamma_gregory_image.py
```

第一项检查 104 个局部同余，其中 19 个涉及次数边界。第二项比较两组步长的二进赋值。第三项计算有限样本中的有理加法群生成元。这些程序只验证所列样本。其他探索脚本可能需要额外依赖和较长运行时间。
