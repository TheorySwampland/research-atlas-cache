# 六源并图中一根面键的桥与非桥

沿用[错向折路的六源公式 (9)](wrong-diagonal-turn.md)。$H$ 是删去单位方格四键的格，$T=\{A,B,C,D,y,z\}$，$A_6=\langle\sigma_T\rangle_H$，$G_d=G_H(A,D)=G_H(B,C)$，$\pi=Z_H/Z_G$。在 $H$ 的 $T,\varnothing$ 两流并图记 $L=\mathbf1_{B\leftrightarrow C}-\mathbf1_{A\leftrightarrow D}$。当 $L\ne0$，角点的分划是三角加一单角，或一个不含磁端的对角块加两个各带磁端的单角。把这两类按 $\gamma\sum\omega_{yz}\pi A_6/G_d$ 加权后的有向份额分别记为 $N_3,N_2$，故 $N_3+N_2=N_1$。

在完整原格 $G$ 的 $T,\varnothing$ 两流并图中也测同一指标差 $L_G$。只看一根面键正好有 $m$ 个电流单位，另三键总重数均为零，正键的位置取全部四种。这里 $m\ge2$ 为偶数。定义某类记录 $F$ 的实际读数为
$$
 S_m(F)=\gamma\sum_{x,y,z}\omega_{yz}\langle\sigma_T\rangle_G\,
         \mathbb E_G^{T,\varnothing}[L_G\,\mathbf1_{m,F}].
$$
让“桥”表示删去唯一正面键的全部单位后，其两端在余下并图中不相连。令 $w_m=2^{m-1}\beta_c^m/m!$。在原格精确有
$$
 \begin{aligned}
 S_m(\text{桥})&=4\pi G_d w_m N_2,&
 S_m(\text{非桥})&=4\pi G_d w_m N_3,\\
 S_m(\text{两色各奇})&=2\pi G_d w_m N_3,&
 S_m(\text{两色各偶})&=4\pi G_d w_m(N_2+N_3/2).                      \tag{1}
 \end{aligned}
$$
因此两种面外磁分块能各自在原格以一个真实的点边检验读出。尤其 $m=2$ 时，总读数为 $\pi_{11}N_1$，$\pi_{11}=4\beta_c^2\pi G_d>1/1500$；原生六源模型中一份红、一份蓝同占此键的读数，已经单独确定三角块的剪切。在非零接触尺度若 Ward 匹配，桥、非桥中至少一类的这个双单位读数给 $rS_2\ge\mathcal C_R/3000+o(1)$，此下界对两者取最大。对所有正偶 $m$ 一次相加，(1) 只需把 $w_m$ 换成 $\sinh^2\beta_c$。

## 局部颜色求和与面对角符号

固定正面键 $e$。给定总单位数 $m$，分给两色的重数各偶及各奇，两类边权的和各为 $w_m$，由二项式的奇偶等分得到。各偶时，面外仍是 $H$ 上的 $T,\varnothing$ 两流。各奇时，面外的源为 $T\triangle\partial e,\partial e$。将端点对 $\partial e$ 转回第一色，带无色总电流记录的换色给出 $H$ 原六源律乘 $\mathbf1_{e\text{ 的两端在 }H\text{ 已连通}}$。这可以保留整份外部分划；此类加回 $e$ 必成非桥。共同配分因子为 $\pi^2 A_6$。

逐个固定四角面外分划，记 $L(\xi+e)$ 为加回该边后的读数。在 $L\ne0$ 的三角型，正边的两端若都在三角块，加边后有向值仍为 $L$；恰有两种这样的面边，其余两种消去磁分块的面对角差。在不含磁端的对角块型，四根面边全部把单角与对角块相接，各自都成桥，且面对角差仍是 $L$。在 $L=0$ 的分划，两对角都通时余差始终为零；若两者都不通，可能是全单角、一对相邻角加两单角或两对平行相邻角。每一份这样的固定分划都有一个保持其自身而交换对角的中垂镜，故在四根边求和后成桥一类也精确为零。非桥逐边都保持 $L=0$。因此在桥的有向和中甚至可以要求删去该桥后的 $L\ne0$。上述求和先于任何磁窗平均，连同 $\pi^2 A_6/(\pi A_6/G_d)=\pi G_d$ 便得 (1)。

## 无磁端对角块的删簇公式

对 $N_2$ 的 $L=+1$ 取向，在 $H$ 上单独取 $BC,\varnothing$ 两流，$K$ 为含 $B,C$ 的并图分量。若 $Q$ 是只读 $K$ 的任一有界检验（可依赖已给的 $x,y,z$），则
$$
 \begin{split}
 A_6\,\mathbb E_H^{T,\varnothing}
 [\mathbf1_{\{BC\text{ 为无磁端块},\,A\not\leftrightarrow D\}}Q(K)]
 =G_d\,\mathbb E_H^{BC,\varnothing}\!\left[
 Q(K)\mathbf1_{A,D,y,z\notin K}
 \operatorname{Cov}_{H\setminus K}(\sigma_A\sigma_D,\sigma_y\sigma_z)
 \right].                                                            \tag{2}
 \end{split}
$$
$L=-1$ 时对调两条对角。固定有限图及包含 $B,C$ 的已实现分量。所有从 $K$ 到外部的边必须为零，内部分子恰是同一份 $BC,\varnothing$ 受限权，删簇外积带 $(Z_{H\setminus K}/Z_H)^2$。其余四源在外图上，要求 $A,D$ 不通。四源总矩减去沿 $AD$ 换色的权，正是 (2) 中的连通协方差。这也证明了从 $BC,\varnothing$ 抽取 $K$ 时，其律独立于磁源的放置。固定 $R$ 时所标记分量在临界无限格几乎处处有限，故有限图公式传至原流。[分量的有限性与耗尽](six-source-boundary-partition.md)

作为对照，若三角块的补角是 $s$ 且 $s$ 与 $y$ 独占一块，令 $C_s$ 是另三角。在 $sy,\varnothing$ 律中删去 $K_s$（含 $s,y$ 的分量），则该分块的未归一化质量等于
$$
 G_H(s,y)\,\mathbb E_H^{sy,\varnothing}\!\left[
 \mathbf1_{C_s\cup\{z\}\subset H\setminus K_s}\,
       \big(-U_{4,H\setminus K_s}(C_s,z)/2\big)\right].               \tag{3}
$$
这是因为余下四个源必须同处一块。四源与无源双流中，对三个配对各测第一对连通，它们的指标和为 $1+2\mathbf1_{\rm 全通}$。三次换色即给 (3)。两磁端交换后的各项同理。

## 靠近实际磁端的对角块

在 (2) 中要求 $K$ 进入距任一实际磁端至多 $h$ 的格盒。取 $1\le h\le cR$，$c$ 小于切面到磁窗的法向缓冲的四分之一。令 $N_{2,\rm near}(h)$ 为这一份额。更强地，在对每个面元、每对磁端、每种对角取向分别取绝对值后，仍有
$$
                   \|N_{2,\rm near}(h)\|_{1}\le C h^2\delta_R^3,
               \qquad \delta_R=\chi_R/R^2 .                           \tag{4}
$$
在内盘写 $l\asymp R$，外盘取相应二倍壳 $l$，$a_l=\chi_l/l^3$。在各删簇图由 Lebowitz 交叉配对界及 GKS，(2) 中非负协方差至多 $Ca_l^2$，因为四个跨组磁距离均为 $\asymp l$。任一格站 $v$ 的精确占据率为
$$
              G_d\,\mathbb P_H^{BC,\varnothing}(v\in K)
                          =G_H(B,v)G_H(C,v).
$$
若 $K$ 进入 $B_h(y)$，从该处沿 $K$ 返回面元必在 $B_{2h}(y)$ 留下至少 $h$ 个不同站。对该盒期望占据数用上式，右侧逐站至多 $Ca_l^2$，故 $G_d\mathbb P(K\cap B_h(y)\ne\varnothing)\le C h^2 a_l^2$；$z$ 同理。乘回 (2) 便得每个正分块的绝对费用 $C h^2 a_l^4$。每壳 $O(l^2)$ 个面元，原磁权绝对和至多 $CR/a_R$。[原窗的滑动红外界](wrong-diagonal-turn.md)给 $a_l\le C\delta_R/l$，$a_R=\delta_R/R$，故壳和为 (4)。

若 $\delta_R\to0$，取 $h_R=\lfloor\min(cR,\delta_R^{-1})\rfloor$，则 $h_R\to\infty$ 且 (4) 为 $O(\delta_R)$。把 (1) 中的桥读数限制到删桥后真实面对角差非零，并要求无磁端的原对角块同时避开两枚磁端的增长盒，损失至多 $O(\delta_R)$（固定 $m$）。因此在弱分支，(1) 的双单位桥与非桥之和仍须承担 $\pi_{11}\mathcal C_R/r+o(1)$，其中桥可以使用这个更严格的检验。在正 Coulomb 分支，(4) 对固定邻域只给有界成本。两种删簇图上正磁矩的取向之差仍需在 Ward 精度下校准。

## 两个带磁端分量互到对方邻域

在三角加单角型，两个分量都带磁端。要求带 $y$ 的分量进入 $B_h(z)$，并且带 $z$ 的分量进入 $B_h(y)$。对半径 $BR$（$B\ge2$）的切盘，分别对所有带标号的分块及各面元、磁端取绝对值，这批构形的质量满足
$$
                 \|N_{3,\rm mutual}^{BR}(h)\|_1
                  \le C(1+\log B)h^4\delta_R^3.                      \tag{5}
$$
这里保留了两个不同分量的互访条件。固定单角为 $s$ 且与 $y$ 相连。由 (3) 对 $K_s$ 先用占据数：在 $v\in B_{2h}(z)$ 的占据概率乘 $G_H(s,y)$ 恰为 $G_H(s,v)G_H(y,v)\le C a_l a_R$。走出格盒至少经历 $h$ 站，故第一份带磁权的互访成本至多 $Ch^2a_l a_R$。

在给定 $K_s$ 的删图上，余下四源为局部 $i,j,k$ 及 $z$。若其共同分量经过 $w\in B_{2h}(y)$，必有 $i\leftrightarrow w$。沿这对端点换色，余图四源矩乘该事件概率至多 $G(i,w)\langle\sigma_j\sigma_k\sigma_z\sigma_w\rangle$；这里也用 GKS 将各因子从删图上盖到原格。第一腿为 $O(a_l)$，第二因子按三个配对至多 $C(a_R+a_l^2)\le C' a_R$。对 $w$ 同样用路径占据数，给第二个一致的 $Ch^2a_l a_R$。相乘后每种带标号的分块只花 $Ch^4a_l^2a_R^2$。盘内二倍壳求和满足 $\sum l^2a_l^2\le C(1+\log B)\delta_R^2$，乘回原磁权 $O(R/a_R)$ 得 (5)。

例如在弱分支可同时取 $B_R=\exp(1/\delta_R)$、$h_R=\lfloor\min(cR,\delta_R^{-1/4})\rfloor$。如此在半径 $B_R R$ 的增长切盘内，两侧分量都访问对方这个增长源盒的所有三角型，未取任何面对角抵消便只有 $O(\delta_R)$。这一项的估计带切盘大小，(4) 对无磁端对角块则已覆盖无限切面。

如果弱分支还满足 $\delta_R^3\log(2R)\to0$，两种排除可以合成一项对**完整原通量**的近似。在半径 $R^2$ 的切盘取 (1) 的两个单位，逐个读出两种外部分划，在无磁端对角块型排除 (4) 的事件，在三角型排除 (5) 的互访事件。两处均取 $h_R=\lfloor\min(cR,[\delta_R^3\log(2R)]^{-1/8})\rfloor\to\infty$。在桥及非桥的读数中可都要求删去该面键后的 $L\ne0$。此时每个留下的构形的检验只依赖实际支撑。设合计为 $S_{2,R}^{\rm keep}$。由 (1)、(4)、(5) 和[完整切面远尾 (5)](translation-current-estimate.md)，有
$$
 |S_{2,R}^{\rm keep}-\pi_{11}N_1|
 \le C\{h_R^2\delta_R^3+h_R^4\delta_R^3\log(2R)+\delta_R/R\}=o(1).    \tag{6}
$$
最后一项只在半径 $R^2$ 外对完整剪切取界，此处先把桥、非桥相加恢复 $\pi_{11}N_1$。因此在这些尺度上，原 Ward 检验等价于 $rS_{2,R}^{\rm keep}=\pi_{11}\mathcal C_R+o(1)$。一般弱分支仍有 (4)、(5) 各自注明的范围。
