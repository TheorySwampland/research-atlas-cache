# 整份随机位置的二次运输

Lacia，ising-c4-07。采用[内部耗散 (1)–(3)](dissipation.md)、[内部质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)及各自的候选前提。在识别无穷远时，另取[整锥角能流 (1)](../metric/celestial.md#结论)、[天球测量 (1)、(5)](../metric/shape.md)的前提。仅在最后一节用单迹，前两时刻的比较无需整锥标准性或归一单迹。不取 $H$ 和 $\kappa$ 的联合谱。

## 结论

取内部单位波 $v\in\mathcal V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$。在 $v_t=e^{-it M^2/2}v$ 上按交换位置测量 $\mu$ 取得谱点 $\sigma$，它是质心零、二阶矩 $\Lambda^2$ 的实轴概率。写 $\sigma/t=(x\mapsto x/t)_*\sigma$。以 $\mathsf P_t$ 记随机变量 $\sigma/t$ 的律。在二阶矩有限的实轴概率空间 $\mathcal P_2$ 上用 $W_2$，在这些概率的律上用
$$
 \mathbb W_2^2(\mathsf P,\mathsf R)
        =\inf_{\omega}\int W_2^2(\sigma,\tau)\,d\omega(\sigma,\tau).
$$
$\omega$ 取以 $\mathsf P,\mathsf R$ 为边际的全部耦合。按[内部耗散稿](dissipation.md#结论)的 $D_v,e_v$，有
$$
   \boxed{\quad
        \mathbb W_2^2(\mathsf P_t,\mathsf P_T)
           \le (1/t-1/T)\int_t^T e_v(s)\,ds
           =(1/t-1/T)(D_v(t)-D_v(T))
                   \qquad (0<t<T).
        \quad}                                                       \tag{1}
$$
本式也可在逐条实际切线的正质量偶空间使用，只需内部质量型和位置测量。

若 $Ev=v$ 且 $v\in\operatorname{Dom}|Q|^{1/2}$，$Q=P+L$ 为内部模伸缩，记 $\mathsf P_\infty$ 为 $v$ 上的 $M\tau$ 的律，$\tau$ 为天球测量 $\eta$ 的谱点。这里 $M\tau$ 是把位置乘 $M$，天球和 $M$ 有联合谱。则
$$
   \boxed{\quad
       t^2\mathbb W_2^2(\mathsf P_t,\mathsf P_\infty)
           \ \le\ t\int_t^\infty e_v(s)\,ds
           =z_v(t)-t^2\|Mv\|^2+2t\langle v,Qv\rangle=o(t).
        \quad}                                                       \tag{2}
$$
左边的距离对应真实长度单位下的 $\sigma$ 和 $tM\tau$。特别这控制两次随机性的总量，若只对位置边际做比较，至多取得左边的一个下界。没有将不同正时刻的测量假定为强交换。

## 质量型给出速度

先对有限列表 $g_j$ 取实有界光滑函数，导数紧支。令
$F(\sigma)=\phi(\sigma(g_1),\ldots,\sigma(g_l))$，$\phi$ 在值域矩形邻域光滑。写
$$
       G_F(\sigma,x)=\sum_j\partial_j\phi\, g_j'(x),\qquad
       \Gamma_F(\sigma)=\sigma(G_F^2)-\sigma(G_F)^2 ,
$$
$\partial_j\phi$ 取在上述值点。在位置谱上 $F_t=F(\sigma/t)$。以 $H=M^2,\ Z_A=i[H,A]$ 记型，有
$$
 \begin{aligned}
     \tfrac12[F_t,[H,F_t]]
                    &= t^{-2}\Gamma_F(\sigma/t),\\
     \partial_t F_t+\tfrac12 Z_{F_t}
                    &=\tfrac12 e^{i\kappa/(2t)}
                                 Z_{F_t} e^{-i\kappa/(2t)} .
 \end{aligned}                                                       \tag{3}
$$
第一式来自[内部质量型 (1)](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)和双交换子的乘法法则。第二式对 $F(\sigma)=\sigma(g)$ 由[交叉型 (5)](../../20261211-ising-c4-02-entropy/review/internal.md#交叉型与共轭)取得，附加项为 $-t^{-1}\mu((x/t)g'(x/t))$。一阶交换子也是导子，故两式先对多项式成立。

说明推广和型域。对实多项式乘子 $A$，由双交换子为有界共同乘子，$e^{i\lambda A}$ 的质量型共轭恰为二次式，故
$$
       |Z_A(w,w)|\le 2\|Mw\|
             \left\langle w,\tfrac12[A,[H,A]]w\right\rangle^{1/2}.
                                                                    \tag{4}
$$
确实内部基本乘子保质量图，故有界多项式亦然，在图上可用指数级数，第三阶起交换子为零。由同一共轭二次式，
$$
        \|M e^{i\lambda A}w\|\le\|Mw\|+
             |\lambda|\|\tfrac12[A,[H,A]]\|^{1/2}\|w\| .
$$
对多变量 $\phi$ 在矩形外截断，改用实线性组合 $A=\sum\lambda_j\mu(g_j(\cdot/t))$，$e^{iA}$ 的质量图上盖随 $\lambda$ 至多一次。因光滑紧支函数的 Fourier 各阶矩绝对可积，两式由指数级数及 Fourier 积分传递，(4) 也延至 $A=F_t$。含 $\kappa$ 相位的一式在 $\mathcal V$ 上取，乘子保其图，因为与 $\Lambda$ 强交换。

于是
$$
 \boxed{\quad
     \left|\frac d{dt}\int F\,d\mathsf P_t\right|
       \le\frac{\sqrt{e_v(t)}}t
                     \left(\int\Gamma_F\,d\mathsf P_t\right)^{1/2}.
       \quad}                                                        \tag{5}
$$
确实求导后得 (3) 第二式在 $v_t$ 上的期望，再在 $e^{-i\kappa/(2t)}v_t$ 上用 (4)。左边的导数先对 $v\in\operatorname{Dom}H$ 取，只用 $F_t$ 和 $Z_{F_t}$ 的原始式。对一般 $v$ 在质量图用谱截断逼近，正紧时段的型上盖一致。去截断后若 $v\in\mathcal V$ 才用 (3) 的右边。若 $\phi$ 也显含时间，左边需减去显含时间这一项的期望后再取绝对值。

## 把分位函数做成有限列测试

一维 $W_2$ 是分位间的二次距离，见[形状支撑 (6)](shape.md#从凸函数到全部谱点)。下面构造光滑测试逼近分位坐标，并使整个梯度矩阵有共同上盖。

取光滑函数 $\theta_R$，在 $[-R,R]$ 等于恒等，导数紧支且 $0\le\theta_R'\le1$。以 $X\sim\sigma$，加一份独立的标准实 Gaussian $Z$，记 $\omega_\sigma$ 为 $\theta_R(X)+\epsilon Z$ 的律，$\epsilon>0$。分割 $0=r_0<\cdots<r_n=1$，记 $I_j=(r_{j-1},r_j)$，$\ell_j=|I_j|$。设
$$
     U_j(\sigma)=\ell_j^{-1/2}\int_{I_j}Q_{\omega_\sigma}(r)\,dr ,
                      \qquad U=(U_1,\ldots,U_n).
$$
对任一光滑 $\psi$，(5) 适用于 $F=\psi(U)$ 的积分形式，右侧可将 $\Gamma_F$ 换为 $|\nabla\psi(U)|^2$。具体如下。

写 $B_r=\int_r^1Q_{\omega_\sigma}(p)\,dp$。当 $0<r<1$，
$$
     B_r=\min_q\left((1-r)q+
           \int g_q(x)d\sigma(x)\right),\qquad
     g_q(x)=\mathbf E[(\theta_R(x)+\epsilon Z-q)_+].
$$
在 $q=Q_{\omega_\sigma}(r)$ 导数为零，代入即验。固定 $R,\epsilon$ 与分割，全部内分点的极小点在共同紧段，因 $\theta_R$ 有界。稍大的紧段上目标的二阶导数有共同正常数下盖，来自 Gaussian 密度。取该段内步长趋零的有限网，以
$-\delta\log\sum_q\exp(-((1-r)q+\sigma(g_q))/\delta)$
作光滑逼近，取 $\delta\downarrow0$ 且 $\delta\log(\#\text{网点})\to0$。值一致收敛。$G$ 是相应权下 $g_q'$ 的平均，任一固定小邻域外的权由严格凸性一致趋零，故梯度也一致收敛至
$$
      \theta_R'(x)\Pr(\theta_R(x)+\epsilon Z>Q_{\omega_\sigma}(r)).
$$
两端 $B_0=\sigma(\theta_R),\ B_1=0$ 直接使用。因 $U_j=(B_{r_{j-1}}-B_{r_j})/\sqrt{\ell_j}$，对任一 $c\in\mathbb R^n$ 有
$$
   \int\left|\sum_j c_j G_{U_j}(\sigma,x)\right|^2d\sigma(x)
     \ \le\ \sum_j \frac{|c_j|^2}{\ell_j}\Pr\big(
        F_{\omega_\sigma}(\theta_R(X)+\epsilon Z)\in I_j\big)
     =|c|^2 .
$$
这里 $F_{\omega_\sigma}$ 是分布函数，用条件 Jensen 和 $|\theta_R'|\le1$。取 $c=\nabla\psi(U)$，按一致逼近并用 (5) 的积分形式即得所称上盖。对固定紧时段光滑含时的 $\psi$ 亦然。

## 二次距离

改用时间 $a=-1/t$，在区间 $[a_0,a_1]=[-1/t,-1/T]$ 置 $L_0=a_1-a_0$，$s=-1/a$。令 $\rho_a$ 为 $U$ 在 $\mathsf P_s$ 下的律，支在一个固定紧球 $K\subset\mathbb R^n$。上面的积分形式对
$\partial_a\psi+\tfrac12|\nabla\psi|^2\le0$
给
$$
     \int\psi(a_1,\cdot)d\rho_{a_1}
       -\int\psi(a_0,\cdot)d\rho_{a_0}
                     \le\tfrac12\int_t^T e_v(s)\,ds ,
$$
因速度上盖变为 $s\sqrt{e_v(s)}$，且 $da=ds/s^2$。

给定连续 $u$ 于 $K$，先在 $K$ 的有限网上取各函数
$$
            u(p)+\frac{|x-p|^2}{2(a-a_0+\epsilon')}
$$
的光滑最小值，仍用前节的指数和。每个函数满足上述偏微分等式，指数和的梯度是凸平均，因而给出不等式。先去光滑、加密网点，再送 $\epsilon'\downarrow0$，得到
$$
   \int_K\min_{p\in K}\left(u(p)+\frac{|x-p|^2}{2L_0}\right)d\rho_{a_1}(x)
        -\int_K u\,d\rho_{a_0}
                     \le\tfrac12\int_t^T e_v(s)\,ds .
$$
左边上确界是两律欧氏二次运输代价除以 $2L_0$。可先把两份律量化到有限网点，有限线性规划对偶给出费用 $c(p,x)=|x-p|^2/(2L_0)$ 下的势 $u_i,v_j$，满足 $v_j-u_i\le c(p_i,x_j)$。可将 $u_i$ 减到 $\max_j(v_j-c(p_i,x_j))$ 再把 $v_j$ 增到 $\min_i(u_i+c(p_i,x_j))$，目标不降。延拓 $u(p)=\max_j(v_j-c(p,x_j))$ 保持原值及对偶最优值，两势的 Lipschitz 上盖只依赖 $K,L_0$。两边的网格误差都趋零，代价一侧可在每格内按原条件概率独立提升离散耦合。由此
$$
        W_2^2(\rho_{a_0},\rho_{a_1})
                   \le(1/t-1/T)\int_t^T e_v(s)\,ds .               \tag{6}
$$

将 $U$ 嵌入 $L^2(0,1)$，第 $j$ 个单位向量对应 $\mathbf1_{I_j}/\sqrt{\ell_j}$。它的像就是平滑后分位的分段平均。取 $R\to\infty,\ \epsilon\downarrow0$，分割的最大步长趋零，则对任一 $\sigma$ 该像趋于原分位 $Q_\sigma$，因为对公共 $X$ 的截断加噪有二次收敛，分段平均是二次收缩且在连续函数上逼近恒等。平方误差由 $C(1+\sigma(x^2))$ 支配。在两端的律上以原随机谱点为共同输入，得 $U$ 像与原分位的二次运输距离都趋零。用三角不等式及分位等距性，(6) 即给出 (1)。

## 识别无穷远的谱点

在 (2) 的条件下，[耗散 (3)](dissipation.md#结论)给出 $\int_t^\infty e_v<\infty$。由 (5) 每份有限列光滑测试的期望有普通极限，尾差由常数乘 $\sqrt{\int_t^\infty e_v(s)ds/t}$ 上盖。下面只须确定这些极限。

在[角测量 (5)](../metric/shape.md#在物理表示中作有界测量)中取任一正紧 $b$ 带并在波 $v$ 上用。得到
$$
      e^{iN H/(2b)}\mu(e^{iqx/N})e^{-iN H/(2b)}v
                            \ \longrightarrow\
                        \eta(e^{iq(M/b)y})v
$$
于 $b$ 的直积分二次范数。可把 $q$ 换成 $b q$，先用简单函数，再以
$N^{-1}\|\Lambda v_{N/b}\|\le N^{-1}\|\Lambda v\|+m_v/b$
和 $M/b$ 的相应上盖一致逼近。对有限乘积则先对固定简单频率取强收敛，极限各态在标准部分，故可逐因子传递。再作变动频率的逼近，同一端的测量互相交换，误差只需在原波上估计。

对 $b$ 作固定概率平均，取 $s=N/b$，源端读数就是 $\int\prod_j\sigma(e^{iq_j\cdot})\,d\mathsf P_s(\sigma)$。光滑紧支函数用 Fourier 积分，导数紧支的有界函数先截远尾，误差由两端位置二阶矩总量一致有界控制，见[长度上盖 (1)](dissipation.md#结论)。有限列表上的外函数 $\phi$ 用多项式一致逼近。上述普通极限与其 $b$ 平均极限相同，因此每份有限列测试极限都是 $\mathsf P_\infty$ 的对应值。

对固定的 $R,\epsilon$ 及分割，由上一节的有限网逼近，$U$ 的律也就在固定紧球内弱收敛，故二次运输收敛。后一点可直接用边界对极限律为零的细分格，匹配格内共同质量，余量趋零。于是先在 (6) 送 $T\to\infty$，再把 $U$ 的两端换为完整分位。用[耗散极限 (3)](dissipation.md#结论)即得 (2)。

## 单迹的对数宽度

在伸缩不变概率上，取 $0<K_*<\infty$。任一 $v=J_\ell f/\sqrt A$，$f\in C_c^\infty(0,\infty)$，$\|f\|_2=1$，由[整锥谱律](../orbit/entropy.md#一条有界向量条带)可用 (2)，且 $\langle v,Qv\rangle=\langle f,P f\rangle+64K_*$。若另有[类时双迹反交换给出的频率式](../nulljump/reverse.md#一次上盖)，则
$$
   \boxed{\quad
        t^2\mathbb W_2^2(\mathsf P_t,\mathsf P_\infty)
            \le \frac{384 K_*}{\pi}\|f/M\|_2^2\log t+O_f(1)
                                      \qquad(t\ge2).
        \quad}                                                       \tag{7}
$$
证明如下。记 $F_t(M)=e^{-itM^2/2} f(M)/M$。按[单迹的损失 (1)](../orbit/deficit.md#结论)，
$$
  z_v(t)-t^2\|Mv\|^2+2t\langle v,Qv\rangle
    = \|f'\|_2^2+2\|f/M\|_2^2+128tK_*
                         -\langle F_t,\mathcal D(P)F_t\rangle/A .
$$
此处 $P$ 仍在 $dM$ 坐标，$f'$ 指质量微分。使用
$$
   \mathcal D(\xi)/A
      =128K_*|\xi|-\frac{384K_*}{\pi}\log(2+|\xi|)+O(1).
$$
在 $F_t$ 上有
$\langle |P|\rangle\ge-\langle P\rangle=t-\langle f/M,P(f/M)\rangle$，
且 $\|PF_t\|\le C_f(1+t)$。由 Jensen，
$\langle\log(2+|P|)\rangle\le\|f/M\|_2^2\log t+O_f(1)$。
代入 (2) 得 (7)。没有假设 $L$ 在单迹标签上有有限二阶谱矩。更一般地，无穷测度上若有同样的归一单迹谱律和频率式，则直接使用同一推导。

本页的耦合是给定波的测量律之间的存在性结论，没有宣称两份测量作为算子的一致逼近。尤其[固定两位置压力](../../20261211-ising-c4-08-even-spectrum/pencil/fixed.md)中的波可以随横距变化，且不要求来自一枚单迹波的质量演化。仅凭 (7) 尚不能代入该上确界。
