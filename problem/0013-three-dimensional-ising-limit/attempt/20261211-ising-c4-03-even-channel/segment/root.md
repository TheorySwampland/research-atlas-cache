# 纯角带的平方根质量上界

本端 ising-03，Lacia。2026-12-12 UTC。对原题的实际磁切线及其平衡测度，采用[原质量逃逸稿](escape.md)、[大质量矩稿](mass.md)及其候选上游。改用 08 [五分之六阶壳 (1)、(5)、(7)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)、[横频消项 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md)、[局部流 (5)](../../20261211-ising-c4-08-even-spectrum/normal/local.md)，所用本机 Git blob 依次为 445add20、9d92df70、b18ef61c、fdffd52f、98b61d8e。以下说明从固定测试常数到单应力逼近的量词。未作增广网及原格的独立复核。

## 结论

写 $M$ 为内部质量，$S$ 为有号整数自旋，
$$
 \begin{gathered}
    D_v=(1+M^2/v^2)^{1/2},\quad K_v=-2MS/(v^2+M^2),\quad K=K_1,\\
    G(g)=\mu(g),\quad L_v(f)=G(f(x)e^{ivx})Z,\quad
    N_v=G(1-e^{ivx})Z,\quad U_v=\mathscr R(v)N_v,\\
    E=U'_1-2M^2(1+M^2)^{-1}U_1,\qquad W=\mathscr R(1)E .
 \end{gathered}
$$
$\mathcal V$ 范数取 $D_1$ 图。给定 $f\in C_c^\infty(\mathbb R^\times)$，存在 $\eta>0$，使每枚指定的实际切线上都有
$$
 \boxed{\qquad
    \sup_{v\ge2}\|\mathbf1_{\{M>Rv^{3/2}\}}D_vL_v(f)\|
                               \le C_f R^{-\eta}\qquad(R\ge2).
       \qquad}                                                       \tag{1}
$$
常数对切线一致。在 02 [非固定平衡测度](../../20261211-ising-c4-02-entropy/balance/spin.md)的直积分上仍成立，指数可减小，常数可依赖平衡测度，允许总质量无穷。

在这份直积分上，固定 $0<c<C<\infty$。对
$$
              P_{v,R}=\mathbf1_{\{cv\le |K|\le Cv,\ M>R\sqrt v\}}
$$
有某个 $\eta>0$ 使对 $v,R\ge2$ 成立
$$
 \boxed{\begin{aligned}
        \sqrt v\,\|P_{v,R}U_1\|_{\mathcal V}&\le C_{c,C} R^{-\eta},\\
        \sqrt v\,\|P_{v,R}E\|_{\mathcal V}&\le C_{c,C} R^{-\eta}
                                                    \log(2+Rv).
 \end{aligned}}                                                     \tag{2}
$$
故存在固定 $A<\infty$，令
$\mathcal O=\{|K|\ge2,\ M>\sqrt{|K|}\log^A(2+|K|)\}$，则
$$
 \boxed{\quad
       \big\||K|^{1/2}\mathbf1_{\mathcal O}U_1\big\|_{\mathcal V}
       +\big\||K|^{1/2}\mathbf1_{\mathcal O}E\big\|_{\mathcal V}
                            <\infty .
       \quad}                                                       \tag{3}
$$
$U_1,E$ 可以同时换成 $N_1,W$。在 $B>0$ 时，[有号角带下界 (1)](../band.md#结论)仍在 $\mathcal O$ 的补集成立。对 $U_1$，每个 $\sigma\in(0,2\eta)$ 还满足
$$
   \sup_{v\ge2} v\int_{cv\le |K|\le Cv}
             (M/\sqrt v)^\sigma(1+M^2)\,d\|U_1\|^2<\infty .
                                                                    \tag{4}
$$
这是对两份强对易算子的联合谱积分。

## 固定楔测试的常数

在 $0\le t\le1$ 上取 $X_t=\sigma_t X$ 的中心窗，以 $dt$ 积分。用 $a,b,-k$ 表平移生成元，$K_*=\sqrt{2ab}=\sqrt{M^2+k^2}$。固定宽度的原点楔推进 Gaussian 平均记为 $\mathcal G$。取有界 Hermitian Poincaré 光滑测试 $A_0$，支撑在
$$
             d^{-1}\le -u,v_{\rm long}\le d,\qquad |y|\le d,
                                  \qquad d\ge2 .
$$
令 $x=\mathcal G A_0\Omega$，$z=\mathbf1_{1\le b\le2} x$，$g_t(y)=f(e^t y)e^{iv e^t y}$，$G_{\rm full}(g_t)=G(g_t(Y+\,\cdot\,))$ 读完整位置。则存在固定的有限阶 $l$、固定有限 $m$，使
$$
 \begin{aligned}
    &\left\|\mathbf1_{\{M>Rv^{3/2}\}}D_v G_{\rm full}(g_t) z\right\|\\
    &\hspace{15mm}\le C_f d^m R^{-2/3}
                       \sum_{|\gamma|\le l}\|\partial^\gamma A_0\|.
 \end{aligned}                                                       \tag{5}
$$
这里导数是 Poincaré 群的算子导数，取定一组基和有限阶有序字。由 08 壳稿 (7)，$\sup_t\|g_t''\|_2\le C_f v^2$，且支撑在固定紧集内。对 $a\gtrsim R^2 v^3$ 的各倍壳，用 $D_v\lesssim K_*/v$ 以及 $H_{g_t}=bG_{\rm full}(g_t)$，求和只付
$$
        C_f v^{-1}(R^2v^3)^{1/2-5/6}v^2=C_f R^{-2/3}.
$$
这里的 $a$ 下界只需在 $M$ 投影下成立，增大为整壳求上盖。

补充 (5) 中的多项式常数。与 08 的核验相同，先将所需有限阶群导数范数之和归一，壳参数写为 $\delta^{-1}$。当 $\delta<c d^{-m_0}$ 时取 $T=c'\log(1/\delta)$，其中 $0<c'<1/2$ 固定，$m_0$ 足够大。扩楔推进积分在 $|s|\le T$ 时余量至少为 $\delta^{c'}/d-C\delta$，超过法向窗和纵阶跃窗所需的任意固定倍 $\delta$。扩楔至原点的平移差为 $O(\delta e^{|s|})$，与 $d$ 无关。余下各项作如下控制。

* [有限中心窗 (2)–(4)](window.md#定量分割)的 Gaussian 截尾和 Tomita 图恢复用于 02 [通量磨光 (12)–(13)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)中的 $F_\delta$，此时法向核可取固定消矩的 Gevrey 核，阶跃同取 Gevrey。法向窗及阶跃的无量纲偏移固定。推进只微分这两窗与 Gaussian 核。所需推进谱的 Gevrey 费用不调用增长阶数的 $A_0$ 导数。每个固定阶的平移图上，Gaussian 尾为 $O(\exp(-c''\log^2(1/\delta)))$。紧流的能量图损失只要固定逆幂，见 08 局部流 (5)。这一步的群 Taylor 阶只需大于该逆幂再加固定常数，因而只需固定有限个群导数。
* 对 08 壳稿的横频分割，先将二阶导数的 $L^2$ 范数归一。两枚紧支原函数的每个固定阶半范数只多付 $\delta$ 的固定逆幂。所用紧流的能量图仍只需上述固定阶数，先在这两枚分频原函数上选择统一 Taylor 阶。其余高横频部分直接用该稿 (4)。后者只需 $\|a x\|,\|b^2 x\|,\|\sqrt b x\|,\|k\sqrt b x\|$，均由固定阶导数和 Gaussian 指数矩控制。
* 08 消项稿的双代表及其与 $a,N$ 的交换子只需要固定 Poincaré 导数。这里 $N$ 是反向零旋转。模共轭在扩楔中由固定反射和平移得到，固定阶群导数随推进参数至多增加固定指数，Gaussian 仍可积。真空范数只取有限窗累积上盖，中心族用壳稿 (7) 的逐截面递减包络，故也不随 $d$ 增大。

这就给小 $\delta$ 一致常数。其余 $\delta\le1$ 用 $\|H_{g_t}x\|\le\|g_t\|_\infty\|b x\|$，壳幂代价至多是 $d$ 的固定次幂。以上核验对固定支撑横窗已足够，未使用该稿另证的任意横移一致性。

## 单应力与调和波

对支在同一盒的紧局域应力 $T(F)$，把 (5) 的 $z$ 换为 $\mathbf1_{1\le b\le2}\mathcal G T(F)\Omega$。由[原逃逸稿 (5)–(6)](escape.md#带频率的局部测试)的图乘子和极截断逼近，(5) 右侧可换为
$$
          C_f d^{m_2}\big(n^{-1}+n^{m_3}R^{-2/3}\big)
                                  \sum_i p_i(F),\qquad n\ge d^{m_1}.
                                                                    \tag{6}
$$
$p_i$ 是固定有限组 Schwartz 半范数。确实用群平滑后的有界极截断，以 $O(d^{m_2} n^{-1})$ 的二阶平移图代价逼近输入。图乘子代价与 $v$ 无关。保留 (5) 中的固定 $l$ 个导数时，只需将导数转移到宽度 $1/n$ 的群卷积核上，故仍是 $d,n$ 的固定幂。支撑用略扩盒即可。

对[大质量矩稿 (6)](mass.md#单应力列)中的同一应力输入 $x_\epsilon$，$d^{m_2}$ 及固定阶 Schwartz 费用均至多为 $\epsilon$ 的固定逆幂。按[原逃逸稿 (7)](escape.md#接触波的一致逼近)，在 $1\le b\le2,\ |Y|\le\epsilon^2$ 上，仍有
$$
 \left\|D_v\left(e^{-iv e^tY}G_{\rm full}(g_t)x_\epsilon(b,Y)
                     -c(b)G(g_t)Z_{X_t}\right)\right\|
                                         \le C_f\epsilon^{1/4}.
$$
此式逐截面且一致于 $v\ge2$。所取剖面离原点有固定余量，去掉外相位后的平移误差在振幅和一次导数除以 $v$ 的范数中均为 $O_f(|Y|)$。内部质量投影与外相位对易。按该稿在小盒上除 $c(b)$ 再作概率平均，$L^2$ 代价至多 $C\epsilon^{-1}$。因此
$$
 \left\|\mathbf1_{\{M>Rv^{3/2}\}}D_v G(g_t)Z_{X_t}\right\|_{[0,1]}
   \le C_f\big(\epsilon^{1/4}
           +\epsilon^{-m_4}(n^{-1}+n^{m_3}R^{-2/3})\big).
$$
取 $n=\lceil \epsilon^{-m_5}\rceil$，$m_5$ 固定充分大，再取 $\epsilon=R^{-\tau}$，$\tau>0$ 足够小，便有 $O_f(R^{-\eta})$。按中心窗换元，左边不小于固定 $X$ 的同门槛范数，因为换元后质量为 $e^t M_X$，而位置波为 $e^{t/2}L_{v,X}(f)$。在平衡测度上用[原稿末节](escape.md#无穷测度与纯角带)的一次可积包络控制该范数的另一份，故减半指数后仍有 (1)。

## 角带与零权重

取 $f=1$ 于 $c\le|x|\le C$，光滑紧支且避开零。由 02 [图移频 (6)](../../20261211-ising-c4-02-entropy/review/chirp.md#图移频)及伸缩，$K_v$ 在质量 $vm$ 上为 $K(m)/v$，因此 (1) 给
$$
              \sqrt v\,\|P_{v,R}U_1\|_{\mathcal V}
                         \le C(R^{-\eta}+v^{-1/2}).
$$
当 $v\ge R^\delta$ 取右边即可。当 $v<R^\delta$ 用[大质量矩 (1)](mass.md#结论)，改用 $C\sqrt v(R\sqrt v)^{-\eta_0}$。取 $0<\delta<\eta_0$ 后适当缩小 $\eta$ 得 (2) 第一行。质量缩放固定倍只改变 $\sqrt v$ 前的常数，故在 $q\in[1/2,3/2]$ 上有相同的 $P_{v,R} U_q$ 上盖。按[原稿的导数步骤](escape.md#无穷测度与纯角带)，投影后在半径 $c'/\log(2+Rv)$ 的复盘仍有实轴上盖的固定倍。Cauchy 估计即得 (2) 第二行。取 $v=2^j,\ R$ 为 $j^A$ 的足够小固定倍，$2A\eta>3$，求和给 (3)。由 02 [纯角尾 (2)](../../20261211-ising-c4-02-entropy/review/joint.md#纯角尾)，不截质量时 $v$ 倍的 $U_1$ 带内图平方一致有界。再用 (2) 在 $R$ 的二倍段求和即得 (4)。

由 08 [奇异性稿 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/normal/singular.md#结论)，条件位置概率的绝对连续部分已被排除。在 02 的纯角尾联合极限中，若 $B>0$ 且 $\beta(\{0\})>0$，此零权重部分对应奇异连续位置，必须逃出每个固定质量窗。(2) 第一行只保证其 $M/\sqrt v$ 仍紧，容许 $1\ll M\ll\sqrt v$。第二行还有对数代价。尚未证明 $\beta(\{0\})=0$，也未得到去除正权重原子的结论。
