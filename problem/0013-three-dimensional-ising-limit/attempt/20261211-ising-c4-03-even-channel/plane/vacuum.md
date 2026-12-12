# 真空预测在支撑外的二次极限

用 [分离通量](pair.md) 的记号和输入，另用 [面片强收敛](../../20261211-tangent-uniqueness/fk/subplane.md) 与 [法向移动](../../20261211-ising-c4-05/energy/normal.md)。固定任一实际磁切线。面权 $F$ 实光滑紧支，$D$ 是方片或有限矩形之并，包含 $\operatorname{supp}F$ 的一个固定正厚邻域。$\Pi_D$ 表面片条件期望。下面为候选条件推导。

有一枚只读整面的 $Z_i^D(F)$，使
$$
 \boxed{\quad \|(1-\Pi_D)U_i(F,t)-Z_i^D(F)\|_2
                                      \le C_{F,D}t^\kappa .\quad}    \tag{1}
$$
同式对 $i=3$ 的高度一阶导数成立，其极限为 $\sum_a Z_a^D(\partial_a F)$。若 $D'\supset D$，则 $(1-\Pi_{D'})Z_i^D(F)=Z_i^{D'}(F)$。

设 $G$ 是支撑与 $D$ 有正距的另一实光滑紧支面权。取 $L_G=-\mathcal R_3(G)$，$\mathcal D$ 为有界正高度紧支读数的真面预测构成的稠密线性域。有
$$
 \begin{split}
       &Z_i^D(F)\in\operatorname{Dom} L_G^*,\qquad
              L_G^* Z_i^D(F)=-C_{3i}(G,F),\\
       &E[C_{3i}(G,F)\mid \xi_{P\setminus O}]=0
           \quad\text{若开集 }O\supset\operatorname{supp}G
                  \text{ 留正距}.                                \tag{2}
 \end{split}
$$
第一式可进一步使用 $L_G$ 的闭包解释，见末节。特别是 $C_{33}(G,F)$ 对任一端的面权支撑邻域以外的资料均有零条件均值。

## 先在原格处理整块偶函数

取以水平原点为中心的半宽 $a$ 面片，在其中选 $h$ 分离的站 $v$。$A_v$ 是以各点为中心、半宽 $C_1h$ 的闭上半盒内全翻号偶函数，上确界至多一。取 $L\gg a$，已给出的 $D$ 包含零层 $Q_L$ 内全部站。写 $A=\sum_v A_v$，$u_A=E[A\mid\xi]$。有
$$
 \|(1-\Pi_D)u_A\|_2\le C(h/a)^\kappa(a/L)^{1+\kappa},
              \qquad 1\le h\le a .                                \tag{3}
$$

证明时可缩小 $D$ 到正方形 $P\cap Q_L$，因为条件期望为正交投影。给定 $\xi_D$ 后条件独立补远表，得 $\xi'$。令 $S$ 为半宽 $s=\lfloor L/8\rfloor$ 的侧顶面，$\nu_\xi$ 为给定整面后 $S$ 的边际。按 [面片式 (4)](slit.md)，
$$
 u_A(\xi')-u_A(\xi)
   =\Gamma_\xi(A,K),\qquad K(z)=d\nu_{\xi'}/d\nu_\xi(z),
                \quad z=\sigma_S .
$$
需要让远端测试在近端的翻号中不变。令 $D_0=P\cap Q_{\lfloor s/2\rfloor}$。在 $\xi,\xi'$ 中同时将 $D_0$ 填成固定值，以改动后的边际给出 $K_0$。则
$$
          K=K_0/E_\xi K_0,\qquad c\le K_0\le C.                    \tag{4}
$$
事实上给出 $S$ 后，内部和外部独立，填充共同内表时两份边际各被乘以 $z$ 的同一正函数再归一。上、下界用 [任意实场赔率](../../20261211-tangent-uniqueness/box/posterior.md) 及远表与 $S$ 的固定倍缓冲。可从有限自由半盒证明再穷尽。

由同一相对表上盖，条件于 $\xi_D$ 的远表 $\xi'_{P\setminus D}$ 的律相对于只条件到 $\xi_{D\setminus D_0}$ 时的律有固定上界。这里先删去 $D\setminus D_0$ 并留实场，$D_0$ 与远表间有固定倍缓冲。在 (4) 及平方的非负上界中用后一份律替代前一份。将该律用独立均匀随机数和 $\xi_{D\setminus D_0}$ 实现，先固定随机数。此时 $K_0$ 只读 $S$ 和 $D_0$ 以外的底面记录，且一致有界。因此
$$
     E_{\xi,\xi'} |u_A(\xi')-u_A(\xi)|^2
         \le C (h/a)^{2\kappa}(a/L)^{2+2\kappa}.
$$
这是 [偶块 (1)](../../20261211-conformal-locality/choice/comparison/block.md) 对 $A$ 和 $K_0$ 的使用。该稿允许远端另读远处的底面资料，因两试验所用的局部翻号均不改这些记录，见 [通量稿 (3)](../../20261211-conformal-locality/choice/comparison/flux.md)。左侧为 (3) 左侧平方的两倍。全程先在给出实际面后取条件协方差，没有对一批底面同时改场后重用原估计。

## 真空项的高度差

对与 $D$ 边缘留正距的紧支光滑权 $G'$，以宽度为 $t$ 固定小倍的网格分割，用 [点壳代表](../../20261211-conformal-locality/local/point.md) 处理各格。由 (3) 得到
$$
 \left\|(1-\Pi_D)\int G'(x)E[T_{ij}(x,t)\mid\xi]\,d^2 x\right\|_2
                                      \le C_{G',D} t^{\kappa-1}.   \tag{5}
$$
的确，取有限个足够小的面片覆盖支撑，分别用固定比例的 $a,L$，单格代表上界为 $C/t$。对固定格系的传递由整面与面片的强收敛，随后用等上界二次逼近。对此式的 $i,j$ 不要求法向指标。

守恒给 $\partial_t U_i(F,t)=\sum_a \int(\partial_a F) E[T_{ai}(x,t)\mid\xi]\,d^2x$。经 $(1-\Pi_D)$ 后按 (5) 可积，得 (1)。$i=3$ 时由对称性可重用 (1)，得导数结论。嵌套由塔式性质。

## 支撑分离处的闭包

先证若开集 $O$ 包含 $\operatorname{supp}G$ 的固定正厚邻域，则
$$
      L^2(\xi_{P\setminus O})\subset\ker\overline L_G .             \tag{6}
$$
$L_G$ 在 $\mathcal D$ 上对称，故可闭。只须考虑有界紧支的面柱函数 $b$，支撑在距 $\operatorname{supp}G$ 正距的区域。令 $b_\delta$ 读正高度 $\delta$ 的相同面片，$u_{b_\delta}\to b$ 于二次空间，由平面时间半群的强连续性。$b_\delta$ 可从其正高度紧支小邻域的体场读出。对 $t$ 小于水平支撑距离的充分小固定倍，有
$$
   \left\| -L_G u_{b_\delta}
        -\int G(y)\Gamma_\xi(T_{33}(y,t),b_\delta)\,d^2y\right\|_2
                                      \le C t^\kappa\|b\|_\infty . \tag{7}
$$
这里常数对 $\delta\downarrow0$ 一致。对每个固定 $\delta>0$，先按 [通量 (1)](../../20261211-conformal-locality/choice/comparison/flux.md) 得到端点极限，再按该页 (4)–(5) 对高度差作积分。估计只需 $G$ 的支撑与 $b_\delta$ 保持水平正距，故在 $t$ 可大于 $\delta$ 时也有效。对固定 $t$，积分中的真空插入可用固定上界的壳代表，$b_\delta\to b$ 于二次空间使条件协方差趋零。由 (7) 再令 $t\downarrow0$ 得 $L_G u_{b_\delta}\to0$。对允许区域的有限面片先逼近一般面函数，再穷尽区域，用闭图得到 (6)。这一步也可直接对支撑远离 $G$ 的有界局部面函数使用，随后取二次闭包。

对固定 $s>0$，$U_i(F,s)\in\mathcal D$，其 $D$ 投影在 (6) 的核中。因此取差后仍可用闭包。由 (1) 与 [双点 (2)](pair.md) 的二次极限，
$$
 Z_i^D(F)\in\operatorname{Dom}\overline L_G,\qquad
          \overline L_G Z_i^D(F)=-C_{3i}(G,F).                     \tag{8}
$$
这亦给 (2) 的伴随版本，条件均值结论由 (6)、对称性得出。

任取 $F,H$ 均支于 $D$ 的内部，$G$ 仍与 $D$ 分离。则
$$
 \begin{split}
 \lim_{s,t\downarrow0}
       \langle U_i(F,s),L_G U_j(H,t)\rangle
   &=-\langle Z_i^D(F), C_{3j}(G,H)\rangle\\
   &=\langle Z_i^D(F),\overline L_G Z_j^D(H)\rangle .              \tag{9}
 \end{split}
$$
两高度的联合极限由两次删去 $D$ 投影和 (8) 直接得到，误差 $O(s^\kappa+t^\kappa)$。$G\ge0$ 时右端为半正定型，因为 $L_G$ 的正性传给闭包。故即使 $U_i(F,s)$ 的整体二次范数无界，在远处同时考察它们的能量仍有极限。

## 关于权的尺度

若将一枚固定权 $F$ 换为 $F_R(x)=F(x/R)$，$D$ 换为 $R D$，按 [应力换元](../../20261211-conformal-locality/stress/separated.md) 有 $\|Z_i^{R D}(F_R)\|_2\le C_{F,D}/R$。事实上高度取固定正数时可按分离壳代表给 (1) 中的极限一个统一二次上界，随后恢复单位。更一般地，若 $F$ 支在半宽 $a$ 的小片内、$D$ 覆盖同心半宽 $L\gg a$ 的方片，可由 (3) 保留远端衰减，
$$
       \|Z_i^D(F)\|_2\le
             \frac C a (\|F\|_\infty+a\|\nabla F\|_\infty)
                             (a/L)^{1+\kappa} .                   \tag{10}
$$
在高度 $t\le a$ 时，(5) 右侧相应为 $C\|G'\|_\infty t^{-1}(t/a)^\kappa(a/L)^{1+\kappa}$。取 $t$ 为 $a$ 的固定小倍作初始值，再以 $G'=\partial_j F$ 积至零即得 (10)。

以上解决真空项的支撑外部分。$D$ 上的投影自身未给一致的二次上盖，特别是无法由 (1) 将二次坐标权的全部法向扣项解释为整体二次向量。
