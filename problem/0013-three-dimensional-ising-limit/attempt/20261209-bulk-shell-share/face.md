# 独立自由盒的整面传递

令 $R\in16\mathbb N$，$D_-=Q_{R/2}$、$D_+=(R+1)e_1+D_-$、$D=D_-\cup D_+$。$U=Q_{R/16}$，$V=(5R/4)e_1+Q_{R/16}$。两侧端面共用地址集 $P=[-R/2,R/2]^2\cap\mathbb Z^2$，$N=|P|=(R+1)^2$，同址两站为 $i^-,i^+$。两盒内部全部最近邻键均取 $\beta=\beta_c$，$t=\tanh\beta$，$p=1-e^{-2\beta}$。自由 FK 随机簇的簇权是二，零场自旋二点就是同簇概率。$G_\pm$ 始终是在尚未接面的各自自由盒中计算的二点。[指定的几何与两窗](input/full-face-shell.zh.md)

按 $\nu=\phi_{D_-}^{\rm f}\otimes\phi_{D_+}^{\rm f}$ 独立抽取内边。给定分区 $\pi$，收缩每枚子簇，同一左簇 $A$ 和右簇 $B$ 有 $n_{AB}$ 对同址面站，就在商图 $\Gamma_\pi$ 上给予 $n_{AB}k$ 的耦合。$k=\beta$ 是本次规定的真实原键强。若 $u_A=|A\cap U|,\ v_B=|B\cap V|$，记

$$
 Y_k(\pi)=\frac{1}{|U|}\sum_{A,B}u_Av_B\,
                 G_{\Gamma_\pi,k}(A,B),\qquad T_R(k)=E_\nu Y_k,\qquad T_R=T_R(\beta).
                                                                    \tag{F1}
$$

用 $\mathcal Q_k$ 表示该内边加条件缝边的整图律。相对完整自由母盒，先删缝使内部边际随机变小，然后在同一张物理缝边列表上按较细分区取条件 FK。两步均可作单调耦合。记 $F_R=|U|^{-1}\sum_{a\in U,b\in V}G_D(a,b)$，$G_c$ 为原无限临界自由态二点，$B_R=\sum_{Q_R}G_c(0,x)^2$。由 $R<|a-b|_\infty\le2R$ 和 Cauchy–Schwarz，

$$
 T_R\le F_R,\qquad
 \frac{B_{2R}-B_R}{B_R}\ge\frac{T_R^2}{|V|B_R}.                  \tag{F2}
$$

单调耦合还保住左盒全部原自由内边。若在 $a\in U$ 处读近距平方和，可在左盒放以 $a$ 为心的半径 $s=\lfloor R/4\rfloor$ 自由立方。六面反射对 $|x-a|_\infty\le s/2$ 的逐点损失至多 $Cq(cR)$，$q(r)=G_c(0,re_1)$。所以在 $\mathcal Q_\beta$ 中这些原点对的**同簇概率的平方和**至少为 $B_{\lfloor s/2\rfloor}-Cq(cR)u_R$，$u_R=\sum_{Q_R}G_c(0,x)$。全高斯反设下它是 $(1-o(1))B_R$，因为 $B_{R/8}/B_R\to1$ 且 $q(cR)u_R/B_R=o(1)$。这次外盒调节确实保住了历史内泡。[原比较与边距 (7)、(14)](shell.md) · [独立子盒的单调接合](../20261205-fk-overlap-growth/work/overlap-gluing.md)

## 去掉两枚端簇后计算全体中继

独立均匀选 $a\in U,b\in V$，写 $A=C_-(a), B=C_+(b)$，面迹 $P_A,P_B\subset P$，$n=|P_A\cap P_B|$。在商图上暂去掉 $A,B$ 间全部直接键，记余图二点为 $r_{AB}$。重新放回该束，用零场 Ising 添边公式，$t_n=\tanh(n\beta)$，有

$$
 G_{\Gamma_\pi,\beta}(A,B)
 =t_n+\frac{(1-t_n^2)r_{AB}}{1+t_n r_{AB}}.
                                                                    \tag{F3}
$$

因此 $T_R^{\rm dir}=|V|E_{\nu,a,b}t_n$ 是只留直接束的读数。在 (F3) 内 $r_{AB}$ 已包括任意多个其他簇，直接束与中继同时存在时只计一次。

令 $l_i=|U|^{-1}\sum_{a\in U}G_-(a,i^-)$，$v_i=|V|^{-1}\sum_{b\in V}G_+(b,i^+)$，它们是独立半盒从各窗口到指定面站的平均磁腿。记 $H(i,j)=\mathcal Q_\beta(i^+\leftrightarrow j^-)$，它只测两层面站，不含深窗磁源。有不要求级数收敛的全中继界

$$
 0\le (T_R-T_R^{\rm dir})/|V|\le t^2 l^{\mathsf T}H v,\qquad
 T_R^{\rm dir}/|V|\le t\,l^{\mathsf T}v.                             \tag{F4}
$$

证明先完整揭开两枚端簇，包括各自全部闭截边，两个余域仍是独立的自由 FK。在去直接束的商图，取除 $A$ 以外的全体为 Simon–Lieb 截断域，把 $A$ 的入射束拆出。再在余图中去 $B$，将最后一束也拆出。两端各得一项 $\tanh(n_{CD}\beta)\le n_{CD}t$，中部是删除 $A,B$ 后的商图在相应两个面站间的完整两点。依端簇报告，余域的这份均值逐项至多为 $H(i,j)$，因为可以把两个自由余域分别补成新鲜完整子盒，再作单调接合。对 $i\in P_A,\ j\in P_B$ 求和时放宽两地址的排除条件，独立性给出 (F4)。另有 $H(i,j)\le G_D(i^+,j^-)\le G_c(i^+-j^-)$，给只含原单盒腿和已知原格二点的上盖。[Duminil-Copin–Tassion，带 $\tanh$ 系数的截断引理 2.7](https://arxiv.org/html/1502.03050v3#S2.SS5)

另一种计价保留过面的次数。令 $K_\pm(i,j)=\mathbf1_{i\ne j}G_\pm(i^\pm,j^\pm)$。商图高温展开中，从奇图抽一条不重复簇顶点的路，擦去后的偶图权至多原偶配分和。展开各束的 $n_{AB}t$，一条路所用的物理面地址互异，每一侧不同中间段必须属于彼此不同的内簇。按次序揭完整自由簇，每段在剩余自由域中的指定两点均受单盒核上盖。因此

$$
 T_R/|V|\le t\sum_{j=0}^{\lfloor(N-1)/2\rfloor}
             t^{2j}l^{\mathsf T}(K_+K_-)^j v .                      \tag{F5}
$$

镜像几何中两核相同。在 $t\|K_\pm\|_{2\to2}\le1-\delta$ 的窗口，$j\ge m$ 的这份路径上盖有几何尾。对于全强度缝，若自由半空间面行和有限，置 $h(z)$ 为去掉对角的无限自由面核，已有真实缝自避阈值 $t^2[(\sum h)^2-\sum h^2]\ge1$。原单盒核本身不足以给 (F5) 一致收缩。(F4) 在这一情形仍然有限。例如全高斯时 $\|H\|_{2\to2}\le R^{1/2+o(1)}$，由 $G_c(z)\le(1+|z|)^{-3/2+o(1)}$ 在二维面上求和。[真实缝的自避阈值](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md) · [四步排除的进一步改进 (6)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-free-tangent/work/intermediate-seam-response.md) · [强接触与共享边的计价](../20261206-retained-cluster-growth/work/heavy-network.md)

## 两排面站能传多少

给定两枚完整端簇，在面上选一条长 $d\ge2$ 的简单地址路 $z_0,\ldots,z_d$。要求 $z_0\in P_A\setminus P_B$，$z_d\in P_B\setminus P_A$，中间地址均在两迹之外。两迹不交且最小面内格路距离为 $d\ge2$ 时，任一最短路都符合。它在右侧从 $z_0$ 到 $z_{d-1}$、在左侧从 $z_1$ 到 $z_d$ 的两排物理水平键全在相应的自由余域内。余域的 FK 条件开率至少为 $t$，可先嵌入独立 $\mathrm{Ber}(t)$ 内边。物理缝在给定完整内图后同样可嵌入一份与这些币独立的 $\mathrm{Ber}(t)$，用的全是非直接束的地址。

在这个梯形子图，用开放的首缝、第一条右侧水平键和第一根梯档，使第 $1$ 列两站均可达。中间每推进一列，上一列可达一站或两站的两种状态按如下矩阵传递，未列出的概率是失连，

$$
 M=\begin{pmatrix}
 t(1-t)&t^2\\
 2t(1-t)^2&t^2+2t^2(1-t)
 \end{pmatrix},
 \qquad h_d=t^5(M^{d-2})_{22}\ge c_\beta\rho^{\,d},\quad
 t<\rho=\rho(M)<1 .                                                  \tag{F6}
$$

终端要求第 $d-1$ 列两站均可达，再开最后的左侧水平键与末缝。第二行分别计只通一条水平边且本梯档闭，以及两条都通或只通一条且本梯档开。$M$ 所有条目为正，行和为 $t,2t-t^2$，故 Perron 根严格在 $t$ 与一之间。最短三跨见证只给 $t^{d+3}$。对于固定 $k$，在**下方独立币梯形**内使用至多 $k$ 根梯档的路总概率至多 $C_k(d+1)^kt^d$，因为各列间截口仅有两条边，任何连接首尾的简单路都恰穿每个截口一次。甚至取充分小的 $\alpha>0$，至多 $\alpha d$ 次换排的独立开路可用 $t^d\sum_{j\le\alpha d}\binom{d+1}{j}$ 上盖，它相对 $\rho^d$ 指数小。故这份接通下界确有一部分来自许多次过面。真实 FK 在同一批位置上还可能有更短的路。

可在看到两枚端簇后选任何一组互不重叠的上述地址路 $\mathcal L$，令 $d_\ell$ 为各路长度。它们的下方独立开边试验互不使用同一条物理键。结合 (F3)，有从独立模型自身得出的全窗下界

$$
 T_R\ge |V|E_{\nu,a,b}\left[t_n+
       (1-t_n)\left(1-\prod_{\ell\in\mathcal L}(1-h_{d_\ell})\right)\right].
                                                                    \tag{F7}
$$

空路组的乘积为一。式 (F7) 给没有直接接触的端对也付磁量。它保留路径数量、距离、直接束的饱和因子和原窗站权。这些路在选定后仍需用真实独立子盒估计其供应。物理尺度估计把单次期望重数写成 $R^{2-2(x_\sigma+x_1)}$，体相两点写成 $R^{-2x_\sigma}$，其中 $x_\sigma,x_1$ 是体和普通自由表面的自旋维数。改进 Blume–Capel 模拟给 $y_{h_1}=0.7249(6)$，相应 $x_1=2-y_{h_1}\simeq1.275$，故单次的相对损失约为 $R^{-0.55}$。(F1)–(F7) 的推导只用铁磁有限图不等式。[普通表面的数值研究](https://doi.org/10.1103/PhysRevB.83.134425)
