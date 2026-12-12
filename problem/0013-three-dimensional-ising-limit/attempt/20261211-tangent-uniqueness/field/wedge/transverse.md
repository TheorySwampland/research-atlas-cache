# 只取有限余项的一根横向动量步长

沿用[换面窄条 (1)–(6)](aperture.md)及全部候选前提，特别是 $\beta<3/4$、02 的小幂回归测度 $\pi$。另用 05 [有限余项 (1)–(5)](../../../20261211-ising-c4-05/evolution/defect.md)、[链式法则](../../../20261211-ising-c4-05/energy/chain.md)、[标量稿 (7)](../../../20261211-ising-c4-05/evolution/scalar.md#两种仿射通量)、06 [仿射转动 (1)–(2)](../../../20261211-c4-06-exterior-response/posterior/rotation.md)以及下述标记输入。只在本页用 $A$ 表真面正能量，$\nabla$ 表物理梯度，以便和 05 的向量乘子 $D_X(p)$ 区分。内积式按双线性延拓。

## 门槛

令 $e_1,e_2$ 是平面内任意固定正交单位向量。各条切线须在**同一**单点能量空间内作差。置
$$
 \omega(r)^2=\frac1{2r}\int_{-r}^r\int
         \|D_X(e_2+u e_1)-D_X(e_2)\|^2\,d\pi(X)\,du .
$$
若 C 失败，则每个 $\nu>2\beta-1/2$ 均有
$$
 \boxed{\qquad
                 \lim_{r\downarrow0}r^{-\nu}\omega(r)=\infty .
 \qquad}                                                            \tag{1}
$$
所以只须给出某个上述 $\nu$ 的 $O(r^\nu)$ 上盖，且只在一列 $r\downarrow0$ 上成立，即足以推出 C。仍**未证明此上盖**。动量改变的角度为 $O(r)$，模长只变 $O(r^2)$。本页不假设逆质量迹换面可微，也不要求 $\mathcal D_X$ 的全局位置一次矩。

由有限余项稿的换元，在两个向量同时乘 $\lambda>0$ 时，上述平方差对 $\pi$ 的积分乘 $\lambda$，同时转动则不变。另有 $\int\|D_X(p)\|^2d\pi\le C|p|$。该稿证明只用尺度不变性、迹归一与 $\int b_X^{a/2}d\pi<\infty$ 对某个 $0<a<1$，02 选择满足。逐切线有 $\|D_X(p)\|\le C\sqrt{|p|}$。

## 仿射转动只留下一个梯度

固定正高度余量的两份真实磁预测 $u,v$，分别来自过去和未来。用[两磁点稿 (1)](magnetic.md)中的 $b_g$。对面权 $g$ 写
$$
  \widehat{\mathcal D_X g}(p)=\widehat g(p)D_X(-p),\qquad
  J_g(w)=\mathcal D_X(x_1g)(w)-w_1\mathcal D_X g(w).
$$
$w$ 是能量的位置，$x$ 是窗自变量。把物理梯度按 05 标量稿送到同一个位置截面空间，或者将下式当成对物理梯度表的配对。则
$$
 \boxed{\qquad
   b_g=\langle J_g,u\nabla v-v\nabla u\rangle
                  = 2\langle J_g,u\nabla v\rangle .
 \qquad}                                                            \tag{2}
$$
这里的非紧位置权可以随梯度一侧带入。若单点能量的截面只等距嵌入物理梯度空间，式中取该等距嵌入。Cauchy 上盖仍用原来的截面范数。

确实，反射过去的槽后，转动导数分别为 $K_1u,-K_1v$，$K_1=L_{w_1}$，$A=L_1$。先用 $q_h(g)=e^{-hA}\ell(g)$ 代逆质量迹。由 05 标量稿 (7) 相减，得到第一式中用
$\nabla q_h(x_1g)-w_1\nabla q_h(g)$ 的表示。有限余项稿 (2) 的两份 $w_1 g Q_h$ 正好相消，$O(\sqrt h)$ 误差配有一次位置权的梯度可去掉。对有正余量的点磁预测，所需范数由 05 [平方标定 (8)](../../../20261211-ising-c4-05/energy/square.md#远尾及非退化)及有界磁点壳给出。

为得到第二式，用同一份差与 $\nabla(uv)$ 配对。此时
$$
 \langle\nabla q_h(x_1g)-w_1\nabla q_h(g),\nabla(uv)\rangle
      =\langle A q_h(x_1g)-K_1q_h(g),uv\rangle
      =-h\langle\partial_1 q_h(g),uv\rangle\longrightarrow0 .
$$
末步是 06 仿射转动 (2)。中间换槽可先将 $q_h$ 换成该式证明中的正高度应力插入及其质量多项式。它们有分离的有界壳，带位置权的梯度平方可积。故对 $uv$ 从预测域按型范数逼近即可。再取多项式极限，左边把位置权放到 $\nabla(uv)$ 上，右边取 $A$ 图和同一刚体公式的强极限。用乘积法则即得 (2)。这里保留了因子二，以便只估计未来槽的梯度。

## 同时移动两片

取换面窄条稿中固定的三矩形、窗 $g_R,P_R,f_R$ 和有限正测度集 $E$。只取斜转法线 $n_\theta=n\cos\theta+e_1\sin\theta$，$0\le\theta\le H=R^{-1+\delta}$，$\delta>0$ 待取很小。先在原时间上用宽度 $\epsilon<1/(10R)$ 的光滑正概率窗磨平 $P_R$ 的两枚磁点，称 $P_{R,\epsilon}$。固定 $R$ 时它在二次范数趋于 $P_R$，可先对 $a(y,z)b(R(z_2-y_2))$ 用平滑张量级数和面迹增量。这里无需在 $\epsilon$ 上统一 (2) 的点高度余量。

把所有测试换到倾斜坐标，令 $s$ 是倾斜时间，$x$ 是倾斜横坐标。写 $c=\cos\theta,\ d=\sin\theta$ 和
$$
     g_{\theta,s}(x)=R\psi(R(cs-dx_1))\,
                     \chi(ds+cx_1,x_2)e^{iRx_2}.
$$
$s$ 的支撑长至多 $C H$。在这整个时间段内，左磁片已经完全在过去，因为在原坐标中 $y_1<x_1$ 且原时间差至少 $9/(10R)$。右磁片可能正在跨面。

先取 $P_{R,\epsilon}=\sum_j a_j X(h_j)X(k_j)$ 为有限张量和，左窗为 $h_j$，右窗为 $k_j$。在时间 $s$，令 $u_{j,s}$ 是左窗的预测，$v^\lambda_{j,s}$ 是右窗在 $s$ 之后留空档 $\lambda$ 那一部分的预测，按[单面稿 (8)](current.md#先不求普通向量导数)平滑切开。置
$$
                     V^\lambda_s=\sum_j a_j u_{j,s}\nabla v^\lambda_{j,s}.
$$
由两磁点稿 (3) 及 (2)，对固定 $\theta$ 有
$$
 \begin{aligned}
   \frac d{d\theta} E_X[Q_{X,n_\theta}(f_R)P_{R,\epsilon}]
             &=2\lim_{\lambda\downarrow0}
                   \int\langle J_{g_{\theta,s}},V^\lambda_s\rangle\,ds,\\
   \limsup_{\lambda\downarrow0}
            \int_{\operatorname{supp}_s g_{\theta,s}}
                      \|V^\lambda_s\|^2 ds
             &\le \tfrac12\|P_{R,\epsilon}\|_2^2 .
 \end{aligned}                                                       \tag{3}
$$
第一行在原体窗均光滑时作普通标量微分。单面稿的分离切分允许一般联合光滑窗，由固定盒中的快降级数即可。左窗在空档外，仅有图示一个方向的交叉项。

第二行按单面稿 (9) 的时间增量计算。具体地，将 $u_{j,s}$ 换回原来的过去变量只增加平方，因为给出当前面及以后的整段，过去的预测仍为 $u_{j,s}$。令 $w_{ij,s}$ 为 $\overline{X(h_i)}X(h_j)$ 在面的预测，则两倍平方至多
$$
 \sum_{ij}\bar a_i a_j E_X\left[
   -(Aw_{ij,s})\bar v_{i,s}^\lambda v_{j,s}^\lambda+
        w_{ij,s}\left(\overline{Av_{i,s}^\lambda}v_{j,s}^\lambda+
                       \bar v_{i,s}^\lambda Av_{j,s}^\lambda\right)\right].
$$
去空档后，$w'_{ij,s}=-Aw_{ij,s}$，$v'_{j,s}=Av_{j,s}-\xi_s(k_j(s,\cdot))$，其中 $k_j$ 已用倾斜坐标。故此上盖至多是
$$
              \frac d{ds}\left\|E_X[P_{R,\epsilon}\mid
                                         \text{时间 }s\text{ 以前}]\right\|_2^2 .
$$
核对边值时，在给定过去的期望中还要加上 $X(k_j\mathbf1_{t<s})$。其导数正好抵消 $v'_{j,s}$ 的锐面项。也可直接用预测鞅的增量平方，详见下一段。

具体地，取小步长 $\tau$，在 $s+\tau$ 的预测与在 $s$ 的预测相减，得到左窗原变量乘
$$
          v_{j,s}(\xi_{s+\tau})-v_{j,s}(\xi_s)+O_{L^4}(\tau).
$$
差额由新纳入的窄层和 $v_{j,s+\tau}-v_{j,s}$ 给出，锐面四次矩及固定光滑时间窗的一次导数给所示上盖。在有共同过去余量的这段时间上，鞅增量平方积分至多 $\tau\|P_{R,\epsilon}\|_2^2$。故除以 $\tau$ 后该差额不改变积分极限，使用 Cauchy 即可。把主项增量按半群展开后恰得上面的去空档上盖。对有限窗，去空档、半群增量极限的换序按单面稿 (7) 前的能量图收敛和锐面高矩界，$w_{ij,s}$ 因有固定余量而一致有界。于是得 (3)。这也说明为何只保留 $u\nabla v$，不能把已在过去的第二枚磁读数漏出鞅。

对原始的非张量核，固定 $R,\epsilon$ 时以支撑在原先略增矩形的光滑张量级数逼近。所用的一次时间和空间微分、固定高矩、给定空档后的梯度范数都由有限阶测试半范数支付，故上述计算亦对该核成立。也可以固定 $R$ 先取有限和，使后文所用的核绝对上盖多出 $O(R^{-10})$，最后取极限。

## 远区只用无权余项

取充分大的固定 $B$，远区为 $|w|>B$。对任意小 $\eta>0$，有
$$
 \boxed{\qquad
     \|\mathbf1_{|w|>B}(1+|w|)V_s^\lambda\|
          \le C_\eta R^{\beta-3/2} H^{3/2-\beta-\eta}.
 \qquad}                                                            \tag{4}
$$
以下给出在 $\lambda,\epsilon$ 上一致的证明，范数是物理梯度空间的二次范数。固定右磁点 $z$ 及其原时间后，左侧整份窗的预测 $U_z$ 在任意固定 $L^p$ 中有
$$
                           \|U_z\|_p\le C_p R^{\beta-3/2}.
$$
事实上，取绝对值后的左窗支在宽 $O(R^{-1})$ 的长条上，权的上确界有界，原时间用概率平均。Wick 上盖和正二点把固定偶次矩降到这份绝对窗的方差。沿第一坐标积掉 $|y-y'|^{-2\beta}$ 得 $C|y_2-y'_2|^{1-2\beta}$，在一对长 $O(R^{-1})$ 的区间积分即得 $C R^{2\beta-3}$。预测不增加范数。

对右点，只在它位于未来时考虑，记其到面的高度为 $t$，$0<t\le C H$。令 $v_t^z$ 是该磁点的预测，横坐标仍在固定盒中。对 $L\ge B$ 定义非负随机变量
$$
        Z_{L,t}=\left(\int_{L<|w|<2L}
                            |\nabla v_t^z(w)|^2\,d\mathfrak M(w)\right)^{1/2}.
$$
按 05 平方标定 (8) 用 $t$ 作单位，点磁壳范数至多 $Cg_X(t)$，能量面积密度换元多 $t^{-3}$，故
$$
        \|Z_{L,t}\|_2\le C t^{3/2-\beta}L^{-2}.
$$
另有 $\|Z_{L,t}\|_4\le C L^{-1/2}t^{-\beta}$。确实改用 $L$ 作单位，磁点在内区，外环与其固定分离。用单位图中的标准参考磁窗标定梯度，05 [两点核 (4)](../../../20261211-ising-c4-05/energy/kernel.md#逐图样的分离)的同端比较给
$|\nabla v_t^z|\le C g_X(t)$，其中磁窗用离原磁点半径 $ct$ 的有界壳表示。只用分离的上界，亦可直接以外环内半盒的预测振幅控制所有有界远处读数，除以参考振幅。该环上参考标记总量有一致二次矩，见 05 [随机能量 (1)–(2)](../../../20261211-ising-c4-05/energy/measure.md)。梯度积分的平方根搬回原单位多 $L^{-1/2}$。这两个标定使用的随机能量本身相同。

插值得某个 $q>2$ 上
$$
           \|Z_{L,t}\|_q\le C_\eta t^{3/2-\beta-\eta}L^{-2+\eta}.
$$
与 $U_z$ 作 Hölder，对二幂 $L$ 付一次位置权后仍可和。最后对右点及其原时间积分，空档权至多为一，即得 (4)。

由逐切线 $\sqrt{|p|}$ 上盖及 $g_{\theta,s}$ 的窗口，两份
$\mathcal D_Xg_{\theta,s},\mathcal D_X(x_1g_{\theta,s})$ 的无权二次范数均至多 $C R^{3/2}$。例如用 $L^2$ 与一阶 Sobolev 插值即可，$\theta\le H$ 时切片上窗的振幅至多 $CR$。故 (3) 第一行从 $0$ 积至 $H$ 后，远区总费用至多
$$
      C_\eta R^\beta H^{7/2-\beta-\eta}=o(R^{-2})                  \tag{5}
$$
当 $\eta,\delta$ 充分小时成立。这里 $s$ 和 $\theta$ 各付一次 $H$，严格余量为 $3/2-2\beta$。

## 近区的横向差

在 $|w|\le B$，可从 $\mathcal D_X$ 的乘子中扣掉任意只依赖 $p_2$ 的项，因为它与 $x_1$ 乘法交换。取
$$
             D_X(-p)-D_X(-p_2 e_2)
$$
作剩下的乘子。置 $r=R^{-1+2\delta}$，则
$$
 \boxed{\quad
 \int d\pi(X)\int ds\
   \|\mathbf1_{|w|\le B}J_{g_{\theta,s}}\|^2
              \le C_B R^{2+2\delta}\omega(r)^2+O_N(R^{-N}).
 \quad}                                                             \tag{6}
$$
为此只需按 Plancherel 估计扣去乘子后的两份窗，用 $|w_1|\le B$。若 $W=1+R\sin\theta$，则对 $g_{\theta,s}$ 及 $x_1g_{\theta,s}$ 均有
$$
       \int ds\,|\widehat g_{\theta,s}(p)|^2
             \le C_N \frac R W
                  (1+|p_1|/W+|p_2-R|)^{-N}.
$$
事实上再对 $s$ 作 Fourier 变换，乘积为
$\widehat\psi((c\tau-dp_1)/R)\widehat\chi(d\tau+cp_1,p_2-R)$。$x_1$ 乘法对应的 $p_1$ 导数也有相同上盖。所示括号的任意幂可由这两份迅降支付，余下 $\tau$ 积分至多 $C\min(R,1/d)$。

在 $R/2\le p_2\le 2R,\ |p_1|\le r p_2$ 处，按尺度和同时转动，乘子平均平方在 $p_1$ 上的积分至多 $2p_2^2 r\omega(r)^2$。再付 $R/W\le R$，按 $p_2-R$ 的逆幂积分即得 (6) 主项。其余区域由 $W\lesssim R^\delta$ 和逐动量平均平方上盖 $C|p|$ 得任意逆幂。此处斜转方向与窄条振荡方向的正交性给出仅一维的差分门槛。

## 合并

把 (3) 按 $\theta$ 积分。对近区，在 $s$ 上用该式第二行和 Cauchy，再在 $\pi|_E$ 中取二次范数，用 (6)。远区用 (5)。先固定 $R$ 送 $\epsilon\downarrow0$，回到换面窄条稿 (2) 的真面磁积。所需 $\|P_{R,\epsilon}\|_2\to\|P_R\|_2$ 可在各条切线上先取极限，因为 (3) 对每条切线的近区上盖可先写为
$$
    C\|P_{R,\epsilon}\|_2
       \int_0^H\left(\int
             \|\mathbf1_{|w|\le B}J_{g_{\theta,s}}\|^2ds\right)^{1/2}d\theta .
$$
上盖中的第二因子与磨平参数无关。端点配对同样收敛。由此
$$
 \begin{aligned}
   &\left\| E_X\big[(Q_{X,n_H}(f_R)-Q_{X,n}(f_R))P_R\big]
                                     \right\|_{L^2(E,\pi)}\\
   &\hspace{12mm}\le C H R^{2\beta-5/2+1+\delta}\omega(R^{-1+2\delta})
                             +o(R^{-2}).
 \end{aligned}
$$
换面窄条稿 (3)–(4) 及 Fatou 使左边至少为 $cR^{-2}$。故
$$
                   \omega(R^{-1+2\delta})
                        \ge c R^{1/2-2\beta-2\delta}.
$$
给定任意 $\nu>2\beta-1/2$，取 $\delta$ 足够小满足
$(2\beta-1/2+2\delta)/(1-2\delta)<\nu$ 并保留 (5)，便得 (1)。本页只控制一组特定两磁测试中的远区。没有由此推出一般表的时间白噪方差有限。

## 完全去掉径向差

更弱的判据只涉及固定半径上的转动。记 $U_u$ 为角 $u$ 的二维转动，
$$
     \omega_{\rm ang}(r)^2=\frac1{2r}\int_{-r}^r
           \int\|D_X(U_u e_2)-D_X(e_2)\|^2d\pi(X)\,du.
$$
若 C 失败，仍有
$$
 \boxed{\qquad
          \lim_{r\downarrow0}r^{-\nu}\omega_{\rm ang}(r)=\infty
                    \quad(\nu>2\beta-1/2).
 \qquad}                                                            \tag{7}
$$
所以不必给 $D_X(\rho e_2)$ 随 $\rho$ 的任何模连续性。

在 (6) 中改扣向量乘子 $M_X(p)=D_X(-|p|e_2)$。剩下的差用相同估计，$p_1/p_2$ 改写为 $\tan u$，$|u|\le r$ 时 Jacobian 与尺度因子在固定常数内，故主项改成 $C_B R^{2+2\delta}\omega_{\rm ang}(r)^2$。现在 $M_X$ 虽不与 $x_1$ 乘法交换，其额外项恰有小量。

设 $J^i_g(M)$ 表以乘子 $M$ 代 $\mathcal D_X$、沿第 $i$ 轴取的同一差。按负相位 Fourier 约定，
$\widehat{J^i_g(M)}=-i\widehat g\,\partial_{p_i}M$。径向性给 $p_2\partial_{p_1}M_X=p_1\partial_{p_2}M_X$，按向量值分布严格成立。先以乘子 $\zeta(p_2/R)$ 截 $g_{\theta,s}$ 到 $R/3<p_2<3R$，在 $R/2\le p_2\le2R$ 上 $\zeta=1$。丢掉的部分连同位置一次权，在近区按 (6) 的尾界任意逆幂。对留下的 $g$ 有
$$
              J^1_g(M_X)=J^2_{\tilde g}(M_X),\qquad
              \widehat{\tilde g}(p)=(p_1/p_2)\widehat g(p).
$$
右边只须在 $|w|\le B$ 上估计，仍按两份窗而无需微分 $M_X$。$\tilde g,x_2\tilde g$ 的 Fourier 上盖相对于 (6) 中的 $g,x_1g$ 在平方量中多一个 $C(W/R)^2$，对 $p_1/W$ 的任意固定幂由迅降支付，打到 $p_1/p_2$ 的 $p_2$ 导数更小。由 $\int\|M_X(p)\|^2d\pi\le C|p|$，
$$
        \int d\pi\int ds\
        \|\mathbf1_{|w|\le B}J^1_g(M_X)\|^2
                         \le C_B W^2\le C_B R^{2\delta}.
$$
代回合并式，这一项只多 $C H R^{2\beta-5/2+\delta}=o(R^{-2})$，取 $\delta$ 充分小即可。故 (7) 成立。

等价地，若 $d_{X,j}$ 是 $\varphi\mapsto D_X(U_\varphi e_2)$ 的第 $j$ 枚 Fourier 系数，则
$$
     \omega_{\rm ang}(r)^2\asymp
       \sum_{j\in\mathbb Z}\min(1,j^2r^2)
                                   \int\|d_{X,j}\|^2\,d\pi(X).
$$
由同时转动保范，可先在起始方向上再平均，随后逐条用 Parseval。故 $\sum |j|^{2\nu}\int\|d_{X,j}\|^2d\pi<\infty$ 对任意 $\nu>2\beta-1/2$ 即足以推出 C，使用时可先将 $\nu$ 缩至小于一。
