# 二分之一阶图之外的高角判据

本端 Lacia。采用[弱角判据](resolvent.md)、[高角方向](direction.md)、[同楔乘积](../charge/product.md)、[底空间上盖](../charge/decay.md)及其上游候选。下文另证所需的域，撤去高角方向稿预设的 $C:\operatorname{Dom}\sqrt{1+A}\to\mathcal N$ 图界。只对指定的单簇和乘积波取联络的 Hilbert 空间作用。

## 结论

沿用 $L=1+A$，$\mathcal V=\operatorname{Dom}\sqrt L$，$P_t=(1+tL)^{-1}$，$T=iC:\mathcal V\to\mathcal V^*$，$K[w]=2\Re T(Lw,w)$。令
$$
     g_t(u)^2=\|u\|^2+\|P_t^{1/2}Tu\|^2 .
$$
若对每个 $\epsilon>0$ 存在 $c_\epsilon<\infty$，使对所有 $u\in\mathcal V$，
$$
 \boxed{\quad
    \limsup_{t\downarrow0}
       \left(K[P_tu]+\epsilon\|P_t^{1/2}L u\|g_t(u)
                                   +c_\epsilon g_t(u)^2\right)\ge0 ,
    \quad}                                                         \tag{1}
$$
则 $\mathcal P\le0,\ K\ge0,\ d=0$。这是允许 $C$ 起初只有型意义的条件。也可只用以下不取正则极限的两条输入。

* $T$ 在 $\operatorname{Dom}L$ 上已有 $\mathcal N$ 值，且对 $L$ 的相对算子界为零，即 $\|T(L+\beta)^{-1}\|\to0$。
* 令 $g(u)^2=\|u\|^2+\|Tu\|^2$。对每个 $\epsilon>0$ 存在 $c_\epsilon<\infty$ 使
    $$
          K[u]\ge-\epsilon\|Lu\|g(u)-c_\epsilon g(u)^2
                            \qquad(u\in\operatorname{Dom}L^{3/2}).     \tag{2}
    $$

一份便于检验的中间结论是
$$
    \boxed{\qquad T:\operatorname{Dom}L^{2/3}\longrightarrow\mathcal N
                              \quad\text{图有界}.\qquad}           \tag{3}
$$
若已直接具备 (3)，则配 (2) 即够。本页不声称 (3) 单独推出半阶图代表。结论允许无穷总量的回归测度，角判据施于整体。尚未在实际网证明 (1) 或这两条输入。

## 一份随角带变化的强制方程

取 $0<\gamma<1/4$，稍后固定得充分小。取 $\beta$ 充分大但任意，置
$$
           Y=L+\beta,\qquad \alpha=\gamma\sqrt\beta,\qquad
                          \alpha\ge 4c_\gamma+1 .
$$
令 $v$ 支在 $L\le 2\beta$，$f=Yv$，取 $(Y+\alpha T)u=f$ 的唯一型解。因 $\Re T[u]=0$，与[弱角稿 (7) 前](resolvent.md#逐带拼出可逆算子)相同，有
$$
     Y[u]\le Y[v],\qquad
         \|u-v\|\le \frac{\alpha}{2\beta}\|Y^{1/2}v\|
                                          \le C\gamma\|v\| .
$$
写 $x_t=\|P_t^{1/2}Y u\|,\ y_t=\|P_t^{1/2}Tu\|$。按[弱角稿 (5)](resolvent.md#从弱界到强制方程的算子域)，
$$
       \|P_t^{1/2}f\|^2
            =x_t^2+\alpha^2 y_t^2+\alpha(1-\beta t)K[P_tu].
$$
对 (1) 取 $\epsilon=\gamma$ 和一列实现非负下极限的 $t\downarrow0$，要求 $\beta t<1$。用 $\|P_t^{1/2}L u\|\le x_t$ 及
$\alpha\gamma x_t g_t\le\gamma(x_t^2+\alpha^2g_t^2)/2$，得
$$
  (1-\gamma/2)x_t^2+\tfrac12\alpha^2 y_t^2
                 \le\|f\|^2+\alpha^2\|u\|^2+o(1).
$$
于是 $Y u,Tu$ 均有底空间代表，且
$$
             \|Y u\|^2
                   \le\|f\|^2+C\gamma\beta^2\|v\|^2 .
$$
这里和下一式的 $C$ 是绝对常数，$c_\gamma$ 只影响所需起始带。若改用不取正则极限的两条输入，对每个给定 $\alpha$ 先知型解在 $\operatorname{Dom}L$。确实可另取充分大的 $\omega$，使 $\alpha\|T(L+\omega)^{-1}\|<1$，从而 $L+\omega+\alpha T$ 将 $\operatorname{Dom}L$ 映满 $\mathcal N$。将原方程写成右侧 $f+(\omega-\beta)u$ 的该方程，用型解唯一性即可。$T$ 在 $L$ 的图中有界，由闭图定理，故 (2) 也在 $\operatorname{Dom} L$ 成立。上面取 $t=0$ 的平方估计同样有效。

由 $r=u-v$，有 $\|Yr\|^2=\|Yu\|^2-\|Yv\|^2-2\Re\langle Y^2 v,r\rangle$，且 $Yr=-\alpha Tu$。于是
$$
       \|r\|\le C\gamma\|v\|,\qquad
       \|Yr\|\le C\sqrt\gamma\,\beta\|v\|,\qquad
       \|Tu\|\le C\gamma^{-1/2}\sqrt\beta\,\|v\| .                  \tag{4}
$$
这一步使联络读数到半阶量级，但对跨带求和暂时留出少量正则。

## 在分数次图中拼接

取二幂 $\beta_0$ 足够大，$\beta_j=2^j\beta_0$，$j\ge0$。第零带为 $L<2\beta_0$，其余为 $[\beta_j,2\beta_j)$，投影记为 $E_j$。对 $v_j=E_jv$，以 $\beta_j$ 为参数按上节求 $u_j$，置 $r_j=u_j-v_j$，$U v=\sum_j u_j$。取图
$$
                \mathscr X=\operatorname{Dom}L^{2/3},\qquad
                \|v\|_*=\|(L+\beta_0)^{2/3}v\| .
$$
由 (4)，对第 $k$ 个输出带有
$$
     \|E_k r_j\|_*\le C\sqrt\gamma\,\|v_j\|_*
                \begin{cases}
                   2^{-2(j-k)/3},& k\le j,\\
                   2^{-(k-j)/3},& k>j .
                \end{cases}
$$
第一行用普通范数，第二行用 $\|L r_j\|$。由可和卷积核，$\|U-I\|_{\mathscr X\to\mathscr X}\le C'\sqrt\gamma$，常数与 $\gamma,\beta_0$ 无关。先选 $\gamma$ 使上界小于一，再选起始带。因此 $U$ 在 $\mathscr X$ 可逆。而
$$
       \sum_j\|T u_j\|
           \le C\gamma^{-1/2}\sum_j\beta_j^{-1/6}\|v_j\|_*
           \le C_\gamma'\|v\|_* .
$$
因 $U v$ 在 $\mathscr X$ 收敛，$T Uv$ 按型正是右侧所控制的向量和。用 $U^{-1}$ 得 (3)。这也使 (1) 在 $\operatorname{Dom}L$ 上直接给 (2)，且 $K[u]=2\Re\langle Lu,Tu\rangle$。上述图拼接对于任意固定的 $1/2<\theta<1$ 都可将 $2/3$ 换成 $\theta$，仅用到 $2/3$ 就能把下文的导数限制在二阶。

## 在有两次伸缩导数的波上取联络

写 $H=\mathsf M^2$，$P_+=\mathbf1_{\{\Lambda>0\}}$，$D_\lambda=\lambda\partial_\lambda$，$G_\lambda$ 为[高角稿](direction.md#乘积波的整体维里式)的整个内部伸缩反 Hermitian 生成元。在本节取单簇波或每一固定 $R$ 的同楔乘积波 $z$，要求
$$
      z,\ Hz,\ \kappa z,\ \kappa H z,\ G_\lambda^2 z
                              \quad\text{均在底空间}.               \tag{5}
$$
可带外部重数。每一固定 $R$ 的图范数在此处不必一致。则
$$
       P_+z\in L^2(d\lambda;\mathcal V),\qquad
              P_+T z\in L^2(d\lambda;\mathcal N).                 \tag{6}
$$
第一式正是[联络上盖稿的不带逆长度角图](../charge/decay.md#不带逆长度的角图)使用半阶代表之前的证明。具体对 $f=\lambda\chi_{\delta,S}$ 取质量型，得到 $\|\mathsf M(fz)\|^2\le\|Hz\|\,\|\kappa z\|+C\|z\|^2$。用该稿 (5) 控制 $\|\sqrt A\,\chi_{\delta,S} z\|$，由 (5) 的一阶内部伸缩域即可撤去窗。

为证第二式，对正长度用酉变换 $\mathcal F$，即在 $x=\log\lambda$ 中对 $e^{x/2}z(e^x)$ 作 Fourier 变换。写 $u=\mathcal F(P_+ z)(\xi)$，$f=\mathcal F(\kappa H z)(\xi)$。在任意紧正长度段，[联络型](../ward/connection.md)给质量平方微分式，先按分布将一阶联络项写成 $D_\lambda Tz$。因 $P_+z\in L^2(\mathcal V)$，该分布变换在 $\mathcal V^*$ 中有效，且 $G_\lambda^2 z$ 已存在。于是几乎处处有
$$
         (A+(2-2i\xi)T)u=f-(\xi^2+2i\xi-1)u
                                          \quad\text{于 }\mathcal V^* .
                                                                    \tag{7}
$$
对每个固定的复数 $\tau$，$A+\tau T$ 从型读出的算子域为 $\operatorname{Dom} L$。确实由 (3)，$\|T(L+\omega)^{-1}\|\le C(1+\omega)^{-1/3}$。取足够大的 $\omega$ 使 Neumann 级数可用，同时使 $L+\omega+\tau T$ 强制，后一点来自 $|T[v]|\le\|v\|\sqrt{A[v]}$。用上节同一右侧移位和解的唯一性即可。故 $u\in\operatorname{Dom}L$，且
$$
   \begin{aligned}
       \|Lu\|&\le C\big(\|f\|+(1+|\xi|)^3\|u\|\big),\\
       \|Tu\|&\le C\big(\|f\|+(1+|\xi|)^2\|u\|\big).
   \end{aligned}                                                     \tag{8}
$$
第一式在 (7) 用 $\|Tu\|\le C\|Lu\|^{2/3}\|u\|^{1/3}$ 及 Young 不等式吸收一半 $\|Lu\|$。同一插值代回得第二式。$u$ 的有界 $L$ 谱带投影可测，取极限给这里的各算子作用的可测性。(5) 恰使第二式可积于平方范数。反变换在 $L^2(\mathcal V^*)$ 中还原同一个 $Tz$，得 (6)。若有第三阶内部伸缩导数，第一式还直接给 $P_+z\in L^2(\operatorname{Dom} A)$。

## 光向导数的数目

令 $b$ 重新表示光向平移生成元。对[同楔测试](../charge/side.md#两簇对角值)的每枚 $X_j$ 先作两次 $\partial_b=[b,\cdot]$，取有限和
$$
      y_R=\sum_i (\partial_b^2 X_{1,i})
                   \tau_R(\partial_b^2 X_{2,i})\Omega,\qquad
                 z_R=b^3 y_R .
$$
紧中心支撑、尺度磨光及推进 Gaussian 均同原测试族。对单簇的 $b^2 X_j\Omega$，以及逐个 $R$ 的 $b^2 y_R$，(5) 都成立，固定平移导数后也成立。$\kappa H^j$ 用 $\|\kappa b\,w\|\le\|Qw\|$ 及各阶平移微分后的抛物线域。内部伸缩用[高角稿 (5)](direction.md#两份伸缩导数和角图)的
$G_\lambda=k\partial_k+1/2-iD_{\rm geom}$，$k\partial_k=-ikG/b$。两次导数至多用掉总 $b$ 的两次幂。单簇的各个图由原有的群光滑性给出，乘积的 $Q$ 域由[抛物线荷乘积式 (1)](../cluster/rate.md#抛物线荷的乘积式)给出。$G_\lambda z_R$ 还保留总 $b$ 的两次幂，故 (5) 同样适用。只看单个 $R$ 时 $z_R$ 还有 $G_\lambda^3$ 的域。

这就允许在[联络上盖稿 (7)–(10)](../charge/decay.md#检查零长度端)以 (6) 代替原来的联络图界。说明其中唯一要核对的型运算。对正内带窗 $g$，在 $\mathcal V$ 值测试上按分布计算有
$$
          H(gz)=gH z-g''z-2(g'/\lambda)(D_\lambda+T)z .
$$
右侧由 (6) 为底空间向量。对一般质量型测试先作带内局部化，再作小对数长度卷积，取得角型域测试并在质量图收敛，见所引 (7) 的证明。计算只需 $\mathcal V^*$ 中的 $Tz$ 与 (6) 的代表相同，不需一切角型向量都有底空间代表。随后取 $g=\lambda^2\chi_{\delta,S}$ 用支配收敛和 $H$ 的闭性，按原稿 (8)–(10) 得
$$
   [H,\kappa]z=-4P_+(G_\lambda+T)z,\qquad
            T_{\rm phys}z=P_+ T z-P_0G_\lambda z .
$$
外变量中的算子域仅需至少一份 $b$，现有两份。于是单簇 $\partial_b^2 X_j$ 作用于真空后，$T_{\rm phys}$ 及其对固定平移导数的作用均有真实底空间向量。由[同楔乘积 (2)](../charge/product.md#结论)在反对偶中的等式，右边已是底空间一致有界的向量。按 Leibniz 展开所有平移多项式，得
$$
         \|T_{\rm phys}z_R\|+\|P_+Tz_R\|\le C,\qquad
                        \|P_+T G_\lambda z_R\|\le C(1+R) .
$$
末项只用一次伸缩微分，至多产生一次 $R$。所余每项均还是上述每簇两次导数、总 $b$ 至少两次幂的波。

## 送回压力

此时[高角稿 (3)–(9)](direction.md)的各等式均适用。分部中 $D_\lambda(Tz_R)=T D_\lambda z_R$ 先在 $\mathcal V^*$ 中成立，由 (6) 用于 $z_R,G_\lambda z_R$ 得两边在内带有同一个底空间代表。实对角的斜性也只在这些波上使用。$z_R$ 的 $A$ 算子域由 (8) 或[高角稿 (6)](direction.md#两份伸缩导数和角图)给出。对 $\Lambda\sim R$ 的截断波
$w_R=(R/\Lambda)\chi(\Lambda/R)z_R$，有 $\|Lw_R\|=O_\chi(R^2)$ 且 $\|w_R\|+\|T w_R\|=O_\chi(1)$。按 (2) 及该稿的同样次序去极限，得到
$$
          \limsup_R\,8\mathcal P(y_R,b^7 y_R)
                   =\limsup_R\mathcal J(z_R,z_R)\le0 .
$$
因为 $z_R=b^3 y_R$，总次数是七。按[同楔单簇还原](../charge/side.md#从总光向导数取回单簇)用每簇两次 $\partial_b$ 和总 $b^7$ 得 $\mathcal P\le0,\ K\ge0$。再由[一侧交换子排除](sign.md)消去非零 $d$。

**适用边界。** 这里只需 (1) 在一份充分小的固定 $\gamma$ 下给出 (3)，随后可直接用全部 (2)。若仅知未正则的 (2)，且 $T$ 只在 $\operatorname{Dom}L$ 上取向量而无相对算子界的限制，[临界斜 Jacobi 模型](resolvent.md#常数二的边界)也满足 (2)，却不具 (3)。未用这种弱核假设替代 (1)。
