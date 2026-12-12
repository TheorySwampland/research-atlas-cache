# 压力只需检验联络有界的高角方向

本端 Lacia。采用[同楔联络乘积 (1)–(7)](../charge/product.md)、[联络的底空间上盖 (1)–(10)](../charge/decay.md)、[同楔单侧界](../charge/side.md)、[双簇真长度 (1)](../cluster/limit.md)及其上游候选。角记号与[弱正则判据](resolvent.md)相同，$L=1+A,\ \mathcal V=\operatorname{Dom}\sqrt L,\ T=iC$。本页改用两次总光向微分，不对质量与联络作交换。总量无穷时，角侧在伸缩不变整体上应用，两簇测试只用尺度光滑的紧中心支撑。

## 结论

设 $C:\mathcal V\to\mathcal N$ 图有界。取 $K[u]=2\Re\langle Lu,Tu\rangle$ 于 $\operatorname{Dom}L$。若
$$
 \boxed{\quad
    \liminf_{E\to\infty}
        \inf_{\substack{u\in\operatorname{Dom} L,\ \|Lu\|\le E\\
                             \|u\|^2+\|Cu\|^2\le1}}
                     E^{-1}K[u]\ge0 ,
   \quad}                                                          \tag{1}
$$
则 $\mathcal P\le0,\ K\ge0,\ d=0$。这只是对普通范数和联络范数同时有界的方向检验。没有要求 $K$ 对 $A$ 的相对型界有限。等价地，记 $g(u)^2=\|u\|^2+\|Cu\|^2$，则
$$
    K[u]\ge-\epsilon\|Lu\|\,g(u)-c_\epsilon g(u)^2
                             \qquad(\epsilon>0).                    \tag{2}
$$
由 (1) 推 (2) 时先除以 $g(u)$，在有界 $E$ 上用 $|K[u]|\le2\|Lu\|\,g(u)$。反向直接。因 $A[u]\le\|Lu\|\,g(u)$，故[弱正则稿 (4)](resolvent.md)给 (2)。若还需要取得 $C$ 图界，可先使用该稿的 (1) 或 (9) 作独立输入。本页尚未从实际网得到 (1)。

## 乘积波的整体维里式

用 $H=\mathsf M^2$，$P_+=\mathbf1_{\{\Lambda>0\}}$，$P_0=I-P_+$，并以 $G_\lambda$ 表示整个内部伸缩 $U_{e^{-s}}$ 在零处的强导数，不除以 $i$。在正长度上 $G_\lambda=D_\lambda+1/2$，其中 $D_\lambda=\lambda\partial_\lambda$。$G_\lambda$ 允许在零长度部分另有作用。令 $y_R$ 为[同楔单侧稿](../charge/side.md#两簇对角值)的有限和，两簇各带一次 $\partial_b=[b,\cdot]$，第二簇还有推进 Gaussian，均在尺度上磨光。取
$$
                       z_R=b^2 y_R .
$$
以下有界常数可依赖这份固定输入。所有 $\|H^j z_R\|$ 一致有界。写 $D=i[a,Q]/2$，$D_{\rm geom}$ 为[物理伸缩减推进](../charge/product.md#几何伸缩与联络)的生成元，$T_{\rm phys}=i(D+D_{\rm geom})$。在外部 $b>0$，$G=bY=ib\partial_k$，有
$$
      G_\lambda=k\partial_k+\tfrac12-iD_{\rm geom},
         \qquad k\partial_k=-ikG/b .
$$
这里第一式在零长度也用内部伸缩的定义，外部作用在 $dk$ 上需有 $1/2$ 的 Jacobian 项。

对每个固定 $R$，[底空间上盖 (8)–(10)](../charge/decay.md#检查零长度端)给 $\kappa z_R\in\operatorname{Dom} H$，且
$$
  [H,\kappa]z_R=-4P_+(G_\lambda+T) z_R,\qquad
           T_{\rm phys}z_R=P_+ T z_R-P_0G_\lambda z_R .             \tag{3}
$$
为读出第二式，按所引 (9) 有 $iD=-([H,\kappa]+[k^2,Y^2])/4$，其中 $[k^2,Y^2]=4k\partial_k+2$，与 $iD_{\rm geom}$ 相加即可。$b^2$ 预乘已去掉 $b=0$ 部分。特别由该稿 (2)，
$$
             \|T_{\rm phys}z_R\|+\|P_+T z_R\|=O(1).
$$
对 $G_\lambda$ 的域，下节给出二阶上盖。伸缩关系有
$$
                 \Re\langle H z_R,G_\lambda z_R\rangle
                            =\|\mathsf M z_R\|^2 .
$$
确实 $\langle H z_R,e^{sG_\lambda}z_R\rangle
=e^{2s}\langle z_R,e^{sG_\lambda}H z_R\rangle$，右边先把酉移入第一槽再微分。因此由[压力型原式](../charge/criterion.md#结论)，
$$
 \begin{aligned}
       \mathcal J(z_R,z_R)
         &=2\Re\langle H z_R,[H,\kappa]z_R\rangle
                                     +8\|\mathsf M z_R\|^2\\
         &=-8\Re\langle H z_R,T_{\rm phys}z_R\rangle .
 \end{aligned}                                                       \tag{4}
$$
第一行将 $H^2$ 中的一份移到 $\kappa z_R$，由 (3) 合法。没有把 $H$ 与 $P_+$ 交换。

## 两份伸缩导数和角图

有
$$
    \|G_\lambda^j z_R\|=O((1+R)^j)\quad(j=1,2),\qquad
              \|P_+ T G_\lambda z_R\|=O(1+R).                     \tag{5}
$$
说明每份导数的来历。$G_\lambda$ 用上述外变量公式，$G$ 与 $b$ 对易，且 $[k,G]=-ib$。$D_{\rm geom}$ 保持 $b$，对 $k$ 按一次齐次缩放。故两次导数全部展开后，预乘的 $b^2$ 足以消去分母。余下项是平移多项式和至多两次 $G,D_{\rm geom}$ 作用于原来的乘积。将每份群导数作用于两簇时，除了分别微分各簇，还因 $\tau_R$ 至多产生一个 $R$ 乘平移微分，见[逆长度 (4)](../cluster/rate.md#伸缩微分)。二次微分也至多为二次增长。推进高斯下，$G$ 导数移过推进只多固定指数。几何伸缩微分作用在磨光窗和中心权上，仍是同类。所有微分后的乘积均保留每簇至少一份 $\partial_b$。这证明第一项，可先在紧外变量窗上作分布计算，再由这些底空间向量得到相应强导数。

只作一次 $G_\lambda$ 微分时还保留总 $b$ 的至少一次幂。因此各项都是[联络上盖 (2)](../charge/decay.md#结论)许可的波乘至多一次 $R$，给 (5) 末项。该稿的角图 (6) 对 $z_R,G_\lambda z_R$ 逐个 $R$ 合法。由此 $P_+z_R$ 对数长度的一阶弱导数也在角图中，且 $D_\lambda(T z_R)=T D_\lambda z_R$ 在正长度按分布成立。具体可在任一紧正长度带作对数变量的小平移卷积，利用 $z_R,D_\lambda z_R$ 都在 $L^2_{\rm loc}(\mathcal V)$，再用 $T:\mathcal V\to\mathcal N$ 有界性。

在内带按[真长度联络型](../ward/connection.md)微分，得到
$$
     A z_R=\lambda^2 H z_R+(D_\lambda^2-D_\lambda+\tfrac14)z_R
                          +2T(D_\lambda-\tfrac12) z_R .             \tag{6}
$$
右侧在每个固定正长度带是底空间向量，故 (6) 从型等式给 $z_R$ 在带上属于 $L^2(\operatorname{Dom} A)$。可先用紧支标量窗与 $\mathcal V$ 向量测试，再用 $1+A$ 的有界预解恢复逐点的算子域。

## 只在真长度与簇距同阶的带上取角型

固定 $0<\delta<1/8$，取 $0\le\chi\le1$ 为正长度光滑窗，支在 $[\delta,1]$，在 $[2\delta,3/4]$ 为一。记 $\chi_R=\chi(\Lambda/R)$。由[双簇极限 (1)](../cluster/limit.md#联合极限)，
$$
        \lim_{\delta\downarrow0}\limsup_{R\to\infty}
                        \|(1-\chi_R^2)H z_R\|=0 .                   \tag{7}
$$
确实 $H z_R$ 是同楔内逐簇居中的有限个乘积波之和，按 Leibniz 展开即可。逐项的 $\Lambda/R$ 极限在 $(0,1/2]$ 中。该极限对楔内有界元成立，所以允许推进 Gaussian。中心积分只在有限扩大紧片，普通范数一致有界。由 (4)、(7) 和 $\|T_{\rm phys}z_R\|=O(1)$，可只算
$-8\Re\langle\chi_R H z_R,\chi_R T z_R\rangle$，所引入的误差按 (7) 的次序消失。

置
$$
                    w_R=(R/\Lambda)\chi_R z_R .
$$
约定在零长度取零。固定 $\delta$ 后，由 (3)、(5)、(6)，
$$
      \|w_R\|+\|Tw_R\|=O_\delta(1),\qquad
                         \|Lw_R\|=O_\delta(R^2).                   \tag{8}
$$
$L,T$ 均在每个正长度纤维上作用。还有
$$
    R^{-2}\int K[w_R] =
         2\Re\langle\chi_R H z_R,\chi_R T z_R\rangle+O_\delta(R^{-1}).
                                                                    \tag{9}
$$
左侧包括所有剩余外变量的积分。代入 (6)，$T(D_\lambda-1/2)z_R$ 项由 (5) 直接给 $O_\delta(R^{-1})$，低阶导数和常数同理。对 $D_\lambda^2 z_R$ 项，写 $g_R=\lambda^{-2}\chi_R^2$，在 $d\lambda$ 上 $D_\lambda^*=-D_\lambda-1$，分部得到
$$
 \begin{split}
   \Re\langle D_\lambda^2 z_R,g_R T z_R\rangle
     &=-\Re\langle D_\lambda z_R,(D_\lambda g_R+g_R)Tz_R\rangle\\
     &\quad-\Re\langle D_\lambda z_R,g_R T D_\lambda z_R\rangle .
 \end{split}
$$
末项严格为零，因 $T$ 斜 Hermitian。其余项由 $|g_R|+|D_\lambda g_R|=O_\delta(R^{-2})$ 和 (5) 给同样的误差。由于窗支撑在内带，分部所需的一阶图已在 (5) 后核对。这样得到 (9)。

## 一侧消项

对 $w_R$ 的各角向量用 (2)，积分后一次 Cauchy，配合 (8)，得
$$
       R^{-2}\int K[w_R]\ \ge\
             -C_\delta\epsilon-C_\delta c_\epsilon R^{-2} .
$$
先固定 $\delta$，再依次令 $R\to\infty,\ \epsilon\downarrow0$，得 (9) 右边的下极限非负。此后送 $\delta\downarrow0$，由 (4)、(7) 得
$$
   \limsup_R\,8\mathcal P(y_R,b^5 y_R)
             =\limsup_R\mathcal J(z_R,z_R)\le0 .
$$
这里 $z_R=b^2y_R$ 对应总光向动量的五次幂，按[图分解 (7)](../cluster/graph.md#回到光面迹)的紧外带展开及去带即可。应用[同楔单侧稿的单簇还原](../charge/side.md#从总光向导数取回单簇)，将 $t^3$ 换为 $t^5$，仍为非负权，得到 $\mathcal P\le0$，进而 $K\ge0$。由[单侧交换子排除](sign.md)，先在全局消去 $Cd$，再于有限不变片消去泄漏。

**范围。** 证明只测同楔乘积的真实角方向。关键是 (7) 用质量平方后的波作长度集中，另一槽只需联络的底空间一致界。没有由逆长度的一阶图控制未截断波的 $\Lambda^{-2} A$ 全轴范数。
