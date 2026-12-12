# 不同方向的窄缝与单个角频率

固定[题定模型](../ATTEMPT.md)的实际磁切线。保留 07 [分离更新](../../20261211-ising-c4-07-radial-comparison/pole/gap.md)、[分组](../../20261211-ising-c4-07-radial-comparison/pole/group.md)、[整缝](../../20261211-ising-c4-07-radial-comparison/pole/erase.md)所列前件。给出下述候选推论。**每个方向只在自身原轴上有两侧估计即可取角平均。** 不用有限角展开，也不要求任一个方向的波能删去本方向的接缝。

## 输入与结论

取一列实际切线，允许随 $n$ 变。真面条件投影 $P_F$ 读 $F$ 外，$D_F=1-P_F$，$I_m$ 只读半径 $2^m$ 的圆盘内。下标 $\theta$ 是空间旋转角，$\ell_\theta$ 是转过此角的直线 $x=0$。设可测波 $v_{n,\theta}$ 范数一致有界。方向图只在 $\ell_\theta$ 两端挖缝，参数为
$$
     \gamma_l=l^{-a},\qquad (2p-1)^{-1}<a<1,\qquad
     S_j=2^{\lceil b\log_2 j\rceil},\qquad b>1/(2p).
$$
$V_j,E_j,G_j$ 及 $Q_{U,E}$ 沿用整缝稿，图内按转后的最大范数分层。假定以下两项。

* 对几乎处处的 $\theta$，任何与 $\ell_\theta$ 有正角距的固定小方片 $U$，在本方向图内有整缝稿 (5)，即
$$
    \lim_{m\to\infty}\limsup_n\sum_{j\ge m}
       \Delta_{v_{n,\theta}}(Q_{2^j U,E_j})=0.                       \tag{1}
$$
这里只需足够覆盖任意固定离缝闭子环的有限片组。$\Delta$ 用原向量范数平方乘真空期望。
* 对几乎处处的角对 $\theta,\phi$，用 $v_{n,\phi}$ 测 $\ell_\theta$ 两端细缝，有整缝稿 (6)，即小片真空减实际期望的正部上盖满足
$$
    \lim_{m\to\infty}\limsup_n\sum_{l\ge m}
                   l^a\epsilon_{1,l,\theta}(v_{n,\phi})=0.          \tag{2}
$$
可对每对不同直线选小片半径常数，因 $\ell_\theta$ 的两端在 $\phi$ 图中各自落在一侧严格角锥。**这里没有对角线上的假设。**

令 $d\theta$ 归一。对每列可测权 $|h_n|\le1$ 有
$$
 Z_n=\int h_n(\theta)v_{n,\theta}\,d\theta,\qquad
 \boxed{\quad \lim_{m\to\infty}\limsup_n\|(1-I_m)Z_n\|=0 .\quad}   \tag{3}
$$
若 $Z_n$ 另有物理能量紧尾，则由分组稿 (3) 后的论证跨切线强预紧。可取 $v_{n,\theta}=\mathcal R_\theta v_n$，其中 $\mathcal R$ 是绕时间轴旋转，也可有一致的普通范数 $o(1)$ 的逼近误差，意指在积分之前以真实有侧波核查 (1)–(2)，最后才替换主波。$h_n=e^{-i k_n\theta}$ 只保留单个物理角频，$k_n$ 允许变。若 $|k_n|\to\infty$ 且该投影能量紧，则范数趋零。确实强预紧给共同旋转连续模，而取角 $\pi/k_n$ 会使该分量反号。变化切线中的强收敛与旋转相容，先对固定涂抹词用共同二点及矩上盖，再作二次逼近即可。

## 两个细角区的条件夹角

在任意有限段二幂环上，$A,B$ 分别含于围绕两条不同直线的角半宽 $s$ 的区域，径长、占据哪些层可以不同。记两直线锐夹角为 $\tau>0$。当 $s\ll\tau$，给出两区外的任意共同记录 $F$ 后，两区记录的条件最大相关系数满足
$$
                      \rho(A,B\mid F)\le C_\tau s^{2\alpha-1},
                         \qquad \alpha>1/2.                         \tag{4}
$$
这里 $F$ 可仅为两端径向记录，也可为整个余部。

按欧氏二幂环把每一条细角区在第 $l$ 层切成至多 $C/s$ 块，每块直径至多 $Cs2^l$。分离更新稿“两种分隔估计”第二项在任意其它块已给时，给两组的异组块上盖 $C_\tau s^{2\alpha}2^{-\alpha|l-l'|}$。因此全异组行和 $\le\lambda=C_\tau s^{2\alpha-1}$。用 t16w [前缀 (4)–(5)](../../20261211-conformal-locality/escape/block/prefix.md)，留住实际行和，得
$$
   (1-2\lambda)\operatorname{Var}(f)
       \le \|f-E[f\mid A]\|^2+\|f-E[f\mid B]\|^2
$$
于给定 $F$ 后的两组联合律。故两组各自去常数投影之和范数至多 $1+2\lambda$。取各自单位向量，调相位再相加，得到相关系数至多 $2\lambda$。原格到真面的有限片传递同分组稿 (2) 后的角域说明。特别在 $F=(A\cup B)^c$ 时，
$$
 \|P_A P_B-P_{A\cup B}\|\le C_\tau s^{2\alpha-1},\qquad
 \|[D_A,D_B]\|\le 2C_\tau s^{2\alpha-1}.                           \tag{5}
$$

## 第一次平均

先限 $m\le j\le N$，所有估计要一致于 $N\ge m$。令 $G_\theta$ 为整缝稿 (3) 的 $G^*$，即图内从 $\lfloor m/2\rfloor$ 至 $2N$ 层整条缝。省略 $n$，置
$$
                 u_\theta=P_{G_\theta}v_\theta,\qquad
                 e_\theta=D_{G_\theta}v_\theta.
$$
由 (2)、整缝稿 (3)，几乎处处异角有 $\|D_{G_\theta}v_\phi\|\to0$，这里及下文对 $N$ 取上确界，先取 $n$ 上极限再送 $m$ 到无穷。$G_\theta,G_\phi$ 的角半宽至多 $C m^{-a}$。交换一次投影得
$$
 |\langle e_\theta,e_\phi\rangle|
 \le \|v_\theta\|
     \big(\|D_{G_\theta}v_\phi\|+
                 \|[D_{G_\theta},D_{G_\phi}]\|\,\|v_\phi\|\big)
 \longrightarrow0.                                                 \tag{6}
$$
由一致范数界和 (5)，角积分 $\int h_n e_\theta\,d\theta$ 的范数趋零。这里可在非负的绝对值内先取可数上确界，再两次用反向 Fatou。不同 $N$ 的缝长不必相同。

## 第二次平均

固定小角 $\eta>0$，共用欧氏环 $2^m<|x|<2^{N+1}$，其外记录记为 $K$，环内距 $\ell_\theta$ 角度小于 $\eta$ 的部分记为 $H_\theta$。用 $\Pi_F$ 表只读 $F$ 的条件投影。则
$$
            \|(1-\Pi_{K\cup H_\theta})u_\theta\|\longrightarrow0   \tag{7}
$$
对几乎处处的 $\theta$ 成立。事实上在单位闭环删去这个开角邻域，余下紧集用有限对 $U'_i\Subset U_i$ 覆盖，每片与直线有正角距。整缝稿 (1) 及其 (5) 后求和给
$$
 \sum_{j=m}^N\|D_{2^j U_i}u_\theta\|^2
   \le C_i\sum_{j=m}^N\big(S_j^{-2p}+
           (1+\log S_j)\gamma_j^{2p-1}
             +\Delta_{v_\theta}(Q_{2^j U_i,E_j})\big).
$$
用分组稿 (1) 的**有限**证明，只删各 $2^jU'_i$，余部含于 $K\cup H_\theta$。故得 (7)，固定 $\eta$ 时片数和常数均可依 $\eta$。角域边界忽略的理由同该稿。图上 $G_\theta$ 超出共用环无妨。

置 $w_\theta=(\Pi_{K\cup H_\theta}-\Pi_K)u_\theta$。由 (4) 在条件 $K$ 下有
$$
 |\langle w_\theta,w_\phi\rangle|
    \le C\min(1,C_\tau\eta^{2\alpha-1})
$$
对 $\eta\ll\tau$ 成立，其余直接用 $C$。先对 (7) 作角积分，再令 $\eta\downarrow0$，由支配收敛得
$\lim_m\limsup_n\sup_{N\ge m}\|(1-\Pi_K)Z_n\|=0$，这里已用 (6)。由分组稿的远端极限，固定 $m,n$ 时 $\Pi_K Z_n\to I_m Z_n$，即得 (3)。两次平均各用一次条件夹角，分别处理删去的分量及留下的记录。

## 使用边界

* 以 08 [两锥逐积](../../20261211-ising-c4-08-even-spectrum/screen/pair.md)、[本端联合秩估计](rank.md)和 t16v [原轴单锥](../../20261211-tangent-uniqueness/harnack/rotation/power.md)供给 (1)–(2) 时，须先核对所用波的图范数与条带条件。真面径向截断可用 t16v [多项式端点](../../20261211-tangent-uniqueness/shell/ground/cut.md)。若只算到 $j\le N_n$，取公共 $K$ 时须另有 $\|(1-I_{N_n+1})Z_n\|=o(1)$，并使缝估计可到 $2N_n$。此时将 $\Pi_K Z_n$ 换成 $I_m Z_n$ 还需留出径向缓冲，见下。
* 若 $\|(1-I_{L_n})Z_n\|=o(1)$ 且 $N_n-L_n\to\infty$，可直接用 $N=N_n$。给定内盘，半径 $2^{L_n}$ 内与 $2^{N_n+1}$ 外的条件最大相关至多 $C2^{-\alpha(N_n-L_n)}$，故 $\|(\Pi_K-I_m)I_{L_n}\|$ 有同一上盖。多项式端点时将幂指数放大一倍足够。对任意固定精度也可先留相应端点再送精度趋零。
* (3) 只保证每个有界角平均的结论。它容许范数平方分散在越来越多的角频。若按最大单频归一使原波范数增长，(6) 后的支配收敛和 (7) 的固定精度不再自动适用。尚未由此获得任意虚度比的有界单频归一或完整 C。
