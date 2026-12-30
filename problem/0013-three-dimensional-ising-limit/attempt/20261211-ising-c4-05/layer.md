# 一步物理传递与整面单站热浴的双向比较

**条件证明，ising-c4-05。** 固定[本模型](ATTEMPT.md)。取 $\xi=(\sigma_{0,i})_{i\in\mathbb Z^2}$、$\eta=(\sigma_{1,i})_{i\in\mathbb Z^2}$，$\pi$ 是一层的边际，$T f(\xi)=E[f(\eta)\mid\xi]$ 是 $L^2(\pi)$ 上的物理一步传递。$\nu_\xi$ 为给定上一层时下一层的条件律。$\xi$ 与 $\eta$ 的名称在平移后也可用。$T$ 是自伴正压缩，见 t13s [整面预测与传递](../20261211-tangent-uniqueness/scale/plane.md)。记
$$
 \mathcal E(f)=\sum_i E_\pi\operatorname{Var}(f\mid\xi_{\ne i}),
 \qquad \mathcal D(f)=\|f\|_2^2-\|Tf\|_2^2
                    =E_\pi\operatorname{Var}_{\nu_\xi}(f).
$$
单站方差的积分是有界正交投影的二次型。$\mathcal E$ 取所有和有限的函数为型域，因而是稠密闭型，记其非负自伴算子为 $L$。这里对**一整层边际**作速率一的单站热浴。

**结论。** 设零场自由半空间的贴壁二点 $K(i,j)$ 满足 $B=\sup_i\sum_j K(i,j)<\infty$。则有只依赖 $B,\beta_c$ 的常数 $c,C>0$ 使
$$
 \begin{gathered}
        \mathcal E(Tf)\le C\mathcal D(f),\\
        \mathcal D(f)\le C\mathcal E(f),\\
 \boxed{\qquad c\,\frac L{I+L}\ \preceq\ I-T^2
                   \preceq C\,\frac L{I+L}.\qquad}
 \end{gathered}\tag{1}
$$
末式为全 $L^2$ 的二次型序。特别对全部 $n\ge1$ 有
$$
              c\,\frac{nL}{I+nL}\ \preceq
            I-T^{2n}\ \preceq C\,\frac{nL}{I+nL}.                  \tag{2}
$$
$B<\infty$ 可由 t13t 版本 `84b460d` 的[严格表面臂](../20261211-conformal-locality/surface/arm.md)推出。距离 $r$ 的两枚贴壁点各用半宽 $r/4$ 的半盒，给外部后条件独立，条件均值绝对值各至多 $C r^{-1-\kappa}$。相乘后按二维平面求和。这里保留该候选输入，不用任何磁幂律。

## 旧结果和新增步骤

* 旧稿 `a25e2032` 的[全部低能态的切片扰动费用 (20)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/local-magnetic-shear.md#全部洛伦兹低能态的切片扰动费用)已证明每个有限坐标集 $D$ 的 $\mathcal E_D(Tf)\le C S_\partial(D)\mathcal D(f)$。$S_\partial(D)\le B$，直接穷尽即得 (1) 首行。原理是改变一枚底面符号只变动第一层一站的场，故 $Tf$ 的一位差是条件协方差乘有界因子，再用给定底面后的协方差矩阵范数上盖。
* 同版[稀疏平面的反向估计 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/sparse-plane-transfer-gap.md)对稀疏集支持的 $f$ 给出第二行。下面去掉对 $f$ 的稀疏性要求。证明沿用[场动力学](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500a137/205500a137.pdf)及[局部化方案](https://arxiv.org/abs/2203.04163)的方差思路，给出直接的有限维论证。
* 只用普通[任意场协方差比较](https://arxiv.org/abs/2107.09243)及 GKS 控制任意重加权和钉扎后的表面协方差。无需在边际上假设有限程，也不用零场表面行和小于一。

## 给定底面的统一方差界

先固定半空间的任意底面实场 $h_i=\beta_c\xi_i$。取第一层有限集合 $\Lambda$，任意额外固定其余第一层自旋，在 $\Lambda$ 上取边际 $\rho$。也可先在半空间的有限自由子图证明。对 $\rho$ 任意钉扎及实单站外场倾斜，余下自旋协方差矩阵逐项在 $0$ 和 $K$ 之间。确实钉扎只删去指定点并给邻居实场，任意场比较后补全至自由半空间。原始 $\rho$ 及任意钉扎下每站的两种条件概率都至少为 $a=(1+e^{12\beta_c})^{-1}$。给定所有其余站时成立，给少些信息取平均也成立。

**随机披露。** 将每个负号站在一个独立速率二的指数时刻披露，正号站永不披露。到 $t$ 时的后验 $\rho_t$ 是已披露的站钉负，其余站加共同外场 $t$ 得到的律，因为一枚未披露负号的似然是 $e^{-2t}$。设 $V(t)=E\operatorname{Var}_{\rho_t}(f)$。取 $N_i=\mathbf1_{\{\eta_i=-1\}}$，$p_i=\rho_t N_i$，则
$$
 -V'(t)=2E\sum_{i\ {\rm 未披露}}
                      \frac{\operatorname{Cov}_{\rho_t}(f,N_i)^2}{p_i}.
                                                                      \tag{3}
$$
条件于当前历史，$dt$ 内披露 $i$ 的概率为 $2p_i\,dt+O_\Lambda(dt^2)$，披露使后验均值跳动 $\operatorname{Cov}_{\rho_t}(f,N_i)/p_i$。无披露时的平滑变动只给均方二阶量。由全方差公式得到 (3)。

在固定 $0\le t\le t_0$，未披露点的 $p_i\ge (1+e^{12\beta_c+2t_0})^{-1}$。对任意向量 $v$，
$\operatorname{Var}_{\rho_t}(\sum v_i N_i)\le B\|v\|_2^2/4$。于是由对偶和 Cauchy，
$$
     -V'(t)\le C_{B,\beta_c,t_0} V(t),\qquad
      \operatorname{Var}_\rho(f)\le C'_{B,\beta_c,t_0} V(t_0).         \tag{4}
$$

**终点。** 固定所有其余位置而只让 $i,j$ 未定时，原始二站表的四项都至少 $a^2$。交叉比的对数绝对值至多 $C_a K(i,j)$。这是因为分子和分母都至少为 $a^4$，二者之差就是两枚指示的协方差。加场不改变交叉比，任意钉扎后仍有这个估计。故 $\rho_{t_0}$ 在未披露点的全条件概率中，翻动 $j$ 对 $i$ 的影响至多
$$
                    C_a e^{-2t_0} K(i,j).
$$
只要把对数赔率加 $2t_0$ 再取 logistic 函数，导数在整段上有这一指数因子。取 $t_0$ 仅依赖 $B,a$，使每列之和不超过 $1/2$。

在未披露的 $m$ 个点上每步均匀选一个做条件重抽。若初始差异只有 $j$，同位最优耦合使期望 Hamming 距离至多 $1-1/(2m)$。按依次逐位改变的路径，即得这一步对任意函数 Hamming Lipschitz 常数的同一收缩。对非常数本征函数应用，速率一逐点生成元的谱隙至少 $1/2$。$m=0$ 时方差为零。因此
$$
 V(t_0)\le 2 E\sum_{i\in\Lambda}
        E_{\rho_{t_0}}\operatorname{Var}_{\rho_{t_0}}(f\mid\eta_{\ne i})
   \le 2\sum_{i\in\Lambda} E_{\rho}\operatorname{Var}_\rho(f\mid\eta_{\ne i}).
$$
末步只用增加披露历史后平均条件方差不增。与 (4) 合并，常数对 $\Lambda,\xi$ 及其余钉扎一致。

**整面。** 固定上一层以后，半空间 Gibbs 态在给定底面下唯一，见 t13s [式 (1) 的条件核](../20261211-tangent-uniqueness/scale/plane.md)。同一证明允许附加第一层任意钉扎。对内区有限站，任意有号场下的远边界影响至多同一删图零场正负边界差，再由 GKS 补图，上盖于全格正负边界差。临界零自发磁化使后者消失。故半空间 Gibbs 态尾域平凡，第一层边际尾域也平凡。给定 $\eta$ 在 $\Lambda$ 外的全体站后，用有限集结论再平均，沿方框穷尽应用逆鞅定理，即得
$$
 \operatorname{Var}_{\nu_\xi}(f)\le
       C\sum_i E_{\nu_\xi}\operatorname{Var}_{\nu_\xi}(f\mid\eta_{\ne i}).
$$
对一般 $L^2$ 函数，给定补集后只剩有限张表，故无需另作型核假设。最后对 $\xi$ 积分，右边各项去掉上一层这一条件只会增加。得到 (1) 第二行。

## 从形式比较到任意步数

记 $Q_B(f)=\langle f,B(I+B)^{-1}f\rangle$，$B$ 为非负自伴算子。变分式
$$
       Q_B(f)=\inf_g\{\|f-g\|_2^2+\|B^{1/2}g\|_2^2\}
$$
的极小点为 $(I+B)^{-1}f$。取 $B=L$，$g=Tf$，由 $0\le T\le I$ 有
$\|f-Tf\|^2\le\mathcal D(f)$，故 $Q_L(f)\lesssim\mathcal D(f)$。反向对每个型域内 $g$ 分解 $f=(f-g)+g$，用 $\mathcal D(f)\le2\|f-g\|^2+2C\mathcal E(g)$ 再下确界。证得 (1) 末行。

令 $M=I-T^2$。对 $0\le x\le1$，$1-(1-x)^n\asymp nx/(1+nx)$，故 $I-T^{2n}$ 的型可比于 $Q_{nM}$。由 (1) 及变分式，$Q_{nM}$ 可比于 $Q_{n L(I+L)^{-1}}$。后者的谱函数是 $n\lambda/(1+(n+1)\lambda)$，与 $n\lambda/(1+n\lambda)$ 一致可比。这就证明 (2)，未用 $L,T$ 对易。

## 对选择问题的含义

(2) 可以在任意时间尺度比较原层预测的均方损失和真实面热浴的损失，因为 $1-e^{-n\lambda}\asymp n\lambda/(1+n\lambda)$。常数不随尺度增长。它还不识别这两个半群在低能带的精确比例，亦不说明改变格距后平面律唯一。
