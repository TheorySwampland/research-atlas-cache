# 随机移动一格，控制任意斜率的整帽振幅平方

以下为题定原格的纸面候选。采用[单站命中 (2)–(4)](edgeflowgate.md)及该稿的磁幂、[实场赔率 (4)](gsigned.md)与原有前提。所需严格指数是小块到远处的 $\alpha>1/2$，不需要斜平面的自由表面臂。长度暂用格为单位。

## 1　命题

取一根带符号的格轴为竖直轴 $e$。给定实函数 $g$，在所用区域 $C$-Lipschitz，且沿竖轴每步增量至少 $c>0$。固定光滑非降 $P$，在 $[-1,1]$ 外分别等于零和一。给定 $s\in[-1,1]$，各点独立以
$$
               P_i=P(g(i)+s)
$$
的概率揭示自旋。这些决定与自旋独立。对站 $i$，记 $M$ 为其余已揭站，$\mu$ 为给定其自旋记录的条件律，不揭示 $i$。定义
$$
 A_i(l)=\operatorname{osc}_{\partial B_l(i)}
        E_\mu[\sigma_i\mid \sigma_{\partial B_l(i)}],
$$
$B_l$ 为最大范数格盒，$\partial$ 取内壁，只在未固定的壁站上变动。它只依赖盒内部及壁上所给记录，随 $l$ 非增。用 $E_{\ne i}$ 表对 $M$ 及记录的平均。

取边长 $L\ge1$ 的轴向格盒 $D$。假定以 $D$ 为中心、各边放大固定大倍的区域内有上述观测，外部任意。则
$$
       \boxed{\quad
       \int_{-1}^{1}\sum_{i\in D} P'(g(i)+s)
                               E_{\ne i} A_i(\lceil L\rceil)^2\,ds
                   \le C_1/L .\quad}                                \tag{1}
$$
实际上只要 $D$ 加上厚 $\lceil L\rceil$ 的边带内与该图形相同即可，因左端只用这部分，$g$ 的规则可直接延拓。常数仅依赖模型、$P,c,C$。这里 $s$ 同时移动整帽，允许几何不平整和过渡层里的任意随机阶梯。

## 2　局域振幅与清洁窗

可先将 $g$ 延拓至整格，先将各坐标截到已有矩形，竖坐标如超过端点就在外段补上斜率 $c$。记 $t(y)$ 为每根竖线 $y+\mathbb Ze$ 上 $g$ 首次非负的高度。它对横坐标为一致 Lipschitz。存在固定 $C_2$，使所有已揭站位于 $z\ge t(y)-C_2$，所有未揭站位于 $z\le t(y)+C_2$，这里 $(y,z)$ 表横、竖坐标，且只需考虑 $|g(i)|\le2$ 的 $i$。

对任意 $\epsilon>0$，所有足够大的整数 $l$，在边长 $l$ 的任一小盒内，对其全部活跃 $i$ 可共用一枚非负磁窗 $X$ 满足
$$
          A_i(16l)\le \epsilon A_i(l)+
                     C_\epsilon\operatorname{Cov}_\mu(\sigma_i,X). \tag{2}
$$
$X$ 取在该小盒中心竖直下方 $Bl$ 的位置，$B$ 固定充分大，取半宽 $l$ 的固定形状光滑窗，系数非负、和为 $1/g_l^{\rm mag}$，此处 $g_l^{\rm mag}$ 是距离 $l$ 的磁二点正平方根。小盒无活跃点则无需选窗。

证明沿用[折角壁第 3 节](edgeflowgate.md)的条件鞅，补充任意斜图形的分隔面选择。在半宽介于 $3l,4l$ 的普通立方壁中择一。确实厚 $\delta l$ 的图形带在半宽 $4l$ 内只有 $O(\delta l^3)$ 个格站，$\delta l\gg1$。为获得所需的覆盖数，把该带及邻域先用边长 $\lfloor\delta l\rfloor$ 的网盒覆盖，共 $O(\delta^{-2})$ 盒，每盒只交 $O(\delta l)$ 张候选立方壁。故有一张壁所交网盒至多 $O(1/\delta)$。以下采用此壁，内壁仍可取 $l$。

在所选壁上，近图形带以外的未揭站构成清洁部分 $U$。它们都能通过固定步数（依赖 $\delta$）的清洁 Harnack 链到 $X$ 支撑内任一点，沿途离 $i$ 及所有针至少 $c_\delta l$。具体地，先沿竖轴向下直到 $X$ 的高度，再横移。如果起点在顶面，则其横坐标与 $i$ 横坐标之差至少 $c_4 l$，因为该点未揭且 $t$ 为 Lipschitz。侧面有相同分离，底面直接向下即可。按所引命中式及 Harnack，任意有界 $U$ 读数 $H$ 满足
$$
 |\operatorname{Cov}_\mu(\sigma_i,H)|
       \le C_\delta\|H\|_\infty\operatorname{Cov}_\mu(\sigma_i,X).
$$
所引式允许任意共同针表，可先在有限集上给定，再用鞅收敛。

令 $J$ 为 $16l$ 壁的任一允许图样。将 $\mathbf1_J/\mu(J)$ 预测到 $8l$ 壁得 $G$，将 $\sigma_i$ 预测到 $l$ 壁得 $f$，则 $0\le G\le C$，$\operatorname{osc}f=A_i(l)$，且 $\operatorname{Cov}_\mu(\sigma_i,\mathbf1_J/\mu(J))=\operatorname{Cov}_\mu(f,G)$。将中间壁按 $U$ 在先、其余网盒逐个在后的次序揭开。给定整壁后 $f,G$ 独立。协方差的条件鞅分解中，首项即 $\operatorname{Cov}_\mu(\sigma_i,E_\mu[G\mid U])$，其余每步用实场赔率得两份增量绝对值分别至多 $C\delta^\alpha A_i(l),C\delta^\alpha$。两种 $J$ 相减后，误差至多 $C\delta^{2\alpha-1}A_i(l)$，选小 $\delta$ 即得 (2)。

## 3　精确的一格费用

在已延拓的完整图形上，对上节每个固定窗 $X$，记 $q_X(s)$ 为其从所揭资料的预测范数平方，连同揭示位置在内作平均。沿任意有限站集同时增加揭示概率，逐站多重仿射微分给
$$
  \partial_{P_i}q_X
   =E_{\ne i}\frac{\operatorname{Cov}_\mu(\sigma_i,X)^2}
                          {\operatorname{Var}_\mu(\sigma_i)} .
$$
所有导数非负。故任意有限组 $J$ 满足
$$
 \int_{-1}^1\sum_{i\in J} P'(g(i)+s)
     E_{\ne i}\operatorname{Cov}_\mu(\sigma_i,X)^2\,ds
          \le q_X(1)-q_X(-1)\le C/l .                             \tag{3}
$$
第一步也可在有限揭示窗内作微分，再耗尽整格，用鞅收敛与 Fatou。末步是平移。选固定整数 $m$ 使 $mc\ge2$，则 $P(g(i)+1)\le P(g(i+me)-1)$。用同一批均匀随机数嵌套揭示，$q_X(1)\le q_{\tau_{me}X}(-1)$。平稳性及二次压缩给差至多 $2\|X\|_2\|\tau_{me}X-X\|_2\le C/l$，最后用窗形光滑和磁滑动幂求和。这一步同时处理所有并列的站，未将平方响应假定为随揭示集单调。

从 $l_0=\lceil L\rceil$ 开始，迭代 $l_{k+1}=\lfloor l_k/16\rfloor$，降到固定尺度前停止。每次用 (2)、$A_i$ 单调及平方不等式，得到上一级积分和至多为下一级的 $2\epsilon^2$ 倍，另付
$$
                  C_\epsilon (1+L/l_{k+1})^2/l_{k+1}.
$$
因有活跃点的 $l_{k+1}$ 小盒数至多 $C(1+L/l_{k+1})^2$，每盒按 (3) 支付。终端平凡上盖 $C_\epsilon(1+L)^2$，由活跃站数和 $A_i\le2$。取 $2\epsilon^2\,16^3<1$，几何求和即得 (1)。
