# 任意两枚磁窗在光面上的中心乘积

Lacia，ising-max-02。采用 f871b8f9 [平方根界 (1)–(5)](concentration.md)、[交换子 (1)–(4)](central.md)，以及[高转移 (3)](gate.md)和 t16w [点型 (1)–(3)][point]。沿用题定实际切线及各自的候选前提。$P_{A,B}=\mathbf1_{a\le A,\ b\le B}$，$A,B\ge1$。写
$$
       \delta=\beta-\tfrac12,\qquad
       \nu=\beta-\tfrac\alpha2<\tfrac12,\qquad
       \gamma=\tfrac32-2\beta>0 .
$$
横窗 $f_i$ 固定光滑紧支，$l_i$ 是光向转移的光滑紧支窗，包含零也可以。给任意 $s_i\in\mathbb R$，
$$
     T_i=l_i(\operatorname{ad}_b)\phi(e^{is_i y} f_i),\qquad
     T_{i,q}=\rho_i(\operatorname{ad}_a/q^2)T_i .
$$
$\rho_i$ 光滑紧支，零邻域为一。以 $\mathring{V}=V-\omega(V)I$ 表示去真空。含 $\phi$ 的式子起初在紧矩形上读，有限转移窗可使乘积在任一能带上有界。以下常数对**任意** $s_i$ 一致。

## 极限和速率

存在与 $\rho_i$ 无关的对称双线性型 $\mathcal B(T_1,T_2)$，在有限能带间有
$$
 \boxed{\begin{aligned}
   \big\|P_{A,B}\big(\mathring{T_{1,q}T_{2,q}}
                    -\mathcal B(T_1,T_2)\big)P_{A,B}\big\|
             &\le C_{\epsilon,B}q^{-\gamma+\epsilon}
                                           &&(q\ge C_\rho\sqrt A),\\
   \sup_{q\ge1}
       \|P_{A,B}\mathring{T_{1,q}T_{2,q}}P_{A,B}\|
             &\le C_{\epsilon,B} A^{\nu+\epsilon}.
 \end{aligned}}                                                      \tag{1}
$$
允许分别用两种转移尺度，第一行取较小值且均满足该下端，第二行下文先按相同尺度证明。对固定 $B$，任意 $\nu<t<1/2$，型在两端 $b\le B$ 的 $\mathcal E_t$ 图连续，且收敛也在这两个图之间的范数成立。$\mathcal E_t$ 按 $(1+a+b)^t$ 取图。原磁规范下只减真空数，不另选接触系数。

先说明 (1) 首行。比较 $q$ 与 $\lambda q$，$1\le\lambda\le2$，也允许改变固定的窗。差中至少有一枚 $\Delta a/q^2$ 窗支离零，若有正、负两段则分开。在两外槽 $a\le A$ 而 $A/q^2$ 足够小时，除非右手场有严格正转移且左手场有严格负转移，乘积和其真空读数均为零。严格正转移在右时交换次序后右手场消灭输入，故减去真空后的乘积就是减真空的交换子。由[交换子 (3)](central.md)上盖 $C q^{-\gamma+\epsilon}$。这里 $|s_i|\le C' q$ 时可直接用该式；更大时两端及中间的全部 $k$ 范围至多 $C'' q$，以 $C'$ 足够大，$\widehat f_i(\Delta k-s_i)$ 的实际转移段对所有所需导数都有任意幂快降，在横频加固定倍 $q$ 的平滑截断，用点型即可。故二幂求和并对夹在两幂之间者再比较，得首行。交换两场本身也只差同一小量。若两尺度相差很大，由外部 $a$ 带和较小一端的支撑，可以在中间 $a$ 的所需范围把较大一端截回固定倍较小尺度。比值在固定界内时直接取共同光滑族。这个论证同样适用于只比较两种量级相当、在零点附近平台相同的联合光滑二变量截止。

## 两端图

对 $q\asymp\sqrt A$，单个 $T_{i,q}$ 在 $P_{A,B}$ 输入及相应的稍大输出矩形上范数至多
$$
                           C_{\epsilon,B} q^{\nu+\epsilon}.
                                                                    \tag{2}
$$
确实按长窗稿换到单位切线。在新单位各谱矩形均在固定普通能带，$T_{i,q}$ 为 $\sqrt{K_X(1/q)}/q$ 乘
$\int e^{is_i x/q}f_i(x/q)A_i(x)\,dx$，其中 $A_i$ 是加入横向转移截断后的固定 Schwartz 奇磁场。以[集中 (5)](concentration.md)直接估计半宽 $q^{-1+\kappa}$ 的双横动量块。$A_i$ 的测试可截于半径 $q^\kappa$ 的菱形并将实虚两部各谱截断至 $q^\kappa$，代价在带上有任意次快降，按交换子稿 (2) 的证明。压缩块付 $C q^{-\alpha/2+C_0\kappa}$，真空值因奇性为零。每个块积分只付 $\|f_i(x/q)\|_1$。按同稿的拼格证明，将横窗的 Fourier 变量限于 $|t|\le q^\kappa$，每行每列只余有界个块，余项按原固定能带的能量图界与横窗尾处理。取 $\kappa$ 足够小，得 (2)。

事实上只要中间与外端都在 $P_{C A,C B}$，即可先把法向及纵向转移窗换成相应矩形的平台，以 (2) 给磁场本身同阶上盖。恢复原两份转移窗用逆 Fourier 一次范数和两端的平移酉，不增加幂次。因此 (2) 的 $C_{\epsilon,B} A^{(\nu+\epsilon)/2}$ 版本也适用于 $q\le C_\rho\sqrt A$，只需在计算时先加上中间的矩形限制。把两枚乘起给 (1) 第二行于这些尺度，较大尺度用第一行的比较证明。将输入、输出各按 $1+a$ 的二幂带分解，第二行只付大段上端的 $\nu+\epsilon$ 次幂；两端各除以 $t$ 次幂后可和。逐块用第一行即得图收敛。

## 不留横向对角项

在固定 $A,B$，有
$$
   \|P_{A,B}\mathcal B(T_1,T_2)P_{A,B}\|
       \le C_{A,B,\epsilon}
                  (1+|s_1|+|s_2|)^{-\gamma+\epsilon}.               \tag{3}
$$
在大频率取 $q=c\max |s_i|$，$c$ 固定充分小，使用首行及横频截断的任意次快降。固定紧支撑上，所有固定阶费用都只用 $f_i,l_i$ 有限个光滑半范数。由光滑张量展开可用任意联合横窗和联合光向转移窗。若再乘 $\chi((y-z)/h)$，$\chi$ 光滑紧支，$0<h\le1$，则在固定能带上有
$$
                    \|P_{A,B}\mathcal B_\chi P_{A,B}\|
                               \lesssim h^{\gamma-\epsilon}.        \tag{4}
$$
按 Fourier 用 $s_1=s,\ s_2=-s$ 及 $h\widehat\chi(hs)$ 在 (3) 积分即可，取 $0<\epsilon<\gamma<1$。特别分离位置决定完整的中心乘积，且可以无对角项地对 $|y-z|^{-d}$ 加权，$0\le d<\gamma$，在固定能带上按二幂段绝对求和。若只去掉收缩的对角邻域，(1) 第二行在各固定横频上一致，故 (4) 在任意 $t>\nu$ 两端图上也趋零。这里不对裸的未减真空项作结论。

[point]: ../../20261211-conformal-locality/shellflux/point.md
