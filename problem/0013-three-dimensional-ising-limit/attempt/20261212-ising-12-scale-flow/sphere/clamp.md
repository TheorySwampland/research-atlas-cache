# 固定平面预测在有界收缩上的一阶

Lacia，ising-12。使用[平移分隔面 (1)–(6)](plane.md)的三维单位键最近邻临界零场无限自由态和候选输入，以及[互补一阶 (1)](dual.md)。已对照 02 同期稿[对易侧 (1)](../../20261211-ising-c4-02-entropy/isolate/opposite.md)及[两光坐标 (1)–(3)](../../20261211-ising-c4-02-entropy/isolate/mixed.md)，互补一阶与连续偏心交叉式相符。这里保留原格的整面预测，矩阵压缩的算子范数至多一，不须控制奇异核逐项商。

## 两份正交资料

用 $A$ 表零层圆盘，$B=A^c$，$T$ 为零层律的逐项平方根，$\rho_A=TT^*$，$\rho_B=T^*T$。用盘内计数和盘外边际二次空间时 $T(a,c)=\sqrt{\Pr(a\mid c)}$。下文只用实 Hilbert 空间。$T$ 的正奇异值为 $s_i$，有限个，左右取配套的 Schmidt 基。令 $F,G$ 分别是盘内、盘外实有界读数，作为对角乘法使用。在同一个对称矩阵空间中写
$$
   a_F=(\sqrt{s_i s_j}\,F^{\rm left}_{ij})_{ij},\qquad
   b_G=(\sqrt{s_i s_j}\,G^{\rm right}_{ij})_{ij}.
$$
$\|a_F\|^2=\Gamma_A(F)=\operatorname{tr}(\sqrt{\rho_A}F\sqrt{\rho_A}F)$，外侧同理。按[原格分隔面](plane.md#原格的预测方差)取 $\mathcal B=\sigma(\Sigma,U)$，
$$
      f_F=E[F\mid\mathcal B],\qquad h_G=E[G\mid\mathcal B].
$$
在 $L^2(\mathcal B)$ 中内积 $\langle f_F,h_G\rangle=E[FG]$，因为给出共用错带和整面后，余下两侧没有相连的边。由 Schmidt 展开 $\langle a_F,b_G\rangle=E[FG]$，故在 $L^2(\mathcal B)\oplus\mathrm{Sym}$ 上有
$$
            (f_F,a_F)\perp(h_G,-b_G) .                              \tag{1}
$$
这里 $F,G$ 可任意选择，允许只留指定的两个测试族。以 $P_+$、$P_-$ 表到两族闭线性张成的正交投影，任取
$$
       P_+\le\Pi\le1-P_-,\qquad
       C=2\Pi_{11}-I .
$$
$\Pi$ 是正交投影，$C$ 为第一槽上的实自伴收缩。两端均可由两族各自的二次型计算。例如
$$
   \langle g,(2(P_+)_{11}-I)g\rangle
       =2\sup_F\{2E[g F]-\|f_F\|^2-\Gamma_A(F)\}-\|g\|^2 ,
                                                                    \tag{2}
$$
$g$ 为 $\mathcal B$ 上读数，$F$ 取测试族的线性张成。外侧端 $I-2(P_-)_{11}$ 用同式换边再取反号。

对任一已列入的 $F,G$，缩写 $f,h,a,b$，有
$$
 \boxed{\begin{aligned}
     2\langle f,C f\rangle-(\|f\|^2-\Gamma_A(F))
          &=\|\Pi(f,-a)\|^2\ge\|Cf\|^2 ,\\
    -2\langle h,C h\rangle-(\|h\|^2-\Gamma_B(G))
          &=\|(1-\Pi)(h,b)\|^2\ge\|Ch\|^2 ,\\
     \max\{\|\Pi(f,-a)\|^2,\|(1-\Pi)(h,b)\|^2\}
          &\le \|f-h\|^2+\|a-b\|^2 .
 \end{aligned}}                                                    \tag{3}
$$
第一行用 $\Pi(f,-a)=2\Pi(f,0)-(f,a)$，第一槽是 $Cf$。第二行用 $1-\Pi$。第三行在相应投影前减去被消去的另一向量。对任一 $g$ 还直接有
$$
  2\langle g,Cg\rangle
    =\|f\|^2-\Gamma_A(F)+\|2\Pi(g,0)-(f,a)\|^2
                              -2\|g-f\|^2 .                        \tag{4}
$$
核对 (4) 时展开平方，$\langle\Pi(g,0),(f,a)\rangle=\langle g,f\rangle$。外侧也有换边并反号的式子。由此可在未取极限时对任意一侧给出有方向的误差界。

## 镜像标记的余量

固定任一实际切线 $X$ 的格距列，每个物理单位 $N$ 个格点。取 $R/N\to1/(2c)$，先取 $N\to\infty$ 再取 $c\downarrow0$。平面位置可用任意固定实数 $a_0$ 给定为 $m=\lfloor c a_0 N\rfloor$。以下取固定有限组轴上物理深度 $d>0$，令 $F_d$ 为标记点自旋除 $g_N$，$G_d$ 为该点绕 $\Sigma$ 的镜像自旋除 $g_N$，均在各自一侧。记 $g_d=E[F_d\mid\Sigma]=E[G_d\mid\Sigma]$，这里 $g_d$ 是整面随机变量，$g_N=\sqrt{G(N)}$ 则是原格标量。凡 $o(c)$ 均按 $\lim_{c\downarrow0}\limsup_{N\to\infty}|\cdot|/c=0$ 理解。

有
$$
      \|f_{F_d}-g_d\|^2+\|h_{G_d}-g_d\|^2
                              =O_{d,a_0}(c^{2p_*-1})=o(c).          \tag{5}
$$
当 $a_0>0$，第一项由[错带估计 (1)](plane.md#原格的预测方差)，第二项只须读取 $A$ 中 $x<m$ 的零层细带，长度 $O_{a_0}(N)$，宽度 $O_{a_0}(cN)$，每个小片离镜像点至少 $c_d N$，用同一单端壁臂后逐片正交相加。$a_0\le0$ 时第二项为零。对第一项还须允许 $C_+$ 到达 $o$ 附近，先把距 $o$ 为 $O_d(N)$ 内的部分全按半宽 $C_{d,a_0}cN$ 的盒逐片处理，数量 $O_{d,a_0}(1/c)$，在此区间 $x-m=O_{d,a_0}(cN)$，仍离 $F_d$ 至少 $c_d N$。余下二幂带从 $C_{d,a_0}N$ 起照用。取 $N$ 充分大后所有取整可吸收。

量子一侧有
$$
             \|a_{F_d}-b_{G_d}\|^2
               =\Gamma_A(F_d)+\Gamma_B(G_d)-2\|g_d\|^2=o(c).
                                                                    \tag{6}
$$
这里需要原格盘外读数的**上盖**。给出细节，以免依赖未证的连续盘外代数等号。记 $\Pi_A(\lambda)$ 为原格矩阵图 $(L T,\sqrt\lambda L^t T)$ 的正交投影，$d\omega=d\lambda/(\pi\lambda^{3/2})$。对任意实有界盘外读数 $G$，
$$
       \Gamma_B(G)=\int_0^\infty
                \|\Pi_A(\lambda)(0,TG)\|^2 d\omega .               \tag{7}
$$
实外乘法在本征基仍实对称。图的 $(i,j)$ 矩阵单位在第一槽为 $s_j$，在交换下标后的第二槽为 $\sqrt\lambda s_i$。投影平方给 $\lambda s_i^2s_j^2/(s_j^2+\lambda s_i^2)$ 乘 $|G^{\rm right}_{ji}|^2$，有零谱时该项为零。积分正得 $s_i s_j$。被积投影平方至多 $\min(1,\lambda)E G^2$。在连续标准空间上，加权图的第二对角块在共轭槽中读取为 $\lambda\Delta_A^{-1}(1+\lambda\Delta_A^{-1})^{-1}$，积分恰给盘交换子的四分之一次幂配对。

先固定 $c$ 和小面窗，用 02 [弱图的外包 (4)](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)，原图有界向量列的每个弱极限均在一枚固定稍大盘的图里。故 (7) 上极限至多为该大盘交换子的连续配对。投影取弱极限后，用投影平方等于与输入的配对及范数下半连续性即可。对固定小窗由上述被积上盖可过积分。外侧原格去窗时可在外部容纳以镜像点为中心的一个小盘。四分之一次幂半范数按区域扩大而减小，故 02 [小窗估计 (5)](../../20261211-ising-c4-02-entropy/front/center.md#从一枚自旋到面窗)适用。对无限外部亦可先在自由盒内作同一[部分迹比较 (2)](../exchange/mirror.md#截在盘缘外半格的镜面)，主项用 $TT^*$、$TGT^*$ 的有限维压缩取极限。后者的局部表达由 02 的正换片权乘盘外固定有界柱读数。对有界 $G$，含任一 $s_i\le\epsilon$ 的总项至多 $2\epsilon\|G\|^2\sum_j s_j$，固定原格盘后 $\sum_j s_j\le\sqrt{\dim H_A}$，这里 $H_A$ 为盘内计数空间。故可先限于非小奇异值，各项可由上述压缩读出，最后去截断。

如[平移面稿 (5)](plane.md#线段中点的原格表示)，用同切点、曲率 $c(1-\epsilon)$ 的大盘，先将大盘再向外平移任意小量以取得严格余量，最后撤去平移。外部点值对位置连续可由楔图序和楔点内积为二点核得到。镜像点物理坐标为 $-d+2c a_0$，先对固定 $c$ 取格距极限。应用[互补一阶 (1)](dual.md)时，需允许深度 $d-2c a_0$ 随 $c$ 微动。对此将楔与盘交换子的平方根配对之差看作正型。该差在深度 $d$ 处为 $O(c)$，在两点差向量上上盖于楔配对，后者为 $O(c^2)$，由二点核在 $2d$ 处光滑。因此混合误差 $O(c^{3/2})$，不影响一阶。先令 $c$ 趋零再令 $\epsilon$ 趋零，即得
$$
 \begin{aligned}
   \Gamma_A(F_d)&=K_X(2d)+c q_d+o(c),\\
   \Gamma_B(G_d)&\le K_X(2d-4c a_0)-c q_d+o(c),\\
   \|g_d\|^2&=K_X(2d-2c a_0)+o(c) ,
 \end{aligned}
$$
其中 $q_d$ 是内盘的一阶系数。本节的 $o(c)$ 记号采用前述两次极限。代入非负平方即证 (6)，第二行也有等号至 $o(c)$。

## 投影选择不会改变一阶

由 (3)–(6)，若两族分别只包含这些标记，或再任意增补更多读数，所有允许的 $\Pi$ 都有
$$
 \boxed{\begin{aligned}
   \|C g_d\|^2&=o(c),\\
   2\langle g_d,C g_e\rangle
      &=\langle f_{F_d},f_{F_e}\rangle
               -\langle a_{F_d},a_{F_e}\rangle+o(c) .
 \end{aligned}}                                                    \tag{8}
$$
第二行先用 (4) 和 (5) 于一枚标记，再对两枚标记之和、差同样处理。特别取 $a_0=d e$，由[平移面稿 (6)](plane.md#恢复整条线段)有
$$
          \langle g_d,C g_e\rangle=2c(d+e)P_X(d+e,e/(d+e))+o(c).
                                                                    \tag{9}
$$
任意固定 $a_0$ 时右边另加 $c(d e-a_0)K_X'(d+e)$。这样把有号平方的奇异逐项权换成范数至多一的压缩，输入仅用固定整面上的普通预测。若 $\Pi$ 只含单侧的最小或最大选择，(2) 分别给下界和上界。特别，取最大选择时，在已包含反侧镜像标记的前提下，再多给反侧任意多项判定也只能改变 $o(c)$。这不表明所有判定的系数逐项都有小量上盖。

另有一条对任意原格尺度相关测试一致的必要条件。对任意实盘内 $F$，
$$
  \big|\operatorname{tr}(\sqrt{\rho_A} F_d\sqrt{\rho_A} F)
                          - E[g_d F]\big|
       \le \|a_{F_d}-b_{G_d}\|\sqrt{\Gamma_A(F)}
                      +\|h_{G_d}-g_d\|\|f_F\|.                     \tag{10}
$$
由 (1) 与 Cauchy 即得。特别，两份范数有界时误差为 $o(\sqrt c)$。当 $a_0=d^2$ 并且内盘与参考预测的一阶精确抵消时，(8) 还给 $\langle g_d,C g_d\rangle=o(c)$。但 $\|C g_d\|^2=o(c)$ 在任何实际切线上都已成立，不能从后者单独推断前者。精确的一阶号仍未证。
