# 单磁实核的横向分环与两楔误差

本端 ising-07，Lacia。任一实际切线 $X$、$K_X(1)=1$、$g(r)=\sqrt{K_X(r)}$。采用 t16x [单磁实核 (1)–(6)](../../20261211-ising-kac-fold/mirror/real.md)、[换回二阶项 (1)–(7)](../../20261211-ising-kac-fold/mirror/trade.md)、t16w [相反调制 (1)–(9)](../../20261211-conformal-locality/light/beat.md)、[高法向间隙 (1)](../../20261211-conformal-locality/light/gap.md)、[双楔代表 (4)–(6)](../../20261211-conformal-locality/shellflux/twin.md)和 02 [双代表 (12)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)的单切线用法。均保留同题候选前提。

## 结论

取 $R\ge2$，$F(z)=\int\chi(d)/(d+z)\,dd$，$\chi$ 实光滑紧支于正轴，$f,h$ 为固定实光滑紧支横窗和纵窗。写 $\epsilon=R^{-2}$，沿用实核的 $T^\sigma_{R,F}$，$\sigma=\pm1$。在单磁真空波的 $db\,dk/b$ 规范下，记
$$
         z_R^{(2)}(b,Y)=ib\widehat h_+(b) f(Y)
                              \frac{R^2}2\Lambda^2 J[F(N^2/R^2)] .
$$
固定 $v_-<\inf\operatorname{supp}h$、$v_+>\sup\operatorname{supp}h$。两侧分别取紧局域、Poincaré 光滑的有界算子 $C_{\pm,*}$，支在 $u<0,v>v_+$ 及 $u>0,v<v_-$。令 $C_\pm$ 分别为它们绕各自 $(0,v_\pm)$ 的纵向推进 Gaussian 卷积，宽度任取固定正数。允许复线性组合。给定 $\eta>0$，若 $h$ 消去足够高的固定有限个矩，则
$$
 \boxed{\quad
   \big|\langle z_R^{(2)},C_+^* C_-\Omega\rangle
               -\langle C_-^* C_+\Omega,z_R^{(2)}\rangle\big|
              \le C_\eta R^{-2/3+\eta} g(1/R).
       \quad}                                                       \tag{1}
$$
上盖常数可以依赖两枚测试、宽度及其它固定窗。没有先把 Gaussian 宽度送到零。倘若有一列大 $R$ 上 $g(1/R)\le C R^{2/3-c}$，某个 $c>0$，就在该列得到严格幂消去。现有滑动上幂 $\beta<3/4$ 尚不给此条件。

本页的关键是只在内圈用调制的半阶间隙。外圈不先用真空两阶矩近似。直接将高类空转移的两侧差与另一枚光向荷作局部交换，远端花费按每一横档单独计算。

## 二阶剖面

令 $\chi_0(x)$ 为实光滑紧支窗，在 $\operatorname{supp}f$ 的邻域为一。写
$$
      q(x,y)=\chi_0(x)(x-y)^2,\qquad
      q(x,y)f(y)=\sum_l q_l(x) f_l(y)
$$
先按三项展开。对于任意有同样记号的核，定义
$$
   B_R^\sigma(q)=\tfrac{iR^2}2\sum_l
                 [H_{q_l},T^\sigma_{R,F}(f_l,h)],
       \qquad
   D_R^\sigma=B_R^\sigma(q)- T^\sigma_{R,F'}(f,h').
$$
符号可由 t16x 实核 (2) 校验。具体地，
$$
    \sum_l q_l f_l=0,\qquad
    \sum_l q'_l f'_l=-2f,\qquad \sum_l q_l'' f_l=2f .
$$
故将实核 (2) 在三项上加总，得到 $B_R^\sigma(q)-2 T^\sigma_{R,F'}(f,h')$。实核 (3) 的真空波主项为 $ib\widehat h_+ f (R^2\Lambda^2 j_R/2+J[F'(N^2/R^2)])$，其中 $j_R=J[F(N^2/R^2)]$。加回一份 $T^\sigma_{R,F'}(f,h')$ 正好消去后项，因 $\widehat{h'}_+=-ib\widehat h_+$。于是
$$
            D_R^+\Omega=D_R^-\Omega
                    =z_R^{(2)}+O_\eta(R^{-2/3+\eta}g(1/R)).
                                                                    \tag{2}
$$
核对真空误差。对 $K=1$，t16x [换回二阶项 (6)–(7)](../../20261211-ising-kac-fold/mirror/trade.md#换回二次项)给
$$
     \left\|R^2\int x^2\min(1,x^2)\,\mu(dx)\,j_R\right\|
              \le C_\eta R^{-1/4+\eta} R^{-1/2}g(1/R).
$$
在每个 $f_l$ 的支撑上，$q_l$ 为严格二次以下多项式，故去掉 $q_l(Y)$ 和 $q_l''(Y)\Lambda^2/2$ 后，逐 $Y$ 的余项均用此界。其它 Taylor 项按实核稿 (4) 后的横窗展开，只花 $O(R^{-2}R^{-1/2}g(1/R))$，足以给 (2)。对 $\chi$ 的一般正紧支，只改固定常数。实核稿 (5) 的外楔对易分别用于 $D_R^\pm$，故只须估
$$
     \left|\langle C_+\Omega,(D_R^+-D_R^-)C_-\Omega\rangle\right| .
$$
两端推进保留各自的 $v$ 余量下界 $v_\pm$，推进 Gaussian 以任意固定阶平移图绝对积分。对 $T_{R,F'}^\sigma(f,h')$ 的两侧差，原能量带小于 $cR$ 时精确为零，其余按固定能量图和任意高阶输入快降即可。

## 负转移的尺度

以 $\mathcal T_R(f_1)$ 表 $T^+_{R,F}(f_1,h)-T^-_{R,F}(f_1,h)$。对任意固定 $\sigma_0>0$，$n$ 充分大，$h$ 前 $n$ 个矩为零时，有
$$
    \|\mathcal T_R(f_1)\psi\|
       \le C R^{-1+\sigma_0}g(1/R)\|f_1\|_2\|E^m\psi\| ,
                  \qquad E=1+a+b .                                  \tag{3}
$$
这里 $f_1$ 支于固定有界区间，可复，适用于伴随。为核对横窗只付二次范数，在[调制稿 (8)](../../20261211-conformal-locality/light/beat.md#高类空转移的向量上盖)将 $e^{-iK r x}f(rx)$ 换为 $f_1(rx)$。小能带 $E\le L\le cR$、正法向转移 $\alpha$ 和负纵频转移 $\gamma$ 的每个 $-\gamma\asymp G$ 段上，$r=\sqrt G/R$。在该稿的缩放后，输入横动量支在宽 $C r L$ 的区间。故其探测器上盖还给
$$
       \sup_x\|B(x)\psi\|^2
                 \le C r L(1+L+G^{-1})^{m_0}\|\psi\|^2 .
$$
这是对 $B(0)e^{ik'x}\psi$ 用 Fourier 支撑及同稿的整轴二次上盖，如[严格负转移 (6)](../../20261211-conformal-locality/marginal/negative.md#横向只付二次范数)。近区 $|x-x'|\le r^{-\lambda}$ 使用此上盖与 Young，远区用伴随消灭和交换子快降，均支付 $r^{-1}\|f_1\|_2^2$ 乘相应的卷积核一次范数。故原段代价至多 $C G^n(1+L+G^{-1})^m r^{1-\lambda/2}g(r)\|f_1\|_2$。保留 $g(1/R)$ 按滑动幂求和。$\alpha<0$ 部分仅需 $\|f_1\|_1$，大 $L$ 带用实核矩形图上盖及 $h$ 快降。若需该带普通输出范数，可先按 $a\le L$ 分界，在 $a\gg L$ 上用转移窗支撑及 $\widehat h_+(\gamma)=O(|\gamma|^n)$，见下段的时空窗上盖。由此有 (3)。

另记两侧差在 $u,v$ 的物理窗为
$$
                R^2 P(R^2 u,v).
$$
$P$ 的 Fourier 变换为 $2\pi i\,\operatorname{sgn}(\alpha)\chi(-2\alpha\gamma)\widehat h_+(\gamma)$，常数按实核 (1)。可预先给定任意有限个 Schwartz 半范数，随后取 $n$ 大到使其全部有限。确实在 $|\alpha|\gg1$ 上 $|\gamma|\asymp1/|\alpha|$，有限阶导数的损失由消矩支付。另一端由 $\widehat h_+$ 快降给出。因此空间截断在 $|u|\le R^{-2+\sigma_0}, |v|\le R^{\sigma_0}$ 时，余尾可在指定的固定阶窗半范数下作到任意预定逆幂小。能量图所需的阶数先固定。对 $f_1$ 的横向费用可以只用一次范数，因两端 $a,b$ 块直接用磁点型，带隙由 $u,v$ 分部支付。特别这里对横向振荡不额外付导数。

## 内圈

令 $r_0=R^{-2/3}$。取紧支光滑窗 $\varphi$，在原点邻域为一。内圈核取 $q(x,y)\varphi((x-y)/r_0)$。因 $\chi_0$ 在固定邻域恒一，$R$ 足够大时可写为
$$
   r_0^2\, U((x-y)/r_0),\qquad U(s)=s^2\varphi(s).
$$
对 $U$ 用 Fourier 展开，一端为 $e^{iKx}$，另一端为 $e^{-iKy}f(y)$，$K$ 是 Fourier 参数除以 $r_0$。按 t16w [法向间隙 (1)](../../20261211-conformal-locality/light/gap.md)的证明，在 $E\le L\le cR$ 的两原槽上，$\mathcal T_R$ 的输出只需保留
$$
                      b\le L,\qquad a\ge c'R^2/L .
$$
所以光向荷的高能部分至多花 $C(1+L)^m(1+|K|)/R$。这里用的只是半阶图估计，它对全部 $K$ 有效。结合 (3)，对 $K$ 作绝对积分，$R^2$ 乘内圈的配对至多为
$$
      C R^{\sigma_0}g(1/R)\, r_0 .                                 \tag{4}
$$
原槽 $L>cR$ 时按 $b$ 图粗界和 (3) 逐段用任意高图吸收，固定测试已具这些图。内圈的 Fourier 展开直接施于两侧差，无需对单侧的带调制解改变 $F$。

## 每个外圈的局部交换

把剩余部分按 $|x-y|\asymp d$ 二幂分解，$r_0\lesssim d\lesssim1$，末带的常数依两个固定支撑而定。以 $d$ 的小固定倍作格长，在两个坐标上分别切格。每带有 $O(d^{-1})$ 对格，每对格相距至少 $c_1d$。对格中核在两单位坐标上作 Fourier 展开，再乘各自稍大的固定形状截断。得到张量 $g_d(x)f_d(y)$，满足
$$
            \|g_d\|_2\le C d^{5/2},\qquad
            \|g_d\|_\infty\le C d^2,\qquad
            \|f_d\|_2\le C d^{1/2}.
$$
每个固定阶导数只多付 $d^{-1}$ 和 Fourier 指标的固定幂。各系数按任意固定指标幂加权后绝对可和，且带内一致。复窗取实虚两份。

取 $\sigma_0>0$ 小于 $1/8$，令
$$
       \delta=R^{-2-\sigma_0},\qquad L_d=c_2 R^{2-\sigma_0} d^2
$$
其中 $c_2>0$ 充分小。把 $H_{g_d}$ 换成法向平均
$$
   F_\delta=\int \lambda_\delta(u)e^{iua}H_{g_d}e^{-iua}\,du .
$$
$\lambda$ 是固定 Gevrey 阶 $1<\sigma<2$ 的紧支光滑实窗，积分一，前 $N$ 个正次矩消失。$N$ 以后取到足够大。此替换在与 $\mathcal T_R$ 的交换子配对中可作到任何预设逆幂精度。确实把 $a$ 微分作用在原光滑槽，另一侧则对 $\mathcal T_R(f_d)$ 的输出作 $a$ 微分。每次微分至多付 $R^2$，其余所需图的幂固定。具体把 $a^k\mathcal T_R$ 写为输入的 $a^{k-l}$ 与 $u$ 窗的 $l$ 阶导数的和。上一节的 $P$ 在所需有限阶有界，所需输出块的磁点上盖只多付固定次幂 $R^{m_1}$，可使 $m_1$ 不依赖于 $k$。$H_{g_d}$ 只用 $\|g_d\|_\infty b$。因此以 Taylor 余项换回的代价至多 $C_N R^{m_1}(\delta R^2)^{N+1}$，先定 $N$ 再取 $h$ 的消矩数。

令 $F^{\rm loc}$ 为相应应力的紧纵窗积分，即密度
$$
          \lambda_\delta(u)\omega(v/L_d)g_d(x)T_{vv}(u,v,x)
$$
的积分，$\omega$ 支在 $[-2,2]$ 且在 $[-1,1]$ 为一。由上一节的物理窗截断，$\mathcal T_R(f_d)$ 可限于 $|u|\le R^{-2+\sigma_0}, |v|\le R^{\sigma_0}$，截断误差小于任意预设逆幂。两个流此时严格类空，因为
$$
       2(\delta+R^{-2+\sigma_0})(2 L_d+R^{\sigma_0})
               \le C c_2 d^2+C R^{-2+2\sigma_0}<c_1^2 d^2 .
$$
因此 $F^{\rm loc}$ 和 $\mathcal T_R(f_d)$ 在两光滑槽上交换至任意预设逆幂误差。只需在此步使用应力与磁场的有限阶能量图，光滑截断先于实局域交换。$F^{\rm loc}$ 的各固定阶费用只按 $R$ 和 Fourier 指标的固定幂增长，已可令 $h$ 的消矩数足够大。

## 两份纵向尾

写 $u_\pm=C_\pm\Omega$。按[双代表 (12)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)分别对两侧使用。每个 $u_\pm$ 在它自己的顶点 $(0,v_\pm)$ 作扩楔近似 $u_{\pm,\delta}$，在任意固定平移图中代价 $O(\delta)$。因此
$$
   \|(F_\delta-F^{\rm loc})u_{\pm,\delta}\|
           \le C\big(\|j_+\|+\|j_-\|\big)+O_A(R^{-A}),              \tag{5}
$$
其中 $j_\pm$ 是同一法窗的纵向尾真空波。扩楔替代须在整个交换子的两槽同时进行，在换成 $F^{\rm loc}$ 以前就完成。由 (3) 和 $\|F_\delta w\|\le Cd^2\|b w\|$，其代价在乘 $R^2$ 后至多 $C R^2\delta d^2 d^{1/2} R^{-1+\sigma_0}g(1/R)$。局部交换在新两槽上仍然有效，因为所有所需图有共同界。

核对 (5) 的依赖。Tomita 图恢复只对 $F_\delta$ 的全流作，法窗固定尺度变换，单位横窗缩至 $d$ 后关于推进参数的导数不作用在横窗上，有限阶平移图费用只增固定幂。这保留 (12) 的任意逆幂精度。在 (13a) 的局部交换，分正负片的阶跃在 $v=v_\pm$ 附近，$L_d\gg1$ 保证在过渡段上 $\omega(v/L_d)=1$。所以两份纵向尾仍是 $\mathbf1_{\{\pm v>0\}}(1-\omega(v/L_d))$，与选择哪个固定顶点无关。$L_d$ 只要求趋于无穷且有多项式上盖，保持每个紧流的多项式费用即可。两侧紧局域测试无需翻号偶，实应力全流作用与双代表的估计也用于奇槽。非自伴测试先拆实虚。

对尾波在 $b>0$ 使用 $T_{vv}$ 的 $b^2$ 偏振因子和纵窗导数的快降，有
$$
 \begin{split}
    \|j_\pm\|^2
        &\le C_n\int b^2(1+L_d b)^{-n}|\widehat g_d(k)|^2
                         (1+\delta a)^{-n}
                                  \,\frac{db}b\,dk\,d\rho_T(M)\\
        &\le C\,\delta^{-1/2} L_d^{-5/2}\|g_d\|_2^2 ,
 \end{split}
$$
因为 $a=(M^2+k^2)/(2b)$，$\rho_T([0,A])\le C A$，质量积分可用 $C\sqrt{b/\delta}$。于是 $\|j_\pm\|\le C R^{-2+3\sigma_0/2}$，横宽 $d$ 全消。只对尾波取普通范数。由 (3) 和 (5)，每对格乘 $R^2$ 后的费用至多
$$
            C R^{-1+5\sigma_0/2}g(1/R)\,d^{1/2}.
$$
对每档的 $O(1/d)$ 份格及全部外档求和，得到
$$
           C R^{-1+5\sigma_0/2}g(1/R)\,r_0^{-1/2}.                \tag{6}
$$
前述所有需要预设逆幂精度的项只须覆盖两格求和与 $R^2$，先固定 $\sigma_0$，再定 $N$ 及 $h$ 的矩数即可。取 $5\sigma_0/2<\eta$，(4)、(6) 共同给 (1)。

**限制**　内圈的半阶费用与外圈的横档数仍有相反代价。这里改善了实核比较所需的磁幂门槛，仍未取得全体实际切线上的两侧差消失，也没有把这类虚部条件直接提升为实算子局域性。
