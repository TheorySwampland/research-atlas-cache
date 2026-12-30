# Ising III 选题　固定一圈格点上的共形应力

* **目标**　假设 Ising II 完成新版 [`exists_unique_cft_limit`][challenge]，从同一临界最近邻模型取得有平移荷的局部应力和可测的连续数据。
* **路线**　复用[固定剪切模板][unit]和[单次无迹插入][mixed]，用 [v5 的迹接触][trace] 补足一般位移。只测 $C_T$ 时进一步省去固定定标。
* **状态**　研究选题。下面是建议证明的命题及条件推导。E 是工作假设，[题面状态][status]仍为草案和部分上游结果。既有应力引理按候选引用，未作全链核验或形式化。
* **一句话结论**　最值得争取的是用一份固定的二次自旋多项式同时实现任意磁阶的 Ward 响应和分离应力二点，并从原格二、四自旋期望直接读出 $C_T$。

## 首选主定理

固定 $\mathbb Z^3$ 单位最近邻耦合、零场、精确临界的无限体积自由态 $\nu$。对新版 E 的任一见证，记 $R=1/a$，$Z_R=z(1/R)$，$X_R(f)=Z_R R^{-3}\sum_x s_x f(x/R)$，其全极限为 $\sigma$，$\langle\sigma(x)\sigma(y)\rangle=|x-y|^{-2\Delta}$。令

$$
\begin{aligned}
P_i(x)&=\tfrac12 s_x(s_{x+e_i}+s_{x-e_i}),\qquad \bar P=\tfrac13\sum_iP_i,\\
F_{ij}(x)&=s_xs_{x+e_i+e_j}-s_{x+e_i}s_{x+e_j},\\
B_{ii}(x)&=-(P_i(x)-\bar P(x))/\ell_D,\qquad
B_{ij}(x)=-\frac1{4\ell_F}\sum_{b,c=0}^1 F_{ij}(x-be_i-ce_j)\quad(i\ne j).
\end{aligned}
$$

**目标命题。** 存在两个与格距无关的常数 $\ell_D,\ell_F>0$，使上述中心化、翻号偶、对称无迹的 $B$ 在全体实 $R\to\infty$ 上实现以下同一个局部 Schwinger 插入 $T$。这对常数在所写的两参数模板内唯一。

1. 对任意 $m\ge0$、实光滑紧支磁窗 $f_i$ 和光滑紧支对称矩阵窗 $H$，令 $G_R=\prod_iX_R(f_i)$、$G=\prod_i\sigma(f_i)$。允许所有支撑重叠。以 $A:B=\sum_{ij}A_{ij}B_{ij}$ 计，

    $$
    \lim_{R\to\infty}\sum_x\mathbb E_\nu[(B(x):H(x/R))G_R]
       =\langle T(H)G\rangle .
    $$

    对任意光滑紧支速度 $v$，$e(v)=(Dv+Dv^\top)/2$，有

    $$
    \boxed{\displaystyle
    \langle T(e(v))G\rangle
       =\sum_i\left\langle
         \sigma\!\left(-\operatorname{div}(vf_i)
                    +\tfrac{\Delta}{3}(\operatorname{div}v)f_i\right)
                          \prod_{j\ne i}\sigma(f_j)\right\rangle .}
    \tag{W}
    $$

    这取含磁接触也无迹的约定 $T=T^{(\Delta)}$。包围一枚磁点的负外通量为该点偏导，系数一。
2. 对任意有限组互异的应力点和磁点，分别插入 $R^3 B([Rx])$ 和 $Z_R s_{[Rx]}$ 的格点期望收敛到同组 $T(x)$ 和 $\sigma(x)$ 的分离核，$[Rx]$ 表示最近格点。$T$ 与磁场联合反射正，在分离处守恒，是自旋二、维数三的共形初级场。特别对 $y_R/R\to y\ne0$ 和任意实对称无迹 $A,C$，同一模板的普通二点满足

    $$
    \lim_{R\to\infty}R^6\mathbb E_\nu[(A:B(0))(C:B(y_R))]
       =\frac{C_T}{|y|^6}A:(I_y C I_y),\quad
    I_y=\mathbf1-2\hat y\hat y^\top,\qquad 0<C_T<\infty .
    \tag{T}
    $$

    具体地，Möbius 变换 $g$ 在各点及其像有限时，每个磁点贡献 $\Omega_g(x)^{-\Delta}$，每个应力槽按 $\Omega_g(x)^{-3}Q_g(x)TQ_g(x)^\top$ 变换，其中 $Dg=\Omega_g Q_g$，$Q_g$ 正交。单位磁二点下 $\langle T\sigma\sigma\rangle$ 的系数为 $-3\Delta/(8\pi)$，张量结构见 [v5 (15)][data]。

分离乘积与单次重叠插入是两类极限。没有两应力碰撞、逐格精确守恒、普通随机场联合依律收敛或所有自旋二算符唯一性的断言。

**选择理由。** $B$ 只读最大范数半径一内的自旋。局部推一枚磁点确定应力的单位，两次相隔的剪切测出独立的 $C_T$。这两件事必须在同一磁理论里相合。[单端接触的反例][freedom]说明仅固定 Ward 响应仍有普通二点的自由度。这里用剪切的分离极限识别二点。结合 E 的伸缩律与位移构造，迹只余磁接触，因而无需为迹引入 [v5 定理 5][fixed] 的无限尾。[模板本身][template]来自旧稿。

## 只用二、四自旋测量

记 $J=P_1-P_2$，全部期望在同一原格态上取，使用普通乘积，

$$
\begin{gathered}
q_n=\mathbb E_\nu[s_0s_{ne_1}],\qquad
A_n=\mathbb E_\nu[J(0)J(ne_3)],\qquad
M_n=\mathbb E_\nu[J(0)s_{ne_1}s_{-ne_1}],\\
\Delta_n=\frac{\log(q_n/q_{2n})}{2\log 2}\longrightarrow\Delta .
\end{gathered}
$$

按 (T) 的单位，**只含原格期望的极限式**为

$$
\boxed{\displaystyle
C_T=\frac{9}{8\pi^2(\log 2)^2}
 \lim_{n\to\infty}
 \left(\log\frac{q_n}{q_{2n}}\right)^2
 \frac{q_{2n}^2 A_n}{M_n^2}.}
\tag{C}
$$

E 的聚类给 $\Delta>0$，结合格点反射比较可夹逼轴向二点。另需 [Ward 归一化的分离二、三点][data]和同一尺度上 $J$ 在这两种分离测量中以同一非零因子投到 $-(T_{11}-T_{22})$。后者须包括两枚实际磁点。因子可随 $n$ 变化，方向符号也消掉了。[轴向夹逼及代入](argument.md#原格读数)给出证明。只做这条不需面方格、定理 4(b) 的固定定标、重叠磁窗估计或纯幂磁振幅。

## 证明取舍

* **E 已给**　同一场的全格距律与混合矩、伸缩律、互异点共形核及单位二点。原 E 只有一枚 QFT 子列，量词和重建的差别见[对照](argument.md#题面对照)。无论哪版都没给局部应力。
* **额外输入**　局部变形与屏蔽、壳分离、剪切投影及格点识别，完整主定理还需两种固定定标、无迹模板的单次混合极限与初级性论证。参见[最短连接](argument.md#从剪切到一般位移)和[依赖表](argument.md#依赖边界)。
* **不用 E**　格点反射比较、单站 Gibbs 恒等式直接成立。旧稿的平移响应、分离实现、固定剪切及无迹窗混合极限各自可在其额外条件下先做。E 在此省去选列，并把已构造代表的迹接触完全定出。若只需原平移约定，同一圈内加一个[单站项](argument.md#原平移约定)即可。

可选的[应力三点检验](three-point.md)另用三个分离的轴键差读出第二项连续数据 $n_F/(n_B+n_F)$。这一页需六自旋，独立于式 (C) 的证明。

[challenge]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Challenge.lean#L19-L23
[status]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/STATUS.toml#L1-L12
[unit]: ../20261212-ising-trace-ward/unit.md#L5-L17
[mixed]: ../20261212-ising-trace-ward/mixed.md#L5-L23
[freedom]: ../20261212-ising-trace-ward/freedom.md#L1-L21
[trace]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L2172-L2191
[fixed]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L445-L503
[template]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L1743-L1750
[data]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L569-L608
