# 从原格的固定深度切分传到实际切线

本端 Lacia，ising-09。接[磁荷稿 (6)](charge.md)。本页核对[随机切口](../cosine/seam.md)、[原格跨项](../cosine/join.md)、[固定深度切分](../cosine/spill.md)及[逐站分配](../cosine/packet.md)的使用范围。先给出原格单表版本，再在每个固定有界窗上作稀疏逼近。上游候选状态不变。

## 单表与随机矩形

原格记号按[固定深度切分](../cosine/spill.md)。一份有限正实场支在边长 $R$ 的半开立方中，$R$ 是二次幂，站距下限 $L\to\infty$，$\theta=g(R)Q\to0$。用 $\xi=\mu_h$ 表全表磁荷分配，$\rho$ 为原格三标核。设先后作至多 $B$ 次坐标平面切分，每次切开当前一枚矩形，条件于此前切分的面坐标密度至多 $B/R$，允许根据已知历史停止或选盒。令 $D$ 遍历底盒。$\mathcal A^\times(\xi)$ 表 $\tfrac16\sum\rho(i,j,l)\xi(i)\xi(j)\xi(l)$ 中至少两枚标处于不同底盒的部分。则
$$
 \begin{aligned}
      \Delta Q&=\sum_D Q(h\mathbf1_D)-Q,\\
      0\le\mathbb E\Delta Q&\le C_B F_R,\qquad
        |\mathbb E(\Delta Q-\mathcal A^\times(\xi))|
                           \le o_B(1) F_R ,                       \tag{1}\\
 F_R&=\sum_{j=0}^{\log_2 R}2^{-j/2} g(2^{-j}R)^2
             \sum_i \xi(i)\xi(B_{2^{-j}R}(i))^2 .
 \end{aligned}
$$
这只用[固定深度切分 (1)](../cosine/spill.md)中首个等式的证明。该稿开头的两表极值假定用于其第二个等式，本页不把任意场当作极值表。下面逐项说明变动。

* 每一预选边长 $s$ 的盒碰到任一切面的概率至多 $C_B s/R$，任一站在宽 $\delta R$ 边带内的概率至多 $C_B\delta$。由各步条件密度及并集界即可，连将所有面延为完整平面也可。将底盒按有限树中的编号表列出，未用编号视为空。任何一份编号对应的集合与补集区分同盒内两站时必有切面碰盒。这给[切口上盖 (1)](../cosine/seam.md)所需的概率，不对已选完整分区再取条件。逐块合并即得 $\mathbb E\Delta Q\le C_B F_R$。近碰撞三标的取舍用相同概率，原直径不超过 $2^{-n}R$ 的跨项均值至多 $C_B 2^{-n/2} F_R$。
* 去掉所有距切面至多 $\delta R$ 的站。任一编号内的被删部分的边界仍只用有限张面，平行移面后的小盒命中概率仍为 $O_B(s/R)$。按[切口上盖 (2) 及末段](../cosine/seam.md)，在 $\Delta Q$ 的改变中只付 $o_{B,\delta\downarrow0}(F_R)$。具体地，删一组中一部分后，改变等于保留同组部分作背景下，被删部分与其余组的混合损失。它至多为被删部分与原始补集在零背景下的混合损失。此处先送 $\theta\to0,L\to\infty$，再送 $\delta\downarrow0$。
* 另取独立平移的小网格，边长 $\varepsilon R\ll\delta R$，去掉小格面的窄带，宽 $\tau\varepsilon R$。固定前述参数，同理对 $\Delta Q$ 至多付 $o_{B,\delta,\varepsilon,\tau\downarrow0}(F_R)$，其中只让最后一项 $\tau$ 先变小。大组之间相距至少 $2\delta R$，小片直径至多 $\varepsilon R$，不同小片相距至少 $2\tau\varepsilon R$。按[有限组跨项 (1)](../cosine/join.md)逐组加入，得到以各小片独立分配之和计算的跨大组三标主项。相对误差 $O((\varepsilon/\delta)^\gamma)$，另有 $o_{B,\delta,\varepsilon,\tau}(g(R)^2Q^3)$。相对项的常数不依小片总数。
* 各独立小片分配都逐站上盖整表在其上的分配。它们与该限制的质量差之和的均值至多 $C_{B,\delta,\varepsilon,\tau}F_R$，对每片用一次[随机切口 (1)](../cosine/seam.md)即可。固定切分参数时，片数有固定上盖，独立荷总和逐样本至多为原荷的该倍数。由于 $F_R=o(Q)$，独立荷总和的三次矩至多 $(1+o(1))Q^3$。故大组三标主项均值至多 $C_\delta g(R)^2 Q^3$，可在内层极限后让 $\varepsilon/\delta$ 变小。又可将分配换回整表在所留位置的限制，所付均值至多 $C_{B,\delta,\varepsilon,\tau} g(R)^2 Q^2 F_R=o(F_R)$。
* 最后恢复被删位置。直径大于 $2^{-n}R$ 的原三标均值改变至多 $C_{B,n}(\delta+\tau)g(R)^2 Q^3$，较小者已由第一步上盖。按原稿先固定 $n,\delta,\varepsilon,\tau$ 送原格列，再依次送 $\tau,\varepsilon,\delta$ 至零，末送 $n\to\infty$。由 $g(R)^2Q^3\le F_R$ 得 (1)。

## 固定窗的稀疏格逼近

取实际切线 $Z$ 的实现列，物理格宽 $1/S\to0$，场单位 $u_S$，故 $u_S^2G_{\rm lat}(0,\lfloor sS\rfloor e_1)\to K_Z(s)$。此处 $G_{\rm lat}$ 是原格二点，$g$ 仍是其轴值平方根。给定非负有界紧支体密度 $v$，将物理空间按边长 $d_S/S$ 的立方分割，$d_S=\lfloor S^{1/4}\rfloor$，每枚立方取一枚同相对位置的格站，给它实际格剂量 $u_S\int_{\rm 胞}v$。写 $Q_S,\xi_S$ 为格上的荷及分配，后者按物理位置记。则
$$
      Q_S/u_S\longrightarrow Q_Z(v),\qquad
      \xi_S/u_S\rightharpoonup
                        v(x)\int_0^1 b_Z(sv;x)\,ds\,dx .            \tag{2}
$$
此处先固定整个 $v$，不主张任意峰值下一致的格宽速度。

证明可用[稀疏互异站展开 (6)](../../20261211-ising-kac-fold/extremal/screen.md)或直接保留自配对。所选疏度下 $u_S^2(d_S/S)^3\to0$，故每行零距离二点的权重至多 $\|v\|_\infty u_S^2(d_S/S)^3=o(1)$。其余距中心至多 $\epsilon$ 的点，二点乘 $u_S^2$ 后的加权行和至多 $C_v\epsilon^{3-2\beta}$，按疏格计数和滑动幂即可。用逐点磁矩及带一远腿的传递，奇阶远端系数以一条无权腿及其它配对上盖，偶矩用 Wick 上盖。对每固定阶，任何近碰撞带都可先删去。若相关两点不在同一对中，先对各自的另一端求行和，再用两点靠近的质量上盖。由此全部固定阶和均收敛。指数幂级数的紧集尾用配对数和全行和上盖可统一去掉。相同证明允许另标一份连续有界位置函数乘原密度，故对 $s v$ 的磁荷沿该方向的一阶导数收敛。用 GHS 的 $0\le b\le1$ 及 $s\in[0,1]$ 积分得 (2)。也可由[远端系数 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)先取固定远窗，再一致送远。

固定一套有限矩形切分，(2) 对每个底盒的截断也成立。疏格按所选代表站的位置分配，被切到的疏格胞总质量趋零，磁荷误差由质量上盖。固定原切线和 $v$ 时，$\xi_S/u_S$ 逐站上盖为相应疏格质量，因此三标积分的近碰撞也一致可去。用 $u_S^2\rho_{\rm lat}$ 作核，指示三点不全在同一底盒，得
$$
  \mathcal A^\times(\xi_S)/u_S
          \longrightarrow A_Z^\times\left(
                      v(x)\int_0^1 b_Z(sv;x)\,ds\,dx\right).        \tag{3}
$$
这是分离传递及二点行和的同一论证。切分面为体积零集。底盒数的共同上盖和三标绝对积分上盖允许固定输入时再对随机分割积分。

## 折扣和与对角极限

对[磁荷稿 (6)](charge.md)的 $C$ 先给定其位置、形状、尺度 $a$ 和组宽 $d$，取 $v=h\mathbf1_C$ 或 $g\mathbf1_C$，分别令 $Z=X,Y$。取二次幂 $R\in[2r_a S,4r_a S)$，足以容纳所有疏格站。物理随机切口乘 $S$ 后的切面坐标条件密度至多 $C_d/R$，总面数有同样只依 $d$ 的上盖。因此 (1) 可直接应用，而底胞不必嵌在原格的二进网投影中。

若 $\nu$ 是 (2) 右侧分配，则
$$
  \limsup_{S\to\infty}F_R/u_S\le C W_a(\nu),\qquad
  \limsup_{S\to\infty}g(R)Q_S\le C G(r_a)|\nu| .                     \tag{4}
$$
首式对固定距离层可先抽 $R/(S r_a)$ 的收敛子列，球边界零测及 (2) 给各项极限。其半径只与 $r_{a+j}$ 差固定倍，$j\ge2$ 时可用第 $a+j-2$ 层上盖，前两项用直径至多 $r_a$ 的整份分配上盖。$K_X,K_Y$ 双向定倍可比。去尾用[整盒容量及分配](../cosine/reserve.md)，各未加权项除以 $u_S$ 至多 $C Q_S/u_S$。第二式直接由 (2) 和轴二点传递。

若[磁荷稿 (6)](charge.md)的前两行对某固定 $d$ 不存在统一趋零模，可取 $a\to\infty$ 的违反列，选每一项自己的 $S$ 用 (2)–(4) 使非零误差小于 $W_a(\nu)$ 的任意预定小倍数。非空时 $W_a(\nu)\ge K_a|\nu|^3>0$。由 (1) 的弱胞上盖在磁荷稿中的版本及 $y_C\le C x_C$，对角列上 $g(R)Q_S\to0$，且站距 $d_S\to\infty$，与本页 (1) 矛盾。末行同理。由此证得切线版，未对所有 $a,d$ 预设共同的原格收敛速度。
