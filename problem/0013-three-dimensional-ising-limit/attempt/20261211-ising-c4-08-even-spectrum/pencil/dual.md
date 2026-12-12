# 只用物理反对偶的全频高角判据

本端 Lacia。采用[同楔乘积 (1)–(7)](../charge/product.md)、[同楔单簇还原](../charge/side.md#从总光向导数取回单簇)、[双簇真长度 (1)](../cluster/limit.md)、[两端图分解 (5)](../cluster/graph.md)、[角型的 Fourier 表示 (3)–(4)](../residue/commutator.md)、[真长度联络型 (1)–(5)](../ward/connection.md)及其上游候选。这里不要求 $C$ 在任何 $A$ 正则域上有角 Hilbert 空间代表。不使用[高角方向稿](direction.md)的联络图前提。

## 全频判据

角型为 $P_\xi=A+2\xi C+\xi^2 I\ge0$，型域 $\mathcal V=\operatorname{Dom}\sqrt{1+A}$，$T=iC$。对 $E\ge1$ 及 $u\in\operatorname{Dom}(1+P_\xi)^{3/2}$ 置
$$
 \begin{aligned}
     K_\xi[u]&=2\Re T(P_\xi u,u),\\
     G_{E,\xi}(u)^2&=\|(1+P_\xi/E)^{3/2}u\|^2
                      +\|(1+P_\xi/E)^{-1/2}Tu\|^2 ,\\
     d_E&=\sup_{\xi\in\mathbb R,\ G_{E,\xi}(u)\le1}
                              \frac{-K_\xi[u]}{E} .
 \end{aligned}
$$
第二项用 $\mathcal V^*$ 到底空间的连续作用。$0\le d_E\le1$，因为
$\|(1+P_\xi/E)^{1/2}P_\xi u\|\le E\|(1+P_\xi/E)^{3/2}u\|$。在居中偶部分，若有
$$
               \boxed{\qquad \liminf_{E\to\infty}d_E=0,\qquad}     \tag{1}
$$
则 $\mathcal P\le0,\ K\ge0,\ d=0$。允许伸缩不变测度总量无穷，角侧条件在整体上取。这里只需一列共同的尺度，没有先将 $K_\xi$ 识别成 $K_0$。

## 将同楔反对偶提高半阶

写 $H=\mathsf M^2$，$\mathscr W=\operatorname{Dom}\mathsf M$，图范数用 $(1+H)^{1/2}$。记 $a,b,-k$ 为三份平移，$Q=b(Y^2+\kappa)$，$Y=i\partial_k$，$G_\lambda$ 是[高角方向稿](direction.md#乘积波的整体维里式)的全内部伸缩反 Hermitian 生成元。取[同楔单侧稿](../charge/side.md#两簇对角值)的有限和 $y_R$，两簇各带一次 $\partial_b$，均作尺度磨光，第二簇还作推进 Gaussian。令
$$
       z_R=b^2 y_R,\qquad
            T_{\rm phys}=i(D+D_{\rm geom}),\quad D=i[a,Q]/2 .
$$
各测试在有限扩大紧中心支撑上使用。对每个固定的平移多项式 $p$ 有
$$
       \sup_{R\ge1}\left(
          \|p z_R\|_{\mathscr W}
                 +\|T_{\rm phys}p z_R\|_{\mathscr W^*}\right)<\infty .
                                                                    \tag{2}
$$
这里 $T_{\rm phys}$ 先用[同楔乘积 (2)](../charge/product.md)的物理定义。

确实，单簇的光滑局域向量 $x$ 在 $Q^2$ 域，$a x$ 在 $Q$ 域，见[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)。推进 Gaussian 下仍同样成立。由[抛物线乘子型等式 (7)](../ward/transport.md#虚参数的耗散)，
$$
        \|\sqrt a\,F(Q)x\|^2
             \le\|a x\|\|F(Q)^2x\|+2\|\sqrt Q\,F'(Q)x\|^2 .
$$
取 $F(q)=q\chi(q/N)$，$\chi$ 光滑紧支、近零恒一，右侧一致有界。故 $Qx\in\operatorname{Dom}\sqrt a$，从而 $T_{\rm phys}x\in\mathcal H_{-1/2}(a)$，范数用 $(1+a)^{-1/2}$。同楔乘积的两枚有界乘子及所需的各阶导数在这个图上有界，一致于 $R$。由[对楔代表的平移导数](../charge/product.md#对楔代表的平移导数)在底空间和一阶图的界作半阶插值及对偶即可，也可用平移差分的半阶积分。于是[同楔乘积 (2)](../charge/product.md#结论)给 $T_{\rm phys}p y_R$ 在 $\mathcal H_{-1/2}(a)$ 上的一致界。

$T_{\rm phys}$ 与 $b,k$ 交换。对 $b$ 由 $[Q,b]=0$ 及几何伸缩减推进保持 $b$。对 $k$，用 $V_r=e^{-irk}$，$V_r^* D V_r=D+rk$，$V_r^*D_{\rm geom}V_r=D_{\rm geom}-rk$。两式均可对平移光滑乘积测试在反对偶中取导而得交换，因各平移微分后的 $Q$ 域仍存在，或先取小平移卷积再去卷积。故 $T_{\rm phys}p z_R=b^2 T_{\rm phys}p y_R$，且 $b,k$ 的固定幂可继续移入该式右端。由
$$
    \frac{b^4(1+a)}{1+H}
       =\frac{b^4+b^3(H+k^2)/2}{1+H}
                       \le C(1+b^4)(1+k^2)
$$
在 $b>0$ 上的共同谱演算，得 (2)。这里 $b$ 的预乘也消去了真空。普通质量图界由 $H=2ab-k^2$ 的平移微分直接得到。

## 压力的实配对

在这些乘积波上有
$$
         T_{\rm phys}z_R=-\tfrac14[H,\kappa]z_R-G_\lambda z_R,
        \qquad
         \mathcal J(z_R,z_R)
              =-8\Re\langle H z_R,T_{\rm phys}z_R\rangle .          \tag{3}
$$
第一式在 $\mathscr W^*$，第二式为 $\mathscr W,\mathscr W^*$ 配对。核对大端和零端如下。每个固定 $R$，$\kappa z_R,\kappa H z_R\in\mathcal H$，而且 $\kappa^2 z_R\in\mathcal H$，由 $b\kappa\le Q$ 及 $b^2\kappa^2\le Q^2$ 的共同谱。固定 $R$ 的乘积的 $Q^2$ 域，先在每个推进参数下取两簇所在的共同抛物线楔，按[高斯卷积 (14) 的定位界](../charge/cluster.md#第二簇的推进高斯卷积)和[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)取二阶，至多支付推进参数的固定指数。$Q^2$ 的图界不需要对 $R$ 一致。由真长度的双对易子乘子式，对 $f(\lambda)=\lambda^2\chi(\lambda^2/N)$ 有
$$
     \|\mathsf M f z_R\|^2
           \le C\left(\|H z_R\|\,\|\kappa^2 z_R\|
                              +\|\Lambda z_R\|^2\right).
$$
故 $\kappa z_R\in\mathscr W$，$[H,\kappa]z_R$ 按型有意义。固定的平移多项式也可插入。

在正紧 $b$ 带和紧 $k$ 光滑测试上，
$[a,Q]=([H,\kappa]+[k^2,Y^2])/2$，先把 $aQ$ 的 $a$ 留在测试一侧即可，内部只要质量型域。用 $[k^2,Y^2]=4k\partial_k+2$ 及
$G_\lambda=k\partial_k+1/2-iD_{\rm geom}$ 得 (3) 第一式。两端在 $\mathscr W^*$，故可由稠密性去外部窗。在零长度上也使用整份 $G_\lambda$。任意固定 $j$，
$$
                 \|G_\lambda H^j z_R\|=O_j(1+R) .                    \tag{4}
$$
这由[逆长度 (4)](../cluster/rate.md#伸缩微分)的导数展开得出，保留原来的 $R$ 因子，不乘逆长度，$k\partial_k=-ikG/b$ 的分母已有预乘。对 $G_\lambda$ 的质量共轭微分给 $\Re\langle Hz_R,G_\lambda z_R\rangle=\|\mathsf M z_R\|^2$，见[高角稿 (4) 前](direction.md#乘积波的整体维里式)。故在原始 $\mathcal J$ 中将 $H^2$ 的一份移至 $\kappa z_R\in\mathscr W$，即得 (3) 第二式。

在紧正长度带内，以下统一用 $T_{\rm phys}$ 表示 $-[H,\kappa]/4-G_\lambda$ 的局部反对偶作用。对有 $\mathscr W$ 图和一次内部伸缩导数的波，它在该带具有 $\mathscr W^*$ 代表，按[联络型](../ward/connection.md)在角测试上就是 $T$。它斜对称，且与实的光滑长度乘子 $\chi_R$ 交换。后一点由 $[[H,\kappa],\chi_R]=-4D_\lambda\chi_R$ 直接得到。局部计算可将 $\kappa$ 在所测带外光滑截去。所配两槽都有一次内部伸缩导数，所以 $G_\lambda$ 可直接移槽。

## 在簇距尺度作质量磨光

固定 $0<\delta<1/8$，令 $0\le\chi\le1$ 光滑，支于 $[\delta,1]$，在 $[2\delta,3/4]$ 为一，$\chi_R=\chi(\Lambda/R)$。先固定 $\delta$ 令 $R\to\infty$，再送 $\delta\downarrow0$。有
$$
     \lim_{\delta\downarrow0}\limsup_R
                       \|(1-\chi_R^2)H z_R\|_{\mathscr W}=0 .       \tag{5}
$$
普通范数对 $H z_R$ 及 $H^2 z_R$ 均由[高角稿 (7)](direction.md#只在真长度与簇距同阶的带上取角型)的双簇极限得到。质量型用乘子等式，$|(1-\chi_R^2)'|\le C_\delta/R$ 即够。因而 (3) 的末式只需计算 $\langle\chi_R H z_R,T_{\rm phys}\chi_R z_R\rangle$，误差按 (5) 的次序消失。

取[图分解 (5)](../cluster/graph.md#质量平滑与长度截断)的有限传播恒等式 $I=\sum_{j=0}^n F_j H^j$，取 $n=5$，$F_j=f_j(\mathsf M)$，置
$$
       \psi_R=\sum_{j=0}^n F_j\chi_R H^j z_R,\qquad
            w_l=H^l\psi_R-\chi_R H^l z_R\quad(l=0,1).
$$
$\psi_R$ 在 $\operatorname{Dom}H^2$，其支撑及各所需质量像的支撑都在 $[\delta R-r, R+r]$，$r$ 为固定传播半径。对固定 $\delta$，
$$
     \|w_0\|_{\mathscr W}+\|w_1\|_{\mathscr W}=O_\delta(R^{-1}),
         \qquad \|G_\lambda w_0\|=O_\delta(1).                     \tag{6}
$$
证明。普通范数用 $w_l=\sum_j[H^l F_j,\chi_R]H^j z_R$，按[有限传播的带分解 (11)](../charge/decay.md#平滑高片的误差)取 $O_\delta(1/R)$。在 $\mathscr W^*$ 中，
$$
          H w_l=\sum_j[H^{l+1}F_j,\chi_R]H^j z_R
                          -[H,\chi_R]H^l z_R .
$$
首项仍在普通范数为 $O_\delta(1/R)$。末项用
$\|[H,g]\|_{\mathscr W\to\mathscr W^*}\le C\|g'\|_\infty$，这里 $g$ 为真长度的光滑实紧带窗。这由 $e^{-it g}H e^{it g}=H+it[H,g]+t^2(g')^2$ 按型非负、对 $t$ 优化再极化得到。因此 $\|(1+H)w_l\|_{\mathscr W^*}=O_\delta(1/R)$，正是该质量图界。对伸缩导数用 $w_0$ 的交换子式，移过 $F_j$ 仅产生有界有限传播的导数乘子。$D_\lambda\chi_R$ 的长度导数仍为 $O_\delta(1/R)$，最后一项以交换子的 $O_\delta(1/R)$ 配 (4) 的 $O(R)$ 即可。

有 $\|T_{\rm phys} w_0\|_{\mathscr W^*}=O_\delta(1)$。确实在其带支撑附近将 $\kappa$ 换为实光滑紧带函数 $g$，使 $\|g'\|_\infty=O_\delta(R)$，由上面的质量对易子界及 (6) 即得。由 (2)，$T_{\rm phys}\chi_R z_R$、$T_{\rm phys}\chi_R H z_R$ 也在同一反对偶图一致有界。故
$$
    \langle H\psi_R,T_{\rm phys}\psi_R\rangle
           =\langle\chi_R H z_R,T_{\rm phys}\chi_R z_R\rangle
                                                   +O_\delta(R^{-1}).
                                                                    \tag{7}
$$
含 $w_1$ 的项直接用 (6)。余项 $\langle\chi_R H z_R,T_{\rm phys} w_0\rangle$ 必须先由斜性把 $T_{\rm phys}$ 移到第一槽，再用 (6)。这一换位避免了要求 $T_{\rm phys}$ 与质量磨光对易。

## 角侧的两个图

按[角型 Fourier 稿 (3)–(4)](../residue/commutator.md#压力的-fourier-表示)，记 $\mathcal T v=\lambda^{1/2}v(\log\lambda)$，$\mathfrak q[v]=\|\mathsf M\mathcal T v\|^2$，其算子为 $Q_*$，在 Fourier 侧为 $P_\xi$ 的直积分。为避免混淆，本页 $Q_*$ 只表示这个对数闭型的算子。取
$$
         v_R=R\,\mathcal T^{-1}\psi_R,\qquad E=R^2 .
$$
有
$$
             \int_{\mathbb R} G_{E,\xi}(\widehat v_R(\xi))^2\,d\xi
                                                    \le C_\delta .   \tag{8}
$$
第一项为 $\|(1+Q_*/E)^{3/2}v_R\|^2$。由支撑、(6) 及普通图上盖，
$$
    \|v_R\|=O_\delta(1),\qquad
      \|Q_*^{3/2}v_R\|=\|\mathsf M(R\lambda^2 H\psi_R)\|
                                            =O_\delta(R^3).
$$
这里 $Q_*v_R=R\mathcal T^{-1}\lambda^2 H\psi_R$，且 $\|H\psi_R\|_{\mathscr W}=O_\delta(1)$，乘子型界支付 $\lambda^2$。

第二项对偶验证。取支于紧正长度的对数测试 $v$，初取光滑角图值。由内带的 $T_{\rm phys}=T$，
$$
    \int T(\widehat v,\widehat v_R)\,d\xi
            =\langle R\lambda^{-2}\rho(\lambda/R)\mathcal T v,
                                       T_{\rm phys}\psi_R\rangle ,
$$
$\rho$ 是稍大的正紧窗，在所有上述支撑附近恒一。由 (2)、(6) 后的反对偶界，右侧的模至多为
$$
               C_\delta\left(\|v\|+R^{-1}\sqrt{\mathfrak q[v]}\right).
$$
确实乘子 $R\lambda^{-2}\rho(\lambda/R)$ 的模为 $O_\delta(R^{-1})$、长度导数为 $O_\delta(R^{-2})$，在该带 $\|\mathcal T v\|\le C_\delta R\|v\|$。严谨地取得局部质量上盖时，另取稍大窗 $\rho_1$，和 $\rho_2$ 构成 $\rho_1^2+\rho_2^2=1$ 的光滑分割，两者长度导数为 $O_\delta(R^{-1})$，$\rho_1$ 在原窗支撑恒一且紧含于正带。两式相加的乘子公式给 $\|\mathsf M(\rho_1\mathcal T v)\|^2\le\mathfrak q[v]+C_\delta\|v\|^2$，再应用有界乘子图界即可。$\psi_R$ 在紧带有 $\mathscr W$ 图及 $G_\lambda$ 导数，故 $v_R$ 有角型图，前述 Fourier 型配对合法。紧支光滑角图值测试在 $\mathfrak q$ 图稠密，由[联络稿](../ward/connection.md#对数长度上的闭型)的定义及对数平移磨光即可。于是配对给 $(1+Q_*/E)^{1/2}$ 图上的连续泛函。在任一有界 Fourier 频带上，$1+P_\xi$ 与 $1+A$ 图等价，故该泛函的反对偶纤维正是 $T\widehat v_R$。穷尽频带给 (8) 第二项。

## 一列尺度即可

对 $\psi_R$，(3) 的相同证明适用，且[角型 Fourier 表示 (4)](../residue/commutator.md#压力的-fourier-表示)给
$$
   -8\Re\langle H\psi_R,T_{\rm phys}\psi_R\rangle
     =-\frac4{R^2}\int K_\xi[\widehat v_R(\xi)]\,d\xi
                                          \le 4 C_\delta d_{R^2} .
$$
按 (1) 选择 $R\to\infty$ 的一列，固定 $\delta$ 时右边趋零。由 (3)、(5)、(7)，再令 $\delta\downarrow0$，沿该列有 $\limsup\mathcal J(z_R,z_R)\le0$。同楔压力加法本有全极限，所以选择子列不影响[同楔单簇还原](../charge/side.md#从总光向导数取回单簇)。这里 $z_R=b^2y_R$，总光向动量的次数为五。由此 $\mathcal P\le0$，$K\ge0$，再用[一侧交换子排除](sign.md)得 $d=0$。

## 任意固定宽度的频率窗

还可把 (1) 的上确界只取在
$$
                |\xi|\le a_*\sqrt E
$$
上，$a_*>0$ 任意固定一个即可。记缩窗后的数为 $d_E(a_*)$。证明这一加强只须给 (8) 第一项多控制一次伸缩导数。

令 $p_x=-i\partial_x$。有
$$
                 \|(1+Q_*/R^2)^{3/2}p_x v_R\|\le C_\delta R .     \tag{9}
$$
确实 $\|G_\lambda\psi_R\|+\|G_\lambda H\psi_R\|_{\mathscr W}=O_\delta(R)$。将导数移过 $F_j$ 或 $H F_j$，只产生对乘子作一次 Euler 导数后的算子，$n=5$ 保证后者乘 $\mathsf M$ 也有界。$G_\lambda$ 作用于截断输入时，窗的对数导数一致有界，$H^j z_R$ 的导数用 (4)。这些导数在正长度部分的支撑仍在原带。故 $\|p_x v_R\|\le C_\delta R$。又 $Q_*$ 与 $p_x$ 强对易，且
$$
       \mathcal T p_x Q_* v_R=-i R\lambda^2(G_\lambda+1)H\psi_R .
$$
其质量型半范数为 $O_\delta(R^4)$，由乘子型上盖即可。用共同谱定理先在有界谱带上算，再穷尽，即得 (9)。

因此对 $B>1$，
$$
     R^{-2}\int_{|\xi|>BR}|K_\xi[\widehat v_R(\xi)]|\,d\xi
                             \le C_\delta/B .
$$
这是因为配对中 $(1+P_\xi/R^2)^{-1/2}T\widehat v_R$ 的二次范数由 (8) 控制，另一端 $(1+P_\xi/R^2)^{1/2}P_\xi\widehat v_R/R^2$ 在该尾的二次范数由 (9) 多给 $1/B$。

若 $d_{E_n}(a_*)\to0$，取任意固定 $l\ge1$，在双簇极限中选 $R_n=\sqrt{E_n}/l$。于是 $E_n=l^2R_n^2$。由谱定理
$$
           G_{E_n,\xi}(u)\le l\, G_{R_n^2,\xi}(u).
$$
在 $|\xi|\le a_*l R_n$ 上用 $d_{E_n}(a_*)$，其余用 (9) 后的尾界，得到
$$
    \limsup_{n\to\infty}
       \big(-8\Re\langle H\psi_{R_n},T_{\rm phys}\psi_{R_n}\rangle\big)
       \le \limsup_{n\to\infty}4 C_\delta l^4 d_{E_n}(a_*)
                                 +\frac{C_\delta'}{a_*l}
       = \frac{C_\delta'}{a_*l}.
$$
先固定 $\delta$，利用未截断的同楔压力有全极限及 (5)、(7)，把此估计送回该全极限。其 (5) 误差与所选 $l$ 无关。再送 $l\to\infty$，最后送 $\delta\downarrow0$，仍得压力非正。

**范围。** (1) 尚未在实际网取得。一个非零泄漏至少要求每个固定 $a_*>0$ 的 $d_E(a_*)$ 都有严格正的下极限，即所有充分高尺度都须存在相应的负角方向。这份必要条件没有单独的联络算子域前提。

## 裸角条件的检验

(1) 用到的缺口确实不能由 $P_\xi\ge0$ 及无量纲位置的角速度等式单独填上。可取[无折点模型](../residue/model.md#无折点的对照)主行中的角算子。令 $\mathcal N=L^2(\mathbb R,dx)$，
$$
       T=\partial_x,\qquad C=-i\partial_x,\qquad
       A=-\partial_x^2+\tfrac14+e^{2x}.
$$
$A$ 取所写非负型的闭包，$P_\xi=(C+\xi)^2+1/4+e^{2x}$ 按型非负。实共轭保持 $A$ 且使 $C$ 变号。取无量纲位置 $\nu=(\delta_1+\delta_{-1})I/2$，则[联络型 (3)](../ward/connection.md)两式均成立，因为两点条件概率上 $1,y$ 已张成整个二次空间。对紧支光滑波，
$$
                   K_0[u]=-2\int e^{2x}|u(x)|^2dx .
$$
该式也是有质量的半轴 $\lambda=r$ 模型直接取 $x=\log(\lambda m)$ 的角读数。

固定非零紧支光滑 $f$，令 $u_E(x)=f(x-\tfrac12\log E)$。在 $\xi=0$，
$$
         -K_0[u_E]/E=2\int e^{2x}|f(x)|^2dx>0,
               \qquad \sup_{E\ge1}G_{E,0}(u_E)<\infty .
$$
后者的第二项由 $\|f'\|$ 控制。第一项提高到二次幂后，将 $1+A/E$ 平移回 $1+e^{2x}+E^{-1}(-\partial_x^2+1/4)$，对固定 $f$ 作用两次的一致界即够。故每个窗口的 $d_E(a_*)$ 确有一致正下界。也可见[高角方向稿 (1)](direction.md#结论)在这里失败。此检验没有实现完整换轴、逐中心接触和实际局域网，不能据此判断物理判据为假。
