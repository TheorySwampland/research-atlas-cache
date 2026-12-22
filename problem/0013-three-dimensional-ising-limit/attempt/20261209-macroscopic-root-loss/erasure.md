# 稀疏删簇后仍有一访，传回原盒需要多少

取一般的三维临界原模型，$s=\lceil\epsilon R\rceil$，$0<\epsilon\le c_0$ 固定，$S=I_s(x)$。在 $S$ 的每站独立以概率 $1-e^{-\tau/u_R}$ 落标，$\tau=\tau(\epsilon)>0$ 为一个足够小的固定数。在普通双无源图中先揭出所有触标分量，其并集为 $U$，记 $D=H-U$。若 $x$ 存活，揭出 $D$ 的双无源根 $C=C_x$，数 $N=|C\cap S|$，测 $Q_C^D=G_D(Y_R,Y_R)-G_{D-C}(Y_R,Y_R)$。若 $x\in U$，定义 $NQ_C^D=0$。设

$$
 M_{x,R}=E[NQ_C^D],\qquad
 \vartheta(C,U)=\frac{Z_{H-U}Z_{H-C}}{Z_HZ_{H-C-U}} .
$$

$Z$ 为零场电流配分函数，等于按独立无偏自旋先验归一的 Ising 配分函数。令 $E_*$ 表在这次试验中按 $NQ_C^D/M_{x,R}$ 加权的均值。在原判据的同宽度、同一根上有

$$
 \begin{aligned}
 M_{x,R}/(u_RF_x^2)&\ge c_\epsilon J_R/B_{CR},\\
 \nu_{x,R}(\rho_x\ge s)&\ge
       e\tau\,\frac{M_{x,R}}{u_RF_x^2}E_*[\vartheta(C,U)]
       \ge c'_\epsilon\frac{J_R}{B_{CR}}\,E_*[\vartheta(C,U)] .
 \end{aligned}                                                       \tag{18}
$$

式子对每个大 $R$、每个 $x\in Q_R$ 成立。对联合律，(18) 末项中的均值为 $\sum_{x\in Q_R}(F_x/V_R)E_{*,x}\vartheta$。与直接用高尾截断的一般下界相比，这条独立下界把 $\log^{-2}(e B_{CR}/J_R)$ 换成一个介于零和一之间的实际配分比均值。其无界尺度下界仍待证明。在原有 $J_R/B_{CR}\gtrsim1/\log R$ 的宽度上，若该根平均保有正份额，即可把固定比例处的原概率下界提升至 $c/\log R$。

## 两个真实删孔

先在有限图固定一个删集 $C$ 和任意站表 $T\subset H-C$。在 $H-C$ 的普通双无源图上揭出所有碰 $T$ 的分量 $U$。保持 $C$ 不变，有

$$
 Q_C^H\ge E_{00,H-C}\big[\vartheta(C,U)Q_C^{H-U}\big],
 \qquad 0<\vartheta(C,U)\le1.                                      \tag{19}
$$

对一对确定磁端 $a,b$ 证明。原两点损失是 $H$ 中 $ab$ 源与 $H-C$ 中无源的未归一失连权除以 $Z_H Z_{H-C}$，其中失连只准用共有域里的边。有端在 $C$ 时失连条件自动成立。这是同一共有域的换源。只保留两色并图中**所有碰 $T$ 的分量均避开 $C$ 和两个磁端**的那些失连报告。这些分量的全部内部整数在两种颜色中均无源，跨界边全为零。在余图重新对失连权求和，恰为 $Z_{H-U}Z_{H-C-U}$ 乘该对磁端的余域删孔损失。相比于在 $H-C$ 的两份无源图中抽同一份 $U$ 报告，内部权完全相同，外部配分之比正是 $\vartheta$。若有端在 $U$，右端的删损为零。对 $a,b$ 乘原窗站权相加即得 (19)。$\vartheta\le1$ 由 GKS 得到，将恢复 $U$ 的全部关联键分别在有、无 $C$ 的宿主内做同一次热积分即可。[异域换源引理 2.2](https://arxiv.org/pdf/1311.1937#page=13)

在原普通图先固定 $C_x$。条件于钟表避开 $C_x$，其余实际分量正是 $H-C_x$ 的双无源。将 (19) 乘以 $N$ 及钟表未击中该簇的指示，再平均并把 $U$ 改为先揭，给

$$
 E_{00,H}[N e^{-\tau N/u_R}Q_C^H]
       \ge E[\vartheta(C,U)\,NQ_C^D].
$$

左端的 $N,C$ 都取自完整原图。对每个报告有 $N e^{-\tau N/u_R}\le[u_R/(e\tau)]\mathbf1_{\{\rho_x\ge s\}}$，除以原来的 $F_x^2$ 即得 (18) 第二行的第一步。只在打孔图证明首碰、直接用 $Q_C^D$ 替代 $Q_C^H$ 会遇到[方环旁路](cut.md)中的反例。

## 余域四端的供给

对 $i,j$ 相距 $\asymp_\epsilon R$ 且均在 $x+Q_{C_1R}$ 内，用在原图抽的 $ij$ 源加真空完整分量 $K$。先揭全部触钟分量、再在余域插入源，得

$$
 E G_D(i,j)=G(i,j) E^{ij,0}e^{-\tau |K\cap S|/u_R},\qquad
 E[G(i,j)-G_D(i,j)]
       \le\frac{\tau}{u_R}\sum_{w\in S}G(i,w)G(w,j)
       \le C_\epsilon \tau G(i,j).                                   \tag{20}
$$

末式只用全尺度 $q(r)\asymp u_r/r^3$。对每个 $w$ 至少有一条腿长 $\gtrsim_\epsilon R$，至多 $C_\epsilon h_R$，另一条的行和至多 $C u_R$。被删磁端照常补零。这一步不需要稀疏钟以后出现的自由余域有平移不变性。[有源根的一访与避钟](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/short-root-mass-transport.md) · [全尺度腿比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/bb9bf9c09da9fc045506d6fb0bea69e034fb2f23/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

在 $S$ 取朝内的一块 $z$ 站，数目 $\asymp_\epsilon R^3$。在 $Q_R$ 内选两个各有 $\asymp R^3$ 站的磁端窗放 $a,b$，另选一个试探盒 $W$ 放 $v$。所有不同组之间以及各组与 $x$ 之间距离均为 $\asymp_\epsilon R$。在窗边或角的锚也能向盒内安排这几个固定比例小盒。给定 $x,z,a,b$，写

$$
 T_D=\sum_{v\in W}G_D(x,v)G_D(z,v)G_D(a,v)G_D(b,v).
$$

有 $T_H\asymp_\epsilon R^3 h_R^4$。各因子介于零和原腿之间，逐因子作差并用 (20)，故 $E(T_H-T_D)\le C_\epsilon\tau T_H$。再对 $G_D(x,z)$ 用 (20)，取 $\tau$ 充分小，以至少 $1/2$ 的概率同时有 $T_D\ge T_H/2$ 和 $G_D(x,z)\ge G(x,z)/2$。这里对每组端点作退火，求和时无须同一报告对全部端点同时良好。

对这份 $D$ 用有限图确定四端首碰不等式。两种配对的二访分母分别由 $CR^3h_R^4 B_{CR}$ 上盖，因为 $G_D\le G_H$。故 $-\kappa_{4,D}(x,z,a,b)\ge c_\epsilon R^3h_R^4/B_{CR}$。再在同一余域用双标真实损失下界，$E_{00,D}[\mathbf1_{\{z\in C_x\}}\Delta_C^D G(a,b)]\ge G_D(x,z)[-\kappa_{4,D}(x,z,a,b)]/2$。先平均良好报告，再对 $z,a,b$ 求和，所得至少为 $c_\epsilon R^9 h_R^3 (J_R/B_{CR})\asymp c_\epsilon u_RF_x^2 J_R/B_{CR}$。这就证明 (18) 第一行。[有限图首碰 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md) · [双标损失 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/f2ad6bc3c4da78e52912d03c46b9c3ae177b2025/research/critical-3d-ising-yang-mills-transfer/work/magnetic-projection-saturation.md)

固定 $s,R$ 时钟窗有限，普通双无源分量几乎必然有限。配分比可用单色真空在有限删集的全部关联键取零的概率之比读取。因此有限图混合换源、原图固定几何二点的逼近和有限根报告的截断，均可先作自由耗尽，再取 $R$ 趋于无穷。$E_*$ 里的归一只用于读配分比，(18) 左侧始终是原来的单根方差损失律。

在五站方环加叶上，对每个非空确定删集、每个与它不交的钟站表和每个可重合的无序磁端对，逐项枚举了 (19)。3165 项有理数比较全部通过，其中 1966 项为严格不等式。这里核验的是有限图的混合配分系数。[核验脚本](check.py)
