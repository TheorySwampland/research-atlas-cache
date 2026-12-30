# 从一条欧氏非高斯子列取得全格距红外小量

Lacia，`ising-trace`。为 [virial (3)](virial.md) 与 [local (8)](local.md) 只需

$$
                       n G(n e_1)\longrightarrow0 .                  \tag{1}
$$

[已有严格滑动上幂](../20261211-tangent-uniqueness/rigidity/upper.md) 和 [实空间变体](../20261211-conformal-locality/fold/coulomb.md) 的结论更强。本页缩短 (1) 的依赖，只用本机已核验的一条欧氏四阶见证和公开的原格谱与四点输入。特别不调用全部切线非高斯、全尺度严格幂、全体切线旋转、共形性或重构后的自由场分类。本文推导为手证，未形式化。

## 起点

使用 [同一子列上的结果](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md#positive-fourth) 中的最少输入。固定一枚非负非零实 Schwartz 探针 $p$，有 $R_j\to\infty$，使

$$
        S_R(f)=R^{-5/2}\sum_x\sigma_x f(x/R),\qquad
        Y_R=S_R/\sqrt{\operatorname{Var} S_R(p)}
$$

的 $Y_{R_j}$ 在全部混合矩下有欧氏不变的极限，且有四枚测试的四阶累积量非零。$R^{-5/2}$ 在商中精确抵消。核验范围见 research-release `b98cecb9` 的 [定理 2.1–2.2 对照，第 195–207 项](https://github.com/ACACIA0047/research-release/blob/b98cecb923375d19c3c65adbbb14f372897bf8ae/paper/ising/material/ising-lean/INDEX.md)，特别是 [同一列](https://github.com/ACACIA0047/research-release/blob/b98cecb923375d19c3c65adbbb14f372897bf8ae/paper/ising/material/ising-lean/positive/PositiveFourth/Common.lean) 与 [四窗](https://github.com/ACACIA0047/research-release/blob/b98cecb923375d19c3c65adbbb14f372897bf8ae/paper/ising/material/ising-lean/positive/PositiveFourth/Separation.lean)。下文只沿这条列用连续极限。

## 用轴上的极限夹住旋转不变的谱

用 [Aizenman–Duminil-Copin 第 5 节，(5.18) 和命题 5.4](https://arxiv.org/pdf/1912.07973#page=26) 的次临界谱和红外界，沿用[原格谱稿](../20261211-critical-magnetic-path/paper/scale.tex) 的 `lem:spectral`。在 $\beta_c/2\le\beta<\beta_c$ 记谱密度 $g_\beta$，轴限制 $H_\beta(u)=g_\beta(u,0,0)$。$0\le g_\beta(k)\le C |k|^{-2}$，$H_\beta(u)$ 非增，$u^2H_\beta(u)$ 于 $(0,\pi)$ 非减。在 $|k|_1$ 足够小时

$$
        H_\beta(|k|_1)-C\le g_\beta(k)\le H_\beta(|k|_\infty).
$$

为避免依赖轴上代表的选择，说明下界的来源。用坐标反射先取各坐标非负。在 $p+q$ 固定时，$g_\beta(p,q,b)+g_\beta(p+\pi,q+\pi,b)$ 随 $|p-q|$ 增大而非增，第二项由红外界一致有界。把 $(p,q)$ 移至 $(p+q,0)$，再合并最后一个坐标，即得。上界是逐坐标单调性。

取一列 $\beta\uparrow\beta_c$。轴函数的两个单调性给出远离零点的局部等度连续，取子列收敛至 $H$。环面谱由可积红外上盖和逐点自旋相关收敛，弱收敛到临界谱，必有密度 $g$，满足同一夹逼于几乎处处。置 $a=\lim_{u\downarrow0}u^2H(u)\in[0,\infty)$。若 $a>0$，在上述四阶见证列上再取子列使 $R^{-2}g(k/R)$ 有局部弱测度极限 $s(k)dk$，则

$$
         a/|k|_1^2 \le s(k)\le a/|k|_\infty^2
                            \quad\text{几乎处处}.                    \tag{2}
$$

由 Parseval 及 Poisson 求和，$S_R$ 的协方差趋于谱密度 $s$ 所给的二次型，频率测度约定 $d^3k/(2\pi)^3$。确切地，重标后的测试 Fourier 因子是 $\sum_{m\in\mathbb Z^3}\widehat f(k+2\pi Rm)$，在 $[-\pi R,\pi R]^3$ 以任意次快速衰减一致上盖，再乘 $C|k|^{-2}$ 即可。因 (2)，$\operatorname{Var} S_R(p)$ 有有限严格正极限。因此 $s$ 为旋转不变的极限二点谱乘正常数。对几乎每个半径在球面上取趋于坐标轴的良好方向，(2) 的上下盖合并，得 $s(k)=a/|k|^2$。故 $Y_R$ 的同一极限二点为 $K(x,y)=c/|x-y|$，$c>0$。

## 四点的短证

用[四点引理](../20261211-tangent-uniqueness/rigidity/coulomb.md) 的 (2)–(5)。说明使用所选子列的全欧氏不变性时怎样略去时间解析和余下例外线。记 $U$ 为极限的负四阶累积量。任意配对均有测度界

$$
       0\le U\le 2K(x_i,x_j)K(x_l,x_m)\,d^{12}x .                    \tag{3}
$$

这是原格四源换色后全连通权至多为给定可行配对权的两倍，正测度在分离测试的张量积以及一般紧支乘积测试下传极限。因而 $U$ 有局部可积密度，无对角质量。对任意半空间，极限有多项式反射正性。先在坐标面由原格直接用全部混合矩传递，再用极限欧氏不变性。若 $x_i$ 可由一张平面严格隔开于其它三点，则 $\Delta_i U=0$ 于该开集，因为半空间中 $Y(\Delta f)$ 的反射范数平方为零，跨面核调和，再用反射 Cauchy 与三个磁窗配对，三种断开项也为零。

现证 $\Delta_1 U$ 在全部互异构形为零。若 $x_1$ 不是凸包顶点，其余点中至少有两个可分别严格隔开的顶点，标为 $x_2,x_3$。这对共线构形也正确。取小乘积邻域使两个顶点各自仍可隔开，故 $\Delta_2 U=\Delta_3 U=0$。因而 $\Delta_1 U$ 在 $(x_2,x_3)$ 两变量合并的六维上调和。把 $x_2,x_3$ 在各自邻域微调至与原来的 $x_1,x_4$ 仿射无关，这是因为 $x_1\ne x_4$ 且空间维数为三。再缩小 $x_1,x_4$ 邻域，就有一个非空的 $(x_2,x_3)$ 开子集使四点一直仿射无关，故 $x_1$ 也可严格隔开。对 $x_1,x_4$ 的任一紧支测试积分，所得六维调和分布已在该开子集为零，故在原来两个顶点的整个连通乘积邻域内为零。这给出所需的分布结论，不要求四点函数预先解析。

固定几乎所有互异的 $x_2,x_3,x_4$，由 (3) 的三种上盖取最小，$U$ 作为 $x_1$ 的函数在三个穿孔旁有界，且在无穷远趋零。调和分布的切片可由可数稠密测试和 Fubini 取得。去掉三个可去奇点并用 Liouville，得 $U=0$。与同列四阶见证矛盾。

## 回到全部距离

因此 $a=0$。轴上夹逼及红外上盖就给 $\operatorname{Var} S_R(f)\to0$，现在适用于全部正实半径。取非负光滑紧支 $f$，在 $[-1/8,1/8]^3$ 恒一。盒内任两点的格距一范数不超过 $R$，整数 $R$ 时由 MMS 其二点至少为 $G(Re_1)$。故 $\operatorname{Var} S_R(f)\gtrsim R G(Re_1)$，即 (1)。

[virial (3)](virial.md) 与 [local (8)](local.md) 因而在本机已核验子列结果加上述手证下给真正的小量。没有由此得到严格幂，也没有把无荷的逐格守恒张量认作连续应力。引用的同题原稿取 `9e928d81`。
