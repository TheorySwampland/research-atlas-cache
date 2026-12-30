# 固定两枚原格法向差及独立符号的全律检验

ising-04，Lacia。目标为 [三维最近邻、单位耦合、精确临界、零场、无限体积自由态](../../../problem.md) 的 [完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。条件输入为 [固定面点恢复](anchor.md)、[有号方格 (1)–(6)](checker.md) 及所引各稿，另用 t16v [固定偶极 (1)–(2)](../../20261211-tangent-uniqueness/field/dipole.md#固定偶极的极限)、[分离磁点传递](../../20261211-tangent-uniqueness/field/point-zero.md#从场律到逐点磁矩)、[线性面迹](../../20261211-tangent-uniqueness/fk/trace.md) 和 [全量词复评](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。本检验不经过先证尺度律、再消除慢漂移的路线。

## 原格上的数

固定平面第三坐标为零，$n=e_3$，$a=(0,0,0)$，$b=(1,0,0)$，面上取开正方形 $O=(2,3)\times(2,3)$。原格磁二点记为 $G$，$g_R=\sqrt{G(\lfloor R\rfloor e_1)}$，$R\to\infty$ 可取任意正实数。对 $x=a,b$ 写
$$
        T_R(x)=\tfrac12[
                 \sigma_{\lfloor R x\rfloor+n}-\sigma_{\lfloor R x\rfloor-n}].
$$
对有界面窗 $f$ 支在 $\overline O$，在面上按格胞常值信号取积分
$$
       Y_R(f)=\frac1{g_R}
             \int_O f(z)\sigma_{(\lfloor Rz\rfloor,0)}\,d^2z .
$$
用原模型期望定义
$$
         J_R(f)=
          \frac{E[T_R(a)T_R(b)e^{Y_R(f)}]}
                    {E[T_R(a)T_R(b)]\,E e^{Y_R(f)}} .              \tag{1}
$$
下文只在 $R$ 充分大时使用，零源分母届时严格正。所有法向差都只用与指定面相邻的两层格站，不需要先取一段可调物理高度。

## 一项概率比较

令 $\epsilon=2^{-l}$，将 $O$ 等分为边长 $\epsilon$ 的小正方形，各自取独立公平符号，令 $f_\epsilon$ 在该方格中取所选的 $+1$ 或 $-1$，外部取零。同一张符号表用于 $R,S$。下式概率仅对符号取，不另抽原格自旋。任取一个预先固定的正数列 $\eta_l$，满足对每个 $m>0$ 有 $\eta_l=o(2^{-ml})$，例如 $e^{-2^l}$。定义
$$
  d_l=\limsup_{R,S\to\infty}
         \min_{\sigma\in\{-1,1\}}
             \Pr\{\sigma[J_R(f_\epsilon)-J_S(f_\epsilon)]>\eta_l\}.
$$
内层对两分辨率独立取上极限，无比值限制。则
$$
         \boxed{\qquad \text{完整 Comparator C}
                       \quad\Longleftrightarrow\quad
                              \liminf_{l\to\infty}d_l=0 .
                    \qquad}                                       \tag{2}
$$
也可对每个正整数 $m$ 分别用阈值 $2^{-ml}$ 要求同一条件。若 C 失败，则存在固定偶数 $N\ge2$ 和 $c,p>0$，对**所有**充分大的 $l$，用阈值 $c\,2^{-Nl}$ 的 $d_l$ 至少为 $p$。因此只需排除正负两方向同时有正比例且达到某个固定幂次的差。这一排除还没有证明。

## 一格差分进入切线

若某一列 $R$ 的格胞磁场按 $1/g_R$ 为场单位趋于实际切线 $X$，则对每个固定 $l$ 和每张符号表，
$$
                \lim_R J_R(f_\epsilon)=J_X(f_\epsilon).            \tag{3}
$$
右端按 [面点稿 (1)](anchor.md#固定测量)。说明应用固定偶极时对两枚差分及指数面窗的处理。

记 $T_{R,j}(x)$ 为把 $T_R$ 中的 $n$ 换成 $j n$，$j$ 为正整数。给 $a,b$ 在格上各取一枚半宽为 $R$ 小固定倍的分离立方，均避开面源。$j$ 取到该半宽的小固定倍。按 [固定偶极 (2)](../../20261211-tangent-uniqueness/field/dipole.md#固定偶极的极限) 所用的磁镜奇投影，在各立方外资料下有本质上确界
$$
 \begin{aligned}
   \|E[T_{R,j}(x)\mid\text{外}]\|_\infty
                                 &\le C g_R(j/R),\\
   \|E[T_{R,j}(x)-jT_{R,1}(x)\mid\text{外}]\|_\infty
                                 &\le C g_R(j/R)^{1+\gamma}.
 \end{aligned}                                                       \tag{4}
$$
第一式用镜奇上盖。第二式是该稿证明在配对远磁标以前的形式，远端任意一阶可积函数皆可测试，系数 $j$ 由小偶极在无穷远的确切投影得到。两枚盒外给定后各自条件独立，指数面窗只读盒外。以 $E_f$ 表按 $e^{Y_R(f)}$ 归一重权，故
$$
 \left|\frac{R^2}{g_R^2}E_f[T_R(a)T_R(b)]
           -\frac{R^2}{j^2 g_R^2}E_f[T_{R,j}(a)T_{R,j}(b)]\right|
                                            \le C(j/R)^\gamma .     \tag{5}
$$
用两份条件均值的乘积逐项替换即得。该上盖不依赖符号表。

固定小 $h>0$，$j=\lfloor hR\rfloor$。第二项用 [分离点传递](../../20261211-tangent-uniqueness/field/point-zero.md#从场律到逐点磁矩)，给相同面源下两枚高度 $h$ 的磁半差配对除以 $h^2$。确实各固定阶面窗可在分离位置先取格极限，再用 $|z-w|^{-2\beta}$ 的可积 Wick 上盖去面标碰撞。四个可能的差分位置与全部面窗有正距离，且每项只涉及两枚这类位置。级数尾可按更大的正面源及两锚点的固定盒条件均值上盖，或按 Wick 直接求和。最后 $h\downarrow0$，由 [面点式 (2)](anchor.md#固定测量) 前后的差商上盖，得到极限 $k_X J_X(f)$。对零窗同样得到 $k_X>0$，取商即 (3)。若分母沿任一无穷列不正，可再抽切线子列，违反这个零窗极限。

## 全部格距和单位

若 C 成立，按候选的相对紧性、单位距分离点传递和非零单位换算，$1/g_R$ 规范下所有子列极限同律。确实同一规范的极限在单位距离二点为一，已知非零切线只差正常数时该常数只能是一。由 (3)，每个固定 $l$ 的有限张表上 (1) 的差一致趋零，故 $d_l=0$。

反之若 C 失败，按 [全量词复评](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，存在两列 $R,S$ 给出两枚不同的单位距归一实际切线 $X,Y$。具体地，在全尺度磁幂、矩传递及 Wick 上盖下，该规范相对紧且固定非负非零探针的方差上下有界离零。若该规范只有一枚场律极限，则沿全部正实格距 $a\downarrow0$ 有场律及全部混合矩收敛，取格点和规范 $a^3/g_{1/a}$ 即可。格胞积分与格点和的差按半范数趋零。任意另一确定正归一化给非零弱极限时，其相对系数趋零的子列只能给零，趋无穷的子列由四次矩和 Paley–Zygmund 违反紧性。故抽到一条相对系数趋于正常数的子列即可识别非零弱切线。这样会得到 C，矛盾。

对上述不同的 $X,Y$，按 [随机正负小方 (2)](checker.md#首次差异) 在同一对切线上取得 $N,c,p$。固定 $l$ 后，两列上的 (3) 对有限张表一致，故将 $c$ 减半就能把两种概率同时传回原格。这给出失败时的严格下盖，证 (2) 以及逐幂阈值的版本。

**范围。** (2) 只是一项等价检验。两枚原格差分各自的非负性、每张符号表翻号后的对称性、或只知两分辨率的平均差很小，都没有给出 (2) 所需的单侧概率控制。
