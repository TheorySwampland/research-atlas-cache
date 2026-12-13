# 两点等号波沿任意纵移都给局域真空

Lacia。题定模型，采用[两点 (1)–(5)](two.md)、[远段 (1)–(4)](axis.md)、[扣动量 (1)–(3)](part.md)全部候选条件。另用 07 [窄窗磁点 (2)–(5)][point]、[多磁字 (1)][word]、[算子夹取 (1)][bridge]、[整面消去 (3)][vanish]和所列上游。本页不需要先将固定光轴的全线应力从属于局域网。

## 结论

记 $\mathcal R$ 为两点稿 (4) 中的两轴空间，已在总量及各份额正紧带内，$z=[z_i]\in\mathcal R$ 为单位波。允许沿任何原列纵位追踪。对每个固定有界菱形 $O$，
$$
   \boxed{\qquad
     \lim_\omega\ \sup_{\lambda\in\mathbb R}
          \|(\omega_{z_i}-\omega_{\Omega_i})
              |_{\mathcal M_i(O+\lambda e_v)}\|=0 .
           \qquad}                                                  \tag{1}
$$
这里取代数整个单位球，$z$ 可以有任意两轴外波。尚未断言将所有纵移的代数先取并再生成后仍有 (1)。

取任意纵位列 $v_i$，按超滤选符号，先设 $v_i\ge0$。用远段稿的表示，将 $O+v_i e_v$ 读成 $O$。左段是远段，下标 $s$，余段下标 $0$。取 $\mathcal S=\overline{\mathfrak B\mathcal R}$。在 $\mathcal S$ 中，$P_0=P-P_s$ 有前向锥谱且实现局域平移，$P_s$ 的三个分量均与全局代数和物理平移强对易。$P_0$ 在 $\mathcal R$ 上为
$$
        (a_0,b_0,k_0)=(p^2/(2l),l,p),\qquad
                    l=b_+,\quad p=\sqrt l\,P_+ .                   \tag{2}
$$
$P_+$ 为两点稿的右横轴动量。特别 $\mathcal R$ 为活动质量零的平移约化子空间。记 $Y_0=X_+/\sqrt l$。对 $0\le g\le1$ 的光滑紧窗，有
$$
   A_g=H_g-b_s g(Y_s),\qquad
   A_g|_{\mathcal R}=l g(Y_0),\qquad
            0\le A_g\le b_0\quad\text{在 }\mathcal S\text{ 的联合谱上}.
$$
$A_g$ 仍在较大的真荷紧空间上定义。最后的谱包含来自远段稿 (4)，不以单独测量 $A_g$ 后仍在 $\mathcal S$ 为前提。

## 一枚磁点不能降活动纵动量

令 $\xi\in\mathcal R,\ \eta\in\mathcal S$ 在共同有界物理能带内，$b_0$ 谱分别在 $[d+\gamma,\infty)$ 和 $[0,d]$，$\gamma>0$。则对每个时空点 $x$，
$$
                  \boxed{\qquad
                     \langle\eta,\Phi(x)\xi\rangle=0 .
                      \qquad}                                      \tag{3}
$$
先按物理平移将点移到本坐标的原点。若 $\eta$ 在 $b_0=0$，这是扣动量稿 (3) 与 (2)。故只须再设 $b_0\ge c>0$ 于 $\eta$。后续常数可依赖 $c$，最后只在原来的物理能带夹取里去除此限制。

取相继扩大的三个小窗 $g_j(y/h)$，$0<h<1$，各窗近零为一，后一窗在前一窗支撑附近为一，$0\le g_j\le1$。记相应 $A_g$ 为 $A_j$。磁点型与
$$
         F_j=b_0-A_j=(b-H_{g_j(\cdot/h)})
                           -b_s(1-g_j(Y_s/h))
$$
的酉按型对易。第一项用[零面共轭 (1)][phi]。第二项在局域交换子代数中，群在固定 $b$ 带保持 $\sqrt a$ 图。确实 $a=k_s^2/(2b_s)+a_0$，$a_0$ 与 $Y_s$ 强对易，后一条由远段 Weyl 公式和 $G_s(t)=G_s+t k_s$ 得出。因此第二个酉只需普通一维乘子估计。对任意 Schwartz 磁窗先用物理能带间的局域截断，再用半阶图上的连续性撤能量截断，最后以时空近似单位读点。详细地，若第二个酉不保普通能带，可先在作用前后用更高阶能量图。对固定 $h$，光滑乘子在远段正紧 $b_s$ 带保每阶物理能量图，因为 $k_s$ 的各阶交换子有界。实磁窗可先作有界谱截断，或对局域磁指数酉取导，故与该酉交换。点型撤窗只用 07 点型稿 (2) 的带间估计。两项强交换，得所需的换槽。固定各纵带后，对 $F_j$ 作光滑演算也可换槽，因两个酉的半阶图费用随参数至多多项式。

在 $\eta$ 上 $F_1\le d$，在 $(1-A_2 b_0^{-1})\xi$ 上 $F_1=b_0\ge d+\gamma$。光滑分隔后可把输入换成 $\xi_2=A_2 b_0^{-1}\xi$。在 $\xi_2$ 上 $F_3=0$。将 $F_3$ 移到第一槽，得到
$$
        \langle\eta,\Phi(0)\xi\rangle
           =\langle A_3 b_0^{-1}\eta,\Phi(0) A_2 b_0^{-1}\xi\rangle .
                                                                    \tag{4}
$$
在第二次换槽中只须对 $b_0^{-1}\eta$ 使用型交换。谱片条件不需要 $A_3$ 与 $a$ 交换。
对任一上述输入 $w=b_0^{-1}\eta$ 或 $b_0^{-1}\xi$，有
$$
                  \|A_j w\|\le C h^{1/2},\qquad
                \|\sqrt a A_j w\|\le C h^{-1/2} .                  \tag{5}
$$
总荷部分直接用 07 点型稿 (5)。远段部分用 $k_s^2\le2b_s a$ 和共同能带得到 $k_s$ 紧带，故一维 Fourier 界给远段坐标密度一致有界。乘 $g_j(Y_s/h)$ 得首项，求一阶导后得次项，剩下的 $\sqrt{a_0}$ 可直接移回。按该稿 (4) 后的二幂求和，在 (4) 两端限住 $b$，$\sqrt a$ 以 $h^{-1}$ 为首带，上方第 $n$ 带付 $C h^{1/2}2^{-n}$。两端带号 $n,m$ 时磁点付 $C h^{-\beta}2^{\beta\max(n,m)}$，$\beta<1$。故 (4) 为 $O(h^{1-\beta})$，证 (3)。

## 整面消去

(3) 传给全部 Schwartz 磁乘积和固定的应力测试。具体用 07 多磁字稿 (2) 的半轴法，以 $b_0$ 作生成元。两端都在 $\mathcal S$，它约化物理平移和局域表示，因此磁场保持其中的光滑域。$b-b_0=b_s$ 与磁场强交换，$b_0$ 的酉故实现同一纵移。$\mathcal R$ 在此酉下不变。其余独立平移延拓只用物理正谱及固定阶图上盖。最后用 07 算子夹取稿 (1) 于给定两带。取伴随，得任一应力能带夹取在 $\mathcal R$ 上的压缩与 $l$ 强对易。

取转移在紧类空小片、对一枚适当类时轴严格降能的 Schwartz 应力 $A$。记 $\Pi$ 为到 $\mathcal R$ 的投影，$E_L$ 为物理时间能量带。令 $T=\Pi E_{L'} A E_L\Pi$。按 07 整面消去稿 (3)，对所选类时轴的正交空间面有
$$
        \int_{\mathbb R^2}\|T U_0(\mathbf x)w\|^2d^2x
                                \le C_{A,L,L'}\|w\|^2
                          \quad(w\in\mathcal R).                    \tag{6}
$$
这里先对物理平移使用原网整面估计，再去掉 $P_s$ 的相位。确实 $\Pi$ 约化 $P_s$，其酉与能带及应力夹取交换。沿列选的 $v_i$ 无费用，先把它放入输入与输出的共同位移即可。固定 $l$ 后 (2) 的空间动量在一条零面积曲线上，任一固定 Lorentz 换轴后仍是如此。因 $T$ 与 $l$ 强对易，按 $l$ 分解并用向量 Plancherel 得 $T=0$。只须在包含给定固定波及其在 $T,T^*$ 和平移下轨道的可分约化子空间中做分解。

有限分割后全部紧类空转移应力在 $\mathcal R$ 上的压缩为零。现在取两个普通光轴 $n(t),n(t+1)$，$1<t<2$，与[固定轴稿](edge.md)相同。按 07 [角平均 (2)][angle]及[普通角稿 (2) 后][ordinary]，对每个光滑横窗 $g$ 有
$$
       (1\otimes\Pi) H_{s,g}(1\otimes\Pi)=0,\qquad s=t,t+1
                       \quad\text{于普通角空间的有界动量带间}.
$$
确实角乘子及法向光滑平均先把横频离零紧带变成一枚上述类空转移应力。再用角阶梯逼近和横频一次范数解除截断。这一步作用在普通 $L^2((1,2);\mathcal L)$ 上，未把 $v_i$ 变成依角位移。非负窗穷尽，两个有限横位置总荷均杀掉 $\mathcal R$ 的常值提升。两荷的酉在代数上实现物理平移，所以 $z$ 诱导的局域态在 $n(t+1)-n(t)$ 生成的空间直线上不变。用角权取几乎处处，再由平移连续性取一枚固定 $t$。于是由 07 [直线真空 (1)][ground]得真空态，先取共同有界能带的波，再按密度解除。

最后若原列局域单位球仍有态差，取近极大列并在普通时间上作固定小宽度的紧支光滑卷积。波的物理能量紧，故误差一致小，移动中心不改变此界。卷积后列和伴随均保能量紧性，按 07 [局域提升 (1)][local]即为目标局域表示的作用，矛盾。取任意 $v_i$ 即得 (1)。

**未完点。** 这排除了能被固定有界区域跟踪的单团波。区域随 $i$ 增长时，特别在 $v$ 长度可达 $N_i$ 的光面段上，(1) 没有给统一上盖。

[point]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md
[word]: ../../20261211-ising-c4-07-radial-comparison/massless/word.md
[bridge]: ../../20261211-ising-c4-07-radial-comparison/commutator/bridge.md
[vanish]: ../../20261211-ising-c4-07-radial-comparison/massless/vanish.md
[phi]: ../shellflux/point.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
