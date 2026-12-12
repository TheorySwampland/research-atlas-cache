# 两位置附近的长度与权重

Lacia，`ising-02`。模型为三维最近邻单位耦合、精确临界零场无限体积自由态。$X$ 是轴距一二点归一的任意实际磁切线。采用[缩窗迹图 (1)](../pencil/trace.md)、[正长度迹 (1)](../balance/zero.md)、[内部型 (1)、(3)](../review/internal.md)、t16w [逐切线多乘子](../../20261211-conformal-locality/marginal/fiber.md)与[多项式图 (1)](../../20261211-conformal-locality/marginal/algebra.md)，保留这些候选输入。版本依次为 `8a66aea2`、`404f95dc`、`117ab71c`、`ffbf3e06`、`854d54e5`。以下在偶扇区。结论本身不要求无原子。

## 结论

在内部位置概率的共同谱上写 $p$，$p(x)=0,\ \kappa=p(x^2)=\Lambda^2$。记 $d\tau$ 为正长度上的剪切波 $Z=-J_\ell1/2$ 的谱质量。只在 $\Lambda$ 与零隔开时用它。取紧段 $I\Subset(0,\infty)$、$U\Subset(0,1)$。写
$$
       \rho_t=(1-t)\delta_{-\sqrt{t/(1-t)}}+
                          t\delta_{\sqrt{(1-t)/t}},\qquad
       \widehat p=(x\mapsto x/\Lambda)_*p .
$$
取 $\theta\in C_c^\infty$，在 $\Lambda\in I,\ t\in U$ 的所有正参考位置的一个固定邻域上为一，在非正轴为零。令 $W=p(\theta)$。有 $d_0>0$，在
$$
                \mathcal E=\{\Lambda\in I,\
                    \inf_{t\in U}W_2(\widehat p,\rho_t)<d_0\}
$$
上可取光滑柱截断 $a=1$，$0\le a\le1$，允许用到 $\kappa$。对 $d\tau$ 作此截断的平方后有
$$
   \boxed{\quad
      (\Lambda,W)_*(a^2 d\tau)=f_X^2\,d\lambda\,dw,\qquad
       \|f_X\|_{H^s(\mathbb R^2)}\le C_s,\quad 0\le s<1/2 .
      \quad}                                                        \tag{1}
$$
常数和截断可对 $X$ 一致。

特别地，若 $B\subset I\times U$ 为 Borel 集，$B_\lambda$ 的 $C_0 d^2$ 邻域在实轴上的长度对几乎处处 $\lambda$ 至多 $\tau_0$，$0<d\le d_0$，则
$$
 \boxed{\quad
    \tau\{\Lambda\in I,\ \exists t\in B_\Lambda:
                   W_2(\widehat p,\rho_t)<d\}
        \le C_\alpha \tau_0^\alpha,\qquad 0<\alpha<1 .
    \quad}                                                          \tag{2}
$$
取 $C_0$ 足够大只依赖几何。可测性按谱测度的完备化解释。尤其允许 $t$ 是 $\Lambda$ 的任意 Borel 函数，此时上盖 $O_\epsilon(d^{2-\epsilon})$。这里不需要控制该函数的导数。

## 移到自旋零的通常向量

取固定 $j\ge4$，
$$
             u_R=-\tfrac12 J_\ell[(1+M^2/R^2)^{-j}],\qquad R\ge1 .
$$
则 $\mathcal J u_R=0$，$\mathcal J=MS$ 为质量乘静止自旋。对任意 $l>0$ 有
$$
    \|\mathbf1_{\Lambda\ge l}(u_R-Z)\|\le C_l e^{-c_l R},
      \qquad \|u_R\|+\|M^2 u_R\|\le C R^{5/2}.                       \tag{3}
$$
后式由 $d\rho_{\ell,X}$ 在 $[0,m]$ 上至多 $C m$。首式可将 $(1+M^2/R^2)^{-j}$ 写成 $j$ 份双侧指数密度 $R e^{-R|s|}/2$ 卷积的 Fourier 变换。该卷积在 $|s|>l/4$ 的一次范数和变差均指数小，因至少一份变量绝对值大于 $l/(4j)$，导数可落在任一份。截到 $|s|<l/2$ 并以固定实偶窗补足积分一，误差的变换受 $C_l e^{-c_l R}(1+M)^{-1}$ 控制。截后的窗可在一次范数和变差下用支在 $|s|<3l/4$ 的光滑窗逼近，保持积分一，故由正长度迹稿 (1) 得 (3)。

令 $E_R$ 是 $u_R$ 的谱积分。固定实光滑紧剖面 $g$，对实光滑柱函数 $A$，有
$$
  E_R\mathcal B(A,G_g)=2\Re\langle Au_R,\mathcal J G_g u_R\rangle,
      \qquad \|D^{-r}\mathcal J G_g u_R\|\le C_{r,g} R^5 ,
                     \quad 1/2<r<1,\quad D=\sqrt{1+M^2}.            \tag{4}
$$
此处 $G_g=p(g)$，$\mathcal B$ 为[累积概率稿 (3)](quantile.md#转动方向)的导子。第二式用缩窗迹图。第一式在 $u_R$ 上的理由是每个紧剖面乘 $u_R$ 都在 $D$ 和 $D^{-1}\mathcal J$ 的公共域。按多项式图稿的平方递推，先在公共测试族上移动 $\mathcal J$，再对 $u_R$ 及各 $G_g u_R$ 用型对偶，故递推适用，并不要求 $u_R$ 是该测试族本身的一员。最后取 $[A,[\mathcal J,G_g]]$ 的期望，$\mathcal J u_R=0$ 给 (4)。

以下允许 $A$ 另用 $\kappa$，在 $\kappa$ 上有固定正紧支撑。以 $k_n=x^2\chi(x/n)^2$ 代 $x^2$，其中 $\chi$ 为紧支平顶窗。$|k_n'|\le C\sqrt{k_n}$，故在读数紧片内有共同质量型上盖，且 $p(k_n')\to2p(x)=0$。在任何固定的 $u_R$ 上，质量图收敛由
$$
   \|M A u_R\|^2=\Re\langle M^2 u_R,A^2 u_R\rangle+
                               E_R\operatorname{Var}_p(f_A')
                                                                    \tag{5}
$$
施于差而得，$f_A$ 表关于 $p$ 的一阶变分。确实每个谱点的二阶矩有限，各梯度平方在读数紧片内有共同上盖。左侧转动导子用有界收敛，得到
$$
                 \mathcal B(\kappa,G_g)
                       =p\big((x^2+\kappa)g'-2xg\big).
$$
无需 $\mathcal J\kappa u_R$ 在任何指定域。

## 两个独立的导数

先用 $Y_1=\kappa,\ Y_2=W$。取 $g_1$ 为在两侧全部参考位置的共同邻域等于 $x^2$ 的光滑紧窗，$g_2=\theta$。写 $B_{ij}=\mathcal B(Y_i,G_{g_j})$。在精确两点 $\Lambda\rho_t$ 上有
$$
             B=\begin{pmatrix}
                  0&-2\Lambda\sqrt{t(1-t)}\\
                  -2\Lambda\sqrt{t(1-t)}&0
                \end{pmatrix}.                                     \tag{6}
$$
这里 $\Lambda\rho_t$ 指放大位置。确实 $g_2'$ 在两点为零，$p(g_1')=0$，另有 $\mathcal B(\kappa,G_{g_1})=2\kappa p(x)=0$。各条目只用 $\kappa$ 与有限个紧光滑读数。故可取 $a$ 为这些读数的光滑截断，支在 $\kappa$ 的固定正紧段及 $|\det B|$ 与零有固定间距处，并使 $d_0$ 充分小时在 $\mathcal E$ 上为一。这里每个固定紧光滑读数受 $W_2$ 距离控制。记 $b_{ji}$ 为逆矩阵在此片的光滑延拓。所有这些乘子的所需导数及 (5) 中梯度在片上有界。

置 $\nu=Y_*(a^2d\tau)$。对光滑 $F$ 用 (4)，其中 $g=g_j,\ A=a^2 b_{ji}F(Y)$，对 $j$ 求和。导数落在 $F$ 上的和为 $a^2\partial_i F(Y)$。落在 $a,b_{ji}$ 上的和至多 $Ca|F(Y)|$。在含 $a$ 或其导数的固定紧片上，(3) 允许将任一有界乘子在 $E_R$ 与 $d\tau$ 间替换，误差至多上确界乘 $C e^{-cR}$。于是后一类导数只需 $C\|F\|_{L^2(\nu)}$ 加同类误差。由 (3)、(5)，有
$$
 \begin{aligned}
    \|A u_R\|&\le C\|F\|_{L^2(\nu)}+ C e^{-cR}\|F\|_\infty,\\
    \|D A u_R\|
       &\le C R^k\big(\|F\|_{L^2(\nu)}+\|\nabla F\|_{L^2(\nu)}\big)
                     +C e^{-cR}\|F\|_{C^1}
                         \quad\text{在下述局部估计下}.
 \end{aligned}                                                       \tag{7}
$$
说明第二式。梯度项由 $\operatorname{Var}_p(f_A')\le C a^2(|F|^2+|\nabla F|^2)(Y)$ 得到。余项在本片实际上指数小，因 $M^2 u_R$ 在 $\Lambda\ge l$ 指数小。对 $j\ge4$，$M^2(1+M^2/R^2)^{-j}$ 为 $R^2$ 乘相邻两次幂之差。二者在 (3) 中恢复相同的 $Z$。所以 (7) 还可去掉右端主项的 $R^k$。只有普通范数 $O(R^{5/2})$ 时，不可把它直接换成按 $\nu$ 的二次上盖。

用谱插值控制 $\|D^r A u_R\|$，乘 (4) 的 $R^5$，就得到[平方根密度 (A)](fisher.md#正测度的局部形式)。混合误差以 $\nu$ 的总量与 $\|F\|_{C^1}$ 支付，指数常数可减小。该引理给 $\nu$ 的密度平方根在全部 $H^{1/2-\epsilon}$。$\kappa$ 到 $\Lambda$ 是固定正紧片上的光滑双 Lipschitz 换元，保持这些阶数及共同上盖。于是 (1) 成立。

若 $W_2(\widehat p,\rho_t)<d$，将运送计划按两个参考起点分开。每个起点到其 $\theta$ 平台外有固定正距，落到平台外的质量至多 $C d^2$，故 $|W-t|\le C_0 d^2$。用 (1) 与[任意截面 (3)](fisher.md#任意可测细截面)即证 (2)。若 $B$ 仅为 Borel，膨胀截面定义的带为解析集，可取完备测度，或用有理开段的可数并和投影实现相同估计。

## 对压力分支的限制

采用 06 [穿孔量 (2)](../../20261211-c4-06-exterior-response/invariant/puncture.md#穿孔下界)所指的原始望远镜不等式，或 t16w [两团定位 (1)](../../20261211-conformal-locality/marginal/capture.md)和[临界图 (5)](../../20261211-conformal-locality/marginal/compact.md)的候选前提。记 $m(h)=\sqrt{hK_X(h)}\le C h^{-\delta}$，$\delta=\beta-1/2<1/4$。若线段内部缺陷非零，在任一允许的小盒中有
$$
         c\le m(h)\sum_{k\ge0}m(d_k)\sqrt{\tau_k},\qquad
                  d_k=2^{-k}h ,
$$
其中 $\tau_k$ 是相应两位置管 $W_2< C d_k$ 的质量。此处用较大的整管质量，上游有删去精确两位置的版本。若用 t16w 数式，先按[低阶消去 (2)](../../20261211-conformal-locality/marginal/compact.md)或[无原子 (1)](../infinite/exclude.md)去掉极限向量，再对每一差用图不等式。只在右端可和时需证望远镜余量，按同一临界域的完备化取极限。

由 (2)，在每一级可把 $\Lambda$ 任意可测地指定的、总膨胀宽为 $O(d_k^\sigma)$ 的权窗全部删去，只要 $\sigma>4\delta$。确实取 $\sigma\alpha>4\delta$，删去费用至多
$$
               C h^{-\delta}\sum_{k\ge0}d_k^{\sigma\alpha/2-\delta}
                             = O(h^{\sigma\alpha/2-2\delta})=o(1).
$$
因此非零分支所需的两位置管不能全靠每个长度上固定有限条权重曲线，也不能靠每级至多 $O(d_k^{-p})$ 条且 $p<2-4\delta$ 的精确图。这里删去的是**普通谱质量上盖中的一部分**，没有把可测截断直接移过磁场。一般情形的 $t$ 可以填满一个区间，尚未控制整管，未得完整 C。
