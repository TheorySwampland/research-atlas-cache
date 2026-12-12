# 共同顶点时把远端应力波留在最外槽

采用 07 [单磁分环 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md)、[双楔代表 (4)–(6)](twin.md)、[磁点型 (1)–(5)](point.md)、t16x [实核 (1)–(6)](../../20261211-ising-kac-fold/mirror/real.md)与其候选输入。固定一条实际切线。内积第二槽线性，$E=1+a+b$，平移相位 $au+bv-ky$。本页的 $T^\sigma$ 用 07 分环的两变量核，横频没有乘子。本文只作外档的一步换序，尚未用它改进 07 的总上盖。

## 共同顶点的读数

设 $W_+=\{u<0,v>0\},\ W_-=\{u>0,v<0\}$。取任意两枚紧局域 Poincaré 光滑有界算子 $C_{\pm,*}$，分别在 $W_\pm$ 内。$C_\pm$ 为绕同一顶点 $(0,0)$ 的纵向推进 Gaussian 卷积，宽度固定正，允许有限复线性组合。$D_\pm$ 为相反楔的 Gaussian 代表，即
$$
           D_\pm\in\mathcal A(W_\mp),\qquad
                 D_\pm\Omega=C_\pm\Omega=:u_\pm .
$$
由[双代表稿 (3)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)的 Tomita 公式，$D_\pm$ 是对反射后的紧测试作固定虚移的 Gaussian 卷积。$D_\pm^*\Omega$ 一般不等于 $C_\pm^*\Omega$。

取 07 稿 (1) 中的 $F,f$。令 $R\ge2$，$\tau>0$ 稍后取小。给定整数 $n\ge1$，用一枚实光滑紧支单位质量窗 $\rho$，支在 $(-1,1)$，前若干个正次矩消失。令
$$
       h_R=\partial_v^n\big(R^\tau\rho(R^\tau v)\big),\qquad
       T^\sigma=T^\sigma_{R,F}(f_d,h_R),\qquad
       \mathcal T=T^+-T^-,\qquad
       T_0=F(0)\phi(0;f_d,h_R).
$$
取实的横格测试 $f_d,g_d$，支撑相隔 $c d$，$0<d\le C$，适用分环稿的上盖
$$
   \|g_d\|_2\le C d^{5/2},\qquad
   \|g_d\|_\infty\le C d^2,\qquad
   \|f_d\|_2\le C d^{1/2}.
$$
固定阶导数用单位格坐标读取。限 $d\ge c_0R^{-t}$，固定 $0<t<1$。所有估计允许按各格傅里叶指标付固定多项式。

取小的固定 $\sigma_0>0$，$2\sigma_0<1-t$。用
$$
             \delta=R^{-2-\sigma_0},\qquad
             L_d=c_2 R^{2-\sigma_0}d^2
$$
及[分环稿外圈](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md#每个外圈的局部交换)中充分小的 $c_2$。$\omega$ 为该稿的紧支纵窗，在 $[-1,1]$ 上为一。对 $\varepsilon=\pm1$，取积分一的实 Gevrey 法窗 $\lambda^\varepsilon$，支在
$$
               -1<\varepsilon u<-1/2 ,
$$
并有足够多的正次矩消失。记 $J_\varepsilon$ 为下列应力积分，先用纵向大截断，
$$
       J_\varepsilon
         =\int \lambda^\varepsilon_\delta(u)\,
             \mathbf1_{\{\varepsilon v>0\}}(1-\omega(v/L_d))
                     g_d(x)\,T_{vv}(u,v,x)\,du\,dv\,dx ,
             \qquad j_\varepsilon=J_\varepsilon\Omega .
$$
只宣称 $j_\varepsilon$ 在每个固定平移图有极限。$J_\varepsilon$ 用于局域交换时总保留大截断。因法窗的符号，$J_\varepsilon$ 在 $W_\varepsilon$。

记 $A_+=D_+,\ B_+=C_-,\ A_-=C_+,\ B_-=D_-$，以及
$$
       C^{(\varepsilon)}=A_\varepsilon^* B_\varepsilon
                                   \in\mathcal A(W_{-\varepsilon}).
$$
采用上述参数时，对任意预定 $p>0$ 可先取足够多的法向消矩、取 $n$ 足够大，再令 $\tau>0$ 足够小，使
$$
 \begin{split}
 I_d={}&
       \langle H_{g_d}u_+,\mathcal T u_-\rangle
          -\langle\mathcal T u_+,H_{g_d} u_-\rangle,\\
 I_d={}&\sum_{\varepsilon=\pm1}(-\varepsilon)
     \left[
       \big\langle j_\varepsilon,(T^{-\varepsilon}-T_0)
                                    C^{(\varepsilon)}\Omega\big\rangle
       -\big\langle (T^{-\varepsilon}-T_0)
                     (C^{(\varepsilon)})^*\Omega,j_\varepsilon\big\rangle
     \right] + e_d,\\
 |e_d|\le{}&
        C_p R^{-p}
        + C_\eta\,\delta\, d^{1/2}R^{-1+\eta}g_X(1/R).
 \end{split}                                                         \tag{1}
$$
这里 $\eta>0$ 可任意小，$n$ 相应调整。外部因子 $iR^2/2$ 尚未计入。第二行是四个单磁配对，$j_\varepsilon$ 在最外槽，低 $b$ 可直接加在磁窗的输出，未移过 $C^{(\varepsilon)}$。误差在乘回 $R^2$ 且对所有格求和后至多 $C_\eta R^{-1-\sigma_0+t/2+\eta}g_X(1/R)$ 加预定逆幂。下面还给出保留扩楔平移时去掉第二项误差的选法。

## 参数与磁窗

在 $\alpha/R^2,\gamma$ 转移变量上，取
$$
      2\pi i\,\operatorname{sgn}(\alpha)
             \chi(-2\alpha\gamma/R^2)
             (-i\gamma)^n\widehat\rho_+(\gamma/R^\tau)
$$
为 $\mathcal T$ 的乘子，另乘 $f_d$ 的横变换。给定有限个所需阶数，$n$ 充分大时在这两个变量的 Schwartz 半范数至多 $C R^{m\tau}$。在 $|\alpha|/R^2\gg1$ 端，用 $|\gamma|\asymp R^2/|\alpha|$ 和 $\gamma^n$。在 $|\gamma|\gg1$ 端，用 $\widehat\rho_+$ 的快降。$m$ 可依赖 $n$ 和预定阶数，但无需依赖 $\rho$ 的消矩数。故分环稿将 $\mathcal T$ 的物理窗截到 $|u|\le R^{-2+\sigma_0}, |v|\le R^{\sigma_0}$ 的步骤仍成立，误差为预定逆幂。先固定所需的分部阶数，再定 $n$ 及小的 $\tau$。

具体有
$$
 \begin{aligned}
      \|\mathcal T w\|
         &\le C_\eta R^{-1+\eta}g_X(1/R)
                                    \|f_d\|_2\|E^m w\|,\\
      \|E^l\mathcal T w\|
         &\le C_l R^{2l+m_0+m_l\tau}\|E^{m_0+l}w\|
                              \qquad(0\le l\le l_*).
 \end{aligned}                                                       \tag{2}
$$
首行是[分环稿 (3)](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md#负转移的尺度)。其证明中 $\widehat h_+$ 换为本页的变换，在 $G\le1$ 仍可提走 $G^n$，在其余各段，所需的固定阶快降上盖可按 $R^{m\tau}$ 支付，先在原证明使用 $\eta/2$。次行用磁点型和固定阶转移分部得 $l=0$ 的固定粗幂，记为 $m_0$，与 $l_*$ 无关。把 $E^l$ 展成输入能量和转移的多项式，每个转移因子至多付 $R^2$，另有在上述共同变量上的有限阶半范数 $R^{m_l\tau}$。$l_*$ 在 $n$ 之前选到所需大小。$u_\pm$、$C_\pm,D_\pm$ 及其伴随的输入和保图上盖均可取任意固定阶。

给每个 $\mathcal T$ 前后加一个 $b$ 的平移光滑有界算子时，不能直接用 $b$ 的谱支撑相交。下文只把 (2) 用于原槽及 $\mathcal T$ 之后的图，不假定外槽保持 $b$ 频带。$T^\pm,T_0$ 单独都只需固定阶能量图的多项式上盖。其证明用[实核矩形](../../20261211-ising-kac-fold/mirror/real.md#两个方向的核)与点型，$h_R$ 的纵频只需 $C(1+|\gamma|)^n$。

## 分开两个尾的法窗

先对两侧用同一个法窗 $\lambda$，仍取 Gevrey 阶 $1<\sigma<2$，积分一及足够多正次矩消失，支在 $(-1,1)$。记相应的尾真空波为 $j_\varepsilon^0$。按分环稿 (5) 的证明，在同一对扩楔槽上先换 $H_{g_d}$ 为全流法向平均，再把两个全流分成紧流和纵向尾。紧流与物理截断后的 $\mathcal T$ 严格类空，正是 $L_d,\delta$ 的选择。扩楔近似的两槽分别记作 $u_{\pm,\delta}$，由双代表给出
$$
 \begin{split}
 I_d={}&\sum_{\varepsilon=\pm1}
     \left[
       \langle A_{\varepsilon,\delta} j_\varepsilon^0,
                                  \mathcal T u_{-,\delta}\rangle
         - \langle\mathcal T u_{+,\delta},
                                  B_{\varepsilon,\delta} j_\varepsilon^0\rangle
      \right] + e_d^{\,0},\\
 |e_d^{\,0}|\le{}& C_p R^{-p}
      + C_\eta \delta d^{5/2}R^{-1+\eta}g_X(1/R).
 \end{split}                                                         \tag{3}
$$
对 $j_+^0$ 用两个 $W_-$ 的代表，对 $j_-^0$ 用两个 $W_+$ 的代表。扩楔平移只需取顶点为 $(4\delta,-4\delta)$ 或 $(-4\delta,4\delta)$，两个槽各取自己的方向，紧流先在原来的两个新槽间交换。$L_d\to\infty$ 且有多项式上盖，固定推进测试的 Gevrey 恢复如[双楔代表 (5)](twin.md#移动的两楔代表)。第二项误差来自原槽替换，用 $\|H_{g_d}w\|\le C d^2\|bw\|$ 及 (2) 首行。以 $\lambda$ 的消矩去掉全流法向平均时，每阶余项花 $\delta R^2=R^{-\sigma_0}$，可用 (2) 次行直接给出。因 $d\ge c_0R^{-t}$，这些论证的固定次横窗导数都至多为 $R$ 的预定固定幂，可在选 $n$ 之前计入。

为核对接下来的替换，尾的普通范数及每个固定阶图均有多项式上盖。事实上用应力质量累积上盖 $\rho_T([0,U])\le C U$，真空波至多
$$
       C_N b\,(1+L_d b)^{-N}(1+\delta a)^{-N}
                        |\widehat g_d(k)|\,c_T ,
$$
$c_T$ 表 $T_{vv}/b^2$ 的偏振，所写上盖用于质量积分。$j_\varepsilon^0,j_\varepsilon$ 均有范数至多 $C R^{-2+3\sigma_0/2}$，见分环稿 (5) 后的积分。故 (3) 中两组扩楔代表及两槽可换回固定代表及 $u_\pm$，用任意阶保图的 $O(\delta)$ 差和 (2) 首行。原槽 $u_\pm$ 的这个替换直接在 (3) 的右端进行。代表 *作用在尾向量上* 时，算子在零阶图上的差为 $O(\delta)$，不需对尾的波求导。所得收入 (1) 的误差。

现在在每个尾配对中把 $A_\varepsilon^*$ 或 $B_\varepsilon^*$ 移到 $\mathcal T$ 之后。记这份向量为 $w$。按 (2) 次行，在 $a>R^{2+\sigma_0/2}$ 的普通范数至多 $C_l R^{-l\sigma_0/2+m_0+m_l\tau}$。取 $l$ 充分大再取 $\tau$ 小，可使该段付任意预定逆幂。其余频段上
$$
     |\widehat{\lambda^\varepsilon}(\delta a)
                       -\widehat\lambda(\delta a)|
         \le C_N(\delta a)^{N+1}\le C_N R^{-(N+1)\sigma_0/2}
$$
其中 $N$ 是共同消矩数。用同一尾积分即可把 $j_\varepsilon^0$ 换成 $j_\varepsilon$。因此允许两个尾的法向支撑符号相反。这里未要求改法窗后的两个紧流之和仍与 $\mathcal T$ 交换。

## 一次实局域交换

将全部推进 Gaussian 的实参数截至 $|s|\le(\tau/2)\log R$。对原测试及模反射的测试，保留部分均在各自开楔，$|v|\gtrsim R^{-\tau/2}>R^{-\tau}$。在任意固定能量图的算子范数和真空波上，截断差为任意逆幂，因各阶费用至多按 $|s|$ 指数增长。此处每个代表作用在真空上可按需要换左右方向，两个截断后的真空波差仍为任意逆幂。大截断的 $J_\varepsilon$ 与 $A_\varepsilon,B_\varepsilon$ 均可交换，且
$$
   [J_\varepsilon,T^\varepsilon]=0,\qquad
   [J_\varepsilon,T_0]=0,\qquad
   [A_\varepsilon,T^{-\varepsilon}]
      =[B_\varepsilon,T^{-\varepsilon}]=0,\qquad
   [A_\varepsilon,T_0]=[B_\varepsilon,T_0]=0 .
$$
例如 $\varepsilon=+$ 时 $J_+$ 在 $u<0,v\ge L_d$，$T^+$ 在 $u\ge0,v\le R^{-\tau}$；$T^-$ 在 $u\le0,v\ge-R^{-\tau}$，两枚外算子均在 $u>0,v<-R^{-\tau}$。$\varepsilon=-$ 时反号。支撑沿横向无限不影响以上结论。$T_0$ 在 $u=0$，可从严格类空余量中作近似单位。$T^\pm$ 先在两变量核卷积光滑紧支近似单位，再作实空间大截断，按实核稿的图界解除。在每个固定的 $J_\varepsilon$ 大截断下，应力涂抹及其伴随都将光滑槽送到光滑槽，故也可在型上读第一对交换子。

为看符号，省略 $\varepsilon$ 下标，以 $A,B,J$ 表对应三枚算子。由于 $T^\varepsilon$ 与 $J$ 交换，在
$$
     \langle A j,\mathcal T B\Omega\rangle
                  -\langle\mathcal T A\Omega,B j\rangle
$$
中的贡献为零。其余部分是 $-\varepsilon$ 乘同一式以 $S=T^{-\varepsilon}-T_0$ 代 $\mathcal T$。这里 $S$ 与 $A,B$ 及其伴随均可交换，所以等于
$$
       -\varepsilon\left[
            \langle j,S A^*B\Omega\rangle
                  -\langle S B^* A\Omega,j\rangle\right].
$$
特别没有把 $A^*B$ 写成 $B A^*$。在此式和左端取 $J$ 大截断极限，只需 $j$ 在平移图上收敛。可用同一边界涂抹的远端导数计算，固定 $\delta,d$ 时在 $b\to0$ 的应力偏振给出可积的正次幂。再解除推进截断，所有误差仍为预定逆幂。结合 (3) 得 (1)。

## 不付扩楔替换的一阶代价

对整个 (3) 可先在沿顶点偏移的一个实参数 $s$ 上取 $s\in[1,2]$，把两顶点改成 $\pm(4s\delta,-4s\delta)$，其余窗不变。法窗仍在 $(-\delta,\delta)$，故分环稿使用的扩楔定位和恢复在该紧段统一。对每个 $s$ 从**已改顶点**的两槽起算，不先用 $O(\delta)$ 差。左边两槽的未截断版本作为 $s$ 的函数，在 $[0,2]$ 上的 $j$ 次导数为 $O_j(\delta^j)$ 于任意固定图。两个代表作同样的导数在相应保图范数中也有该上盖，见[双楔代表 (6)](twin.md)。截断误差按固定阶图为任意逆幂。

因此取有限个 $s\in[1,2]$ 的实线性组合，在多项式次数至 $j-1$ 上恰为 $s=0$ 的取值。两侧的 $s$ 导数只落在原槽或代表上，左侧 $H_{g_d}$ 用普通 $b$ 图，右侧尾向量不动，$\mathcal T$ 用 (2)。这样 (3) 和换回固定代表的两处误差都至多为 $C_j\delta^j$ 乘固定粗幂。取 $j$ 充分大，得到 (1) 中 $e_d=O_p(R^{-p})$ 的版本，支撑交换仅在完成该组合之后使用。

## 尚待控制的项

$T_0$ 的扣除使 $T^{-\varepsilon}-T_0$ 的乘子在 $|\alpha\gamma|\ll R^2$ 时多一份 $O(|\alpha\gamma|/R^2)$。对 $j_\varepsilon$ 只读 $b\lesssim R^{-2+\sigma_0}d^{-2}$，再大有任意幂的快降。主段 $a\asymp R^2$ 时应力槽的横频和内部质量至多为 $R^{\sigma_0/2}$ 乘 $O(1/d)$，而从固定输入来的纵向转移为负的部分并未因此自动再小一个幂。

若将 (1) 的四项分别再改进 $(Rd)^{-1/2}$（允许任意小正幂损失），则分环稿 (6) 的外段总费用改为 $C_\eta R^{-3/2+\eta}g_X(1/R)\,r_0^{-1}$。与内段 (4) 取 $r_0=R^{-3/4}$ 时配平，正好覆盖 $\beta<3/4$。本页未证明该增益，也未在固定阶 $n$ 下将共同顶点换成有正间距的两个顶点。

## 合成一枚高类空跳跃

式 (1) 还有更短的形式，
$$
     \boxed{\quad
        I_d=\sum_{\varepsilon=\pm1}
              \langle j_\varepsilon,\mathcal T C^{(\varepsilon)}\Omega\rangle
                    + O_p(R^{-p}) .
       \quad}                                                        \tag{4}
$$
两符号前都是正号，$\mathcal T=T^+-T^-$，$C^{(\varepsilon)}=A_\varepsilon^*B_\varepsilon$。这时输出投影仍在最外槽，且磁转移满足 $-2\alpha\gamma/R^2\in\operatorname{supp}\chi$。不带前因子的低法向项完全消失。

确实取[一次实局域交换](#一次实局域交换)中的大截断 $J=J_\varepsilon$，$C=A^*B$。因 $J$ 及 $S=T^{-\varepsilon}-T_0$ 都可和 $C$ 交换，该节所给的差为
$$
        -\varepsilon\langle\Omega,[J,S]C\Omega\rangle
                       =\langle\Omega,[J,\mathcal T] C\Omega\rangle .
$$
后一个等号只用 $J$ 与 $T_0,T^{\varepsilon}$ 交换。对实窗 $\mathcal T$ 是 Hermitian 型，且 $\mathcal T\Omega=0$，因转移在严格类空区。因此只余 $\langle j,\mathcal T C\Omega\rangle$。逐项读时，首项把 $J$ 移到真空，第二项把 $\mathcal T$ 移到真空，所需图域和撤截断均同前节。实虚分开后仍可处理复系数的张量展开。故得 (4)。特别不必在不同的外算子间比较零动量投影。

用 (4) 在[应力短长度稿](layer.md#一个外格上的磁窗)代替 (1) 时，可以先将输入限在 $a_i,b_i\le R^\gamma$，输出限在 $a_o\le R^{2+2\sigma_0}, b_o\le R^{\sigma_0}/L$。选 $\gamma>3\sigma_0$，则在主段自动有
$$
             a_o\gtrsim R^{2-\gamma},\qquad
             b_i-b_o\gtrsim R^{-2\sigma_0}.
$$
所以只需正的有限个二幂量级范围 $R^{2-\gamma}\lesssim A\lesssim R^{2+2\sigma_0}$，固定倍率端点调整不影响证明。该稿 (5) 的四变量展开只需一枚光滑的 $\chi$，不需扣除 $T_0$，亦不须在输出很低的 $b$ 带上求负转移的非紧尾和。按该稿同一长度投影及其上盖得到相同的 (2)。这一步的主段估计本身无需 $n$ 充分大，但在取得 (4) 之前使用物理窗的远尾及法窗替换时仍须消矩。
