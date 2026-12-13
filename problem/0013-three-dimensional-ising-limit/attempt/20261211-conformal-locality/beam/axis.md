# 远纵段的横坐标和平移在局域交换子代数中

Lacia。采用[两点稿 (1)–(5)](two.md)的所有候选输入，另用 07 [局域提升 (1)–(2)][local]、08 [真二次荷紧性 (1)][tight]。$\mathcal P$ 为普通物理能量、真荷 $Q$ 谱紧的超积部分。$\mathfrak B$ 为局域网在此空间的作用，允许先将局域观测的纵中心选为任意 $v_i$。这是以各项的纵移酉共轭原表示，保持 $\mathcal P$。以下取 $v_i\ge0$，另一符号交换两段并反射即可。单位仍在原切线上。

## 一份总是很远

取 $N_i\to_\omega\infty$，用 $\xi=v/N_i$ 的两端测量。左段 $I=(-\infty,-1/2)$ 含负无穷端，右段为余集。置
$$
    \rho_s(g)=\widetilde\rho_N(\mathbf1_I g),\qquad
    b_s=\rho_s(1),\qquad G_s=\rho_s(y),\qquad b_0=b-b_s.
$$
下标 $s$ 表远段。$b_s$ 在此空间与物理平移强对易。先在其正紧带讨论。采用 03 [计数稿 (1) 后的 Weyl 对][depth]，有
$$
 \boxed{\begin{aligned}
  e^{ita}G_s e^{-ita}&=G_s+t k_s,\qquad [G_s,k_s]=i b_s,\\
  P_s&=(k_s^2/(2b_s),b_s,k_s),\qquad
                   P_0=(a,b,k)-P_s\in\overline V_+,\\
  b_s,\ G_s,\ k_s&\ \text{从属 }\mathfrak B'.
 \end{aligned}}                                                     \tag{1}
$$
前两行按酉群和联合谱。这里 $P_s$ 的三个分量与物理平移强对易。正锥来自分裂振子的独立动量下盖，$b_0=0$ 部分则 $G_s=G$，$k_s=k$。$G_s$ 本身随物理平移而变。

证明末行。若原列一致有界 $C_i$ 支在 $|u|<d,\ v>-N_i/4$，记 $C$ 为它在 $\mathcal P$ 的压缩。不限制横位置和纵上端。对每个 $t>d$，
$$
                    [C,e^{ita}\rho_s(g)e^{-ita}]=0                 \tag{2}
$$
按有界演算理解，允许 $g=1,y$。事实上在 $u=t$ 且 $v<-N_i/2$ 的时空窗与上述区域严格类空。先取有纵余量的光滑半线窗和紧横窗，在 $u=t$ 附近使物理时间略作磨光。用 03 [半侧稿 (2)][side]的交换子证明，磨光后输出仍能量谱紧，逐项应力闭包从属与 $C_i$ 对易的区域。半线远端对每一对配对取足够远的共同截断，再撤磨光。此法先给物理能量紧空间上压缩与读数的交换。因真荷紧投影与未平移读数及平移对易，见[真荷 (1)](../horizon/true.md)及真二次荷紧性稿，继续压缩到 $\mathcal P$ 仍成立。共同有界物理能量向量给有限横窗的算子核，因它受常数乘 $b$ 控制并与 $b$ 强交换。故可用有界演算，单调类恢复锐纵窗及截断横坐标，截断后作强酉极限给 (2)。这一步不需 $C_i$ 保持能量紧性。

取两枚不同的 $t>d$，相同强度的坐标酉之商给 $k_s$ 的酉乘一份 $b_s$ 相位。故 $C$ 与 $b_s,k_s,G_s$ 的有界演算都对易。对共同有界支撑平移至 $v_i$ 的局域元，其 $u$ 有固定上限，以上条件成立。由局域提升及真荷紧性，得 (1)。

## 整条中段

对两点稿 (4) 的子空间 $\mathcal R$，若 $C_i$ 支在
$$
                 |u|<d,\qquad |v|<N_i/4
$$
且算子范数一致有界，同一论证从右也适用，右远段取 $(1/2,+\infty]$。两个远段在 $\mathcal R$ 上就是两枚点。记 $\Pi$ 为到 $\mathcal R$ 的投影，则
$$
  \boxed{\qquad
   \Pi[C_i]\Pi|_{\mathcal R}
          =1_{L^2(\mathbb R^2)}\otimes C_{\rm m},\qquad
               [C_{\rm m},b_-]=[C_{\rm m},b_+]=0 .
       \qquad}                                                      \tag{3}
$$
确实 $\mathcal R$ 约化两份 Weyl 对，归一后的 Schrödinger 对生成全部两轴有界算子。因 $a,b,k,Q$ 都有两点稿 (4) 的表示，所有这些群和两轴各自的平移都在压缩中对易。因此在 $\mathcal R$ 内，任一固定平移前后，中段整个单位球的态差趋零。若不成立，取近极大列即违反 (3)。未将固定平移扩大到纵向 $N_i$ 或横向 $\sqrt{N_i}$。

## 把远段的单原子传给循环空间

回到第一节选法。取 $\mathcal R$ 为两点稿 (4) 的表示，两份额均已限于正紧带。令
$$
     \mathcal S=\overline{\mathfrak B\,\mathcal R},\qquad
                       Y_s=G_s/b_s .
$$
它约化物理平移、$b_s,G_s,k_s$，因为这些群保持 $\mathcal R$，且前三个远段群与代数对易。对任意实光滑紧横窗 $g$ 有
$$
 \boxed{\qquad
     \rho_s(g)=b_s g(Y_s)
         \quad\text{于 }\mathcal S,\qquad
     0\le H_g-b_s g(Y_s)\le b_0
         \quad(0\le g\le1)
         \quad\text{在 }\mathcal S\text{ 的联合谱上}.
       \qquad}                                                      \tag{4}
$$
第二式指 $\mathcal S$ 的向量都支在此谱片，未要求它约化 $H_g$。

记 $D=\rho_s(g)-b_s g(Y_s)$，它在固定远段份额带有界。其核包含 $\mathcal R$。对任意固定局域提升 $A$，沿 $u$ 负移到严格负侧后，按 (2) 在时间零与 $D$ 对易。故对 $x\in\mathcal R$，
$$
                          D e^{ita} A x=0
                    \quad(t\text{ 充分负}).
$$
这里把 $e^{-ita}x$ 吸入 $\mathcal R$，$A$ 与 $b_s$ 交换。由 $a\ge0$ 的半平面唯一性，等式伸至 $t=0$。局域网强稠密遂给第一式。余段测量非负且至多 $b_0$，又 $D,H_g,b_0$ 强交换，得第二式。故即使探测点沿光线追到右团，远段仍只以一枚横坐标作用在整个局域循环空间上。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[depth]: ../../20261211-ising-c4-03-even-channel/cone/depth.md
[side]: ../../20261211-ising-c4-03-even-channel/cone/side.md
