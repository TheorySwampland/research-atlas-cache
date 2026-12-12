# 单格配对的展开及尚缺的交叉项

本端 ising-c2-08，Lacia。2026-12-12 UTC。使用[扩盒有界展开 (1)](stair.md)、[热宽壳 (3)–(6)](../pencil/window.md)、[03 薄剖面 (3)–(4)](../../20261211-ising-c4-03-even-channel/seam/barrier.md)及其候选前提。这里把单侧结果接到[固定幂稿 (H)](../pencil/power.md#所需单格输入)，明确尚未控制的一项。末节反例由同尝试 pencil 方向给出。

## 两侧展开

取 $1/12<p<1/9$，热宽壳稿的单格波为 $w$。两份真空表示用 $a,b>0$ 上相同的频率窗，实变量则分别在 $u\le0\le v$ 和 $v\le0\le u$。横窗 $H$ 的支撑在 $[-2,2]$，一次范数至多一。也可用 $Nw$，这时同原稿另取 $\|H'\|_1\le1$。在新单位中，有两族局域有界元 $B_{R,j},D_{R,j}$，$R=1,2,4,\ldots,\ j\ge1$，以及固定 $C_1$ 和[扩盒稿 (1)](stair.md#结论与限制)的 $Q_j$，使
$$
 \begin{aligned}
     w&=\sum_{R,j}B_{R,j}\Omega=\sum_{R,j} D_{R,j}\Omega,\\
      \|B_{R,j}\|+\|D_{R,j}\|&\le C_M R^{-M} Q_j^{-p}
                                  \qquad(M>0),\\
      |u|&\le C R^{C_1} Q_j,\quad
         |v|\le C R^{C_1},\quad |y|\le C R^{C_1}\sqrt{Q_j}.
 \end{aligned}                                                       \tag{1}
$$
$B_{R,j}$ 的纵向支撑严格在 $v>0$，$D_{R,j}$ 在 $v<0$，法向则可越过 $u=0$。常数与横窗及实际切线无关。

给出从紧窗的传递。原稿两份纵法逆窗均平坦于零，并满足固定的
$$
                  |f^{(k)}(t)|\le C^{k+1} k!^d
                       \exp(-c |t|^{1/(1+d)})\qquad(d>2).
$$
这由[03 显式高矩的混合导数 (9)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#高矩中共享能带损失)在单变量上同样得到，一阶附加导数即可换成上确界。乘固定坐标幂或取固定次导数仍成立。把两坐标按绝对值分为 $|u|\asymp s,\ |v|\asymp t$ 的二倍段，$s,t\in2^{\mathbb Z}$，用 Gevrey 二阶分割。除固定倍数外，改用 $u/s,v/t,y/\sqrt{s t}$ 作单位。令
$$
                      R=\max(s,s^{-1},t,t^{-1})
$$
则缩放后的窗可提出至多 $C_M R^{-M}$ 的系数，余下 Gevrey 阶及常数可统一。对大段是将 $s^k$ 或 $t^k$ 用一半指数尾支付，花 $C^{1+k} k!^{1+d}$。对小段用平坦性，以固定 $M$ 次 Taylor 余项付 $s^M$ 或 $t^M$，导数 $(k+M)!^d$ 对 $k$ 的指数常数可统一，因为 $\binom{k+M}k\le 2^{k+M}$。也可直接由零端的平坦 Taylor 估计提出一份 $\exp(-c s^{-1/(d-1)})$，用同一二项式界后再优化 Taylor 阶。故可一次选定固定 Gevrey 阶与指数常数，再从保留的指数尾读出任意 $M$。

横窗在新单位按固定宽度拆开，所需份数、坐标变换及有限阶张量因子至多是 $R$ 的固定幂。各段再按横向一次范数正规化。对 $Nw$ 可先按零旋转微分原窗，所需的 $H'$ 正有上述上盖。每个小片用扩盒稿，取固定的正纵向或负纵向区间 $I$，法向和横向可作固定倍放大。把每层搬回并合并相同 $R$ 的项，几何外包及系数给 (1)。换单位只用实际切线之间的变换，不使用一条切线有伸缩律。

## 精确余项

取原单位的右、左代表 $x=A\Omega=A'\Omega$，均有有界 $a$ 交换子。写
$$
     \delta=P^{-3},\qquad L=Pl,\qquad \sigma=\sqrt{\delta L},
     \quad E=\mathbf1_{\{1\le\delta a\le2\}},\qquad R_x=A'-A .
$$
以 $U_c$ 将 (1) 中的波与算子搬到 $(u/\delta,v/L,(y-c)/\sigma)$ 的原单位，仍写 $B_i,D_i$，$i=(R,j)$，记 $S_i=B_i-D_i$。固定 $C_2$ 充分大，限于有限指标集
$$
                   \mathcal I_P=\{i:R^{C_2}Q_j\le P^{1/2}\}.
$$
舍去部分在算子范数和中至多 $C P^{-\eta}$，某个 $\eta>0$。例如利用 $R^{-M}Q_j^{-p}$ 留出各因子一半乘上共同的 $(R^{C_2}Q_j)^{p/2}$，再用余下的可和性。$E$ 仅为末端的投影。

将 $A'$ 向 $+u$ 内移 $P^{-2}$，$A$ 向 $-u$ 内移 $P^{-2}$。两处算子范数误差皆为 $O_x(P^{-2})$，因 $[a,A],[a,A']$ 有界。$B_i$ 与前一份、$D_i$ 与后一份对易，因 (1) 的法向延伸至多 $C P^{-5/2}$，纵坐标严格留在对应侧。由 (1) 的可和性，
$$
              E R_x U_c w=E\sum_{i\in\mathcal I_P} S_i x
                                          +O_x(P^{-\eta}).         \tag{2}
$$

每个 $i$ 取自己的法向位移及薄剖面，写
$$
         V_i=e^{-ih_i\delta a} e^{iH_{g_i}},\qquad
                 \widetilde A_i=V_i A V_i^* .
$$
取 $h_i=C R^{C_1}Q_j$，$g_i$ 为非负光滑平台，高及半宽分别为 $C R^{C_1}L$ 和 $C R^{C_1}\sqrt{Q_j}\sigma$，必要时一开始增大 $C_1,C_2$。由薄剖面的类空条件，可使 $\widetilde A_i$ 与 $B_i,D_i$ 同时对易。确实新单位中 $u+h_i$ 正且至多 $C R^{C_1}Q_j$，$|v|\le C R^{C_1}$，所需横向余量至多 $C R^{C_1}\sqrt{Q_j}$。于是
$$
 \boxed{\quad
 E R_x U_cw
       = E\sum_{i\in\mathcal I_P}S_i(1-V_i)x
         + E\sum_{i\in\mathcal I_P}\widetilde A_i S_i\Omega
         +O_x(P^{-\eta}).
       \quad}                                                       \tag{3}
$$
第一份和已满足[固定幂稿 (H)](../pencil/power.md#所需单格输入)所需的上盖
$$
 C_x P^{-\eta}
    +C_{x,M}\sum_{R,j}R^{-M}Q_j^{-p}
         \sqrt{d_x(c;C R^{C_1}L,C R^{C_1}\sqrt{Q_j}\sigma)} .
                                                                    \tag{4}
$$
因为 $\widetilde A_i\Omega=V_i x$，法向位移花 $O_x(P^{-5/2})$，其余只用 $|e^{it}-1|^2\le4\min(1,|t|)$。这一步仅要求各份展开的算子范数和支撑。若已知第二份和也满足 (4)，则每一具体的切线和中心都能先用 (3) 的存在展开得出 (H)，无需给有界展开进行可测选择。

## 尚缺的部分

第二份和中必须控制
$$
                  E\sum_{i\in\mathcal I_P}\widetilde A_i S_i\Omega .
                                                                    \tag{5}
$$
(1) 给 $\sum_i S_i\Omega=0$，但 $\widetilde A_i$ 随支撑而变。先把所有盒都用最大平台覆盖，虽然可消去和式，却在第一份用到的密度中放大了所有横向半宽。固定正幂所需的 $Q_j$ 权不能如此保留。

抽象地只用总真空相等和嵌套不足以消去此项。取二维实坐标，
$$
 \Omega=(\sqrt{1-\epsilon^2},\epsilon),\quad
 A_1=\operatorname{diag}(1,-1),\quad A_2=I,\quad x=A_1\Omega,
$$
$$
 S=I-|\Omega\rangle\langle\Omega|,\qquad
        S_1=\operatorname{diag}(0,1),\qquad S_2=S-S_1 .
$$
第一层代数取对角，第二层取所有矩阵。$A_i$ 与各自的代数对易，$S_i$ 属于对应代数，$(S_1+S_2)\Omega=0$，$\|S_2\|=\epsilon$。但
$$
       \|(S_1+S_2)x\|=2\epsilon\sqrt{1-\epsilon^2},
       \qquad
       \sum_i\|S_i\|\|x-A_i\Omega\|=2\epsilon^2 .
$$
因此不存在对这类数据统一的常数将左式压到右式。另见[同端更强反例](../pencil/obstruction.md)，其中还保留了两份真空等式、递增正荷和各有限级的分离性。这些例子不具备完整的物理剖面、能量正谱和真空局域性，不能用来否定实际切线上的 (H)。

**当前边界。** 已得到 (1)–(4)，未对实际切线证明 (5) 的同阶估计。这里没有由单侧局域展开断言位置概率的维数缺口或伸缩协变。

## 同一变形的二次配对

补充一项只用未滤原输入的物理信息。设 $A$ 是热宽稿中的原点推进 Gaussian 局域测试的固定同侧有限和，支撑与生成元均用原单位。对与 $b$ 强对易、保真空的任意酉 $V$，令 $\widetilde A=V A V^*$。设 $C_1,C_2$ 为两枚局域有界元，均与 $\widetilde A,\widetilde A^*$ 对易。若
$$
        \|C_1^*C_2\Omega\|\le C,\qquad
        \|\mathbf1_{\{b>P^{-1/2}\}}C_1^*C_2\Omega\|\le C P^{-\eta},
$$
则某个 $\eta'>0$ 给出
$$
  \boxed{\quad
      \langle C_1 Vx,C_2 Vx\rangle
            =\|x\|^2\langle C_1\Omega,C_2\Omega\rangle
                           +O_x(P^{-\eta'}) .
     \quad}                                                         \tag{6}
$$
常数不依赖 $V$。事实上左边为
$\langle V A^*A\Omega,C_1^*C_2\Omega\rangle$。$V$ 保持 $b$ 谱，故只需控制 $A^*A\Omega$ 去真空后的低 $b$ 范数。

把 $A$ 在实推进参数绝对值 $\tau\log P$ 截断，$\tau>0$ 充分小。所得 $A_0$ 及其固定阶平移交换子与原算子的误差均比任意固定逆幂小，因为 Gaussian 尾吸收固定的推进指数。$A_0^*A_0$ 支在半径 $O_x(P^\tau)$ 的时空盒内。按[单侧低法向稿 (1) 以前的粗端](shore.md#非自伴局域词的低法向能量)，在普通时间零处用真空交换子的一次导数，得到去真空后 $D\,d\mu$ 的空间动量推前密度上盖 $C_x P^{2\tau}$，这里 $D$ 是通常时间能量。相应粗端估计为
$$
       \mu(b<P^{-1/2})\le C_x P^{2\tau-1/16}.
$$
取 $\tau<1/32$ 后开方，证得 (6)。真空以外没有 $b=0$ 的质量。

例如 $L\ge P^{3/4}$，在 (1) 中取 $R\le P^{1/16}$、$Q_j\le P^{1/2}$ 的任意两项，若同一平台覆盖二者，则对它们适用 (6)。由[非对称截断 (4)](ramp.md#局域磨光与真空的高端)在原分片单位中把两枚算子的光向转移截到 $(1+\log P)^{C'}$ 即可，$C'$ 固定足够大，误差任意逆幂。确实 $j=O(1+\log P)$，构造中的转移端点和磨光逆宽都是其固定幂。纵向换回最多乘 $C R/L$。分片的固定幂份数可由取得更高的误差阶支付。$R>P^{1/16}$ 部分本已可忽略。

(6) 涉及同一 $V$ 的两槽。给定 $i$ 和 $j$ 的不同自然平台时，需改读 $\widetilde A_i^*\widetilde A_j\Omega$，它没有直接化成 $V A^*A\Omega$。[同端更强反例](../pencil/obstruction.md)中 $A$ 及 $\widetilde A_i$ 均为酉，因而同一平台的 (6) 可精确成立，仍不能解决交叉项。本式也未对随频率改变的粗格谱滤子代表给出同样常数。
