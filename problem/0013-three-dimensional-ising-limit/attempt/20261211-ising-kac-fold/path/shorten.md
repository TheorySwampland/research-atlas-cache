# 径向近零列的逐次缩窗

Lacia。题定临界最近邻三维 Ising 自由态，采用 t16w [远参考单磁 (1)–(5)][far]、[真长度 (1)][true]、[两端读数 (1)–(3)][ends]、[纵窗减半 (4)–(5)][halve]、[07 两段自由横轴 (3)–(6)][osc]、[05 长零线窗 (2)][null]、本端[加权交换 (1)–(7)](window.md)及其候选前提。假设一份磁权概率的支撑上有无穷多阶磁系数恒为一，$0<\delta<1/4$ 为其磁维数减 $1/2$。可用本端[最小磁权][weight]。本页把双零端的纵窗递推换成**带径向质量增长的试腿**，保留趋零的齐次质量图。尚未把所选窗宽压至固定常数。

## 输出

取 $\delta<s<1/2,\ 0<\theta<1,\ A>0$。按[加权交换稿](window.md)的 $W,\rho$，常数 $C_0$ 取充分大，可依赖 $\delta,s,\theta,A$。固定实光滑 $0\le h\le1$，支在 $[-2,2]$，在 $[-1,1]$ 恒一。固定非零 $p_0$ 如前稿且在一段恒一，固定横外波 $f$。可选 $L_0<\infty$，对每个充分大的 $N$，有一枚磁权支撑内的实际切线及其翻号奇向量 $w$，满足
$$
 \boxed{\begin{aligned}
   &\|Ww\|\le2,\qquad
       \|\rho(M)w\|\le \exp(-A(\log N)^\theta),\\
   &x=p_0(b)\chi(\Lambda/L_0)Ww,\qquad
                      \tfrac34\le\|x\|\le 2 ,\\
   &\langle E\iota x, b^{-1/2} T_{vv}\big(
                \delta_0(u) h(v/N)\gamma(y/R_0)\big)b^{-1/2}
                                    E\iota x\rangle\ge \tfrac13 .
 \end{aligned}}                                                     \tag{1}
$$
$R_0<\infty$ 也固定，$\iota x=f(k)x$，$w$ 允许依赖 $b$，范数含 $db/b$。末行的 $E$ 是一枚固定的共同大能带窗，可按文末选取，不在低于法向应力型所需的图上声称裸配对存在。$w$ 可取在普通 $M^s$ 图。对每个 $\delta<q\le s$，有 $\|M^q w\|\le C_q\exp(-A(\log N)^\theta)$。常数 $C_q$ 不要求在 $q\downarrow\delta$ 有界。

## 初始向量

本页 $J,D_\epsilon,K_N,\mathcal G,\mathcal R$ 均取[前稿](window.md)定义。令 $b_i$ 为远参考稿内部磁波，区别于纵动量 $b$。在磁权直积分中用
$$
                        w_{i,T}=\chi(\Lambda/T)b_i,\qquad T\ge2 .
$$
可另张量一枚支在 $p_0=1$ 内的单位 $b$ 波。以 $i\to\infty$ 后 $T\to\infty$ 的次序，
$$
     \lim_{T\to\infty}\limsup_i\|\rho(M)w_{i,T}\|=0,\qquad
     \lim_{T\to\infty}\lim_i\|Ww_{i,T}\|^2
                  =\int_0^\infty W(l)^2 l^{2\alpha-1}\,dl ,
                                                                    \tag{2}
$$
其中 $0<\alpha\le\delta$ 由远参考稿给出。后式严格正且有限，包含等号 $\alpha=\delta$。取 $L_0$ 充分大时加上 $\chi_0^2$ 的积分至少是原积分的 $0.999$ 倍。前式可直接用[远参考 (5)][far] 的
$\lim_i\|M w_{i,T}\|=C T^{\alpha-1}$、$\lim_i\|w_{i,T}\|=C'T^\alpha$。在 $M\le T^{-1/2}$，用 $\rho(M)\le C M^\delta e^{-C_0(\log T/2)^\theta}$ 及两端图插值。在 $T^{-1/2}<M\le1$，用 $M^\delta\le T^{(1-\delta)/2}M$，大端直接用 $C M$。这证 (2)，无需给未截断的 $b_i$ 普通范数上盖。

故对每个 $\epsilon>0$，在某个支撑内纤维，$D_\epsilon$ 的 $[0,\epsilon/20]$ 谱投影非零。确实先使直积分的 Rayleigh 商小于 $\epsilon/50$，再取商足够小的单一非零纤维。以下固定该切线，不在迭代中更换。

## 趋零缺额下的单站

取切线列及 $\epsilon_i\to0$，$w_i\in\mathcal G_i$ 为单位向量，满足
$$
            w_i=\mathbf1_{\{D_{\epsilon_i}\le\epsilon_i/5\}} w_i.
                                                                    \tag{3}
$$
则 $x_i=Jw_i$ 有 $4/5\le\|x_i\|^2\le1$，$\|\rho(M_i)w_i\|\to0$。取任何慢尺度 $N_i\to\infty$。在能量紧超积中写 $x=[\iota x_i]$，任意纵系数 $\eta(\xi)$ 记
$$
             T_\eta=b^{-1}\widetilde\rho(\eta(\xi)).
$$
只在共同正紧 $b$ 带内使用，$\xi=v/N_i$。则
$$
               T_1 x=x,\qquad T_\eta T_\zeta x=T_{\eta\zeta}x
                   \quad\text{对任意有界 Borel 纵窗}.             \tag{4}
$$
此处不要求 $w_i$ 独立于 $b$。先说明各段的质量、长度控制。对固定 $T\ge2$，写
$$
                 v_{i,T}=\iota\, p_0(b)\chi(\Lambda_i/T)w_i .
$$
其普通范数至多 $C T^\delta\log(3+T)$，由[前稿 (4)](window.md) 对任意 $\delta<q\le s$，
$$
       \limsup_i\|M_i^q v_{i,T}\|
                         \le C_q T^{\delta-q}\log(3+T).             \tag{5}
$$
故有能量紧性，长度、$Y=i\partial_k$ 谱也紧，满足 $Q_i=b(Y_i^2+\Lambda_i^2)$ 谱紧。$x_i$ 同理，在足够大的 $T$ 下还可由 $\chi_0 W$ 乘 $v_{i,T}$ 得到。式 (4) 首式由横位置二阶矩及其截断得到。

为核对自由横轴在此处的适用性，保留 $b$ 为中心参数，不将纵推进频谱截到紧带。取初段及补集两份读数，用 [两端 (1)–(2)][ends] 和[真长度 (1)][true]。它们的总量分别与 $a,b,k,Q,G=bY$ 强对易。取 $Q$ 谱紧的约化部分，令 $p=T_{\mathbf1_{I_-}}$，左右横一阶矩除以 $b$ 后记 $Z_-,Z_+$，为相应实验室带的普通谱积分。因可见横二阶矩至多 $Q$，两者之和为 $Y$。按共同谱的 Cauchy，
$$
           X=(Z_- - pY)/\sqrt{p(1-p)},\qquad X^2\le\Lambda^2
$$
在 $0<p<1$ 成立。一阶矩的平移协变给 $[X,k]=0$，$p$ 约化 $M^2=2ab-k^2$。用 $Y(u)=e^{iua}Y e^{-iua}=Y+uk/b$ 及[有侧对易][ends]，完全照 [07 自由横轴 (4)–(6)][osc] 的两端 Weyl 计算，得到
$$
        \big\|\mathbf1_{\Lambda\le L}P_{\rm sep}
                         \mathbf1_{M\le t}\big\|
                  \le C\min(1,\sqrt{Lt}).
                                                                    \tag{6}
$$
这里 $P_{\rm sep}$ 为存在纵切口使 $0<p<1$ 的事件投影。具体 $k,Y$ 的通常 Weyl 对在 $Y$ 和能量谱尾紧的部分传递，由 $k$ 的紧性、横平移协变及 $G$ 的演算得 $[X,Y]=0$。在有侧对易中取 $u=2bt$，按 $b$ 的简单谱窗逼近这一代换即可，$X$ 的对易相位不再含 $b$。因此本次不需把纵律写成与 $b$ 无关的一份内部核。按首次成功的有理切口求正交和给 (6)，各份 $p$ 都与长度及质量对易。$\Lambda$ 表真实传递的长度，并未将它换成可见二阶矩。若使用 (6) 的两端截断，可先在谱端点留固定倍余量再取连续窗。

在 $M\le1/T$ 上用 (6) 与普通范数界，其余 $M\le1$ 的二幂段用 (5) 和 (6)。因 $q<1/2$，所得几何和由最高段控制。$M>1$ 只用 (5)。于是
$$
         \|\mathbf1_{\Lambda\le2L_0}P_{\rm sep}[v_{i,T}]\|
             \le C_{L_0,q}(T^{\delta-1/2}+T^{\delta-q})\log(3+T).
$$
按长度局域化再送 $T\to\infty$，得 $P_{\rm sep}x=0$，即 (4)。

## 在纵窗上取一次乘积

以下仍把 $\iota$ 记入外波。对 (3) 中的 $x_i$，若 $h_*$ 是固定实光滑紧支窗，$c>0$ 固定，则
$$
     [\,\iota K_{cN_i}(h_*) x_i\,]
                        =T_{h_*(\xi/c)} x .                        \tag{7}
$$
纵中心也可先移 $N_i$ 的固定倍。解释如下。将[前稿 (1)](window.md)中的横窗先限到固定大段 $R$，并用固定光滑能带窗截两槽。按慢纵窗的定义，超积中的带夹取是相应 $\widetilde\rho(h_*(\xi/c)\gamma(y/R))$。横窗改回 $N_i^\sigma$ 的误差由 [t16w 减半 (4)][halve] 的正窗夹逼处理，即先以小窗内外之差的正性控制二次读数，再以共同范数界控制普通像。固定能带后送 $R\to\infty$。用的是所测输入的横向二阶矩谱紧。对带外的测试槽，作用先截到任意固定的输入能带，输出留到 $a\le N_i^{40p}$。由[带间交换 (5)](window.md)，在固定更大能带之外的输出趋零，用两个分离谱段间 $[a,C_N]$ 的逆交换子积分即可。更高端由 $j(M/N_i^p)$ 与固定 $f(k)$ 的快速衰减控制。输入能量截断可以最后用作用算子的共同上盖撤去。因而 (7) 是普通超积向量等式，而非单一矩阵元。

这里 $\chi_D$ 在输入恒一，在输出有长度紧性后也趋一。固定 $f$ 的外部投影不损失，因纵总量与 $Y,k$ 强对易，故保持这份外部投影。两份 $p(b)$ 在所测 $b$ 带上均恒一。对 (7) 的输出再作用一枚同类窗仍有同式，因这些谱紧性与投影保持；亦可直接用 $J K_N-K_N J$ 的图上盖。故其乘积在极限由 (4) 读取。若不使用关于 $Y$ 轴的张量分解，可先以 $Y,k$ 的 Weyl 群所生成的有限秩光滑核逼近 $P_f$，在两种谱上端紧的向量上使用。

## 逐级下推

对同一组固定的 $h,f,p,p_0,\chi_0$，有 $\epsilon_*>0,N_*<\infty$，使 $0<\epsilon\le\epsilon_*$ 且 $T\ge N_*$ 时，以下蕴含成立。取 $\Delta_T=\exp(-c'(\log T)^\theta)$，$c'$ 小于[前稿 (2)](window.md)的 $c$，并设 $a_0+\Delta_T\le\epsilon/5$。若有 $\mathcal G$ 的单位向量 $w$ 满足
$$
      w=\mathbf1_{D_\epsilon\le a_0}w,\qquad
      \langle Jw,K_T(h)Jw\rangle\ge1/2 ,
$$
则同一切线上有单位 $w'$ 满足
$$
      w'=\mathbf1_{D_\epsilon\le a_0+\Delta_T}w',\qquad
      \langle Jw',K_{T/2}(h)Jw'\rangle\ge 2/3 .                       \tag{8}
$$
若不然，取 $\epsilon_i\to0,\ T_i\to\infty$ 的反例。以 $T_i$ 为慢尺度，取固定多个 $s_j$ 使 $[-2,2]$ 被 $s_j+[-1/4,1/4]$ 覆盖。令 $B_j$ 为 $K_{T_i/4}(h)$ 的纵中心移至 $s_jT_i$ 的算子，$C_j$ 为相同中心的 $K_{T_i/2}(h)$。由 (4)、(7) 有某个 $j$ 的 $\|B_j Jw_i\|$ 沿超滤有共同正下盖，且 $\|(C_j-1) B_j Jw_i\|\to0$。按前稿的 $J$ 交换式，这两项对 $J B_j w_i$ 也成立。

用 $D_\epsilon$ 的两个分离谱段间的交换式，在图上有
$$
      \|\mathbf1_{D_\epsilon>a_0+\Delta_T} B_j
                           \mathbf1_{D_\epsilon\le a_0}\|
                    \le C e_{T/4}/\Delta_T=o(1).
$$
把 $B_j w_i$ 投到加宽谱段再归一，图范数的分母有共同正下盖，因 $J$ 是收缩。送回纵中心后，所得 $w'_i$ 仍有 $\|(K_{T_i/2}(h)-1)J w'_i\|\to0$，且 $\|Jw'_i\|^2\ge4/5$，矛盾。由此证明 (8)。

给定充分大的终端 $N$，取 $C_0$ 足够大、$c'>3A$，令 $\epsilon=\exp(-2A(\log N)^\theta)$。则 $\sum_{j\ge1}\Delta_{2^j N}<\epsilon/10$。由 (2) 选得初始谱段 $a_0=\epsilon/20$ 内的单位向量 $w$。此时 $T\to\infty$ 时 $\langle Jw,K_T(h)Jw\rangle\to\|Jw\|^2$，先对紧能量测试用 [05 长零线窗 (2)][null]及同一横窗夹逼，再由共同有界性撤去截断。取 $T=2^mN$ 足够大，迭代 (8) 至 $N$，既不累计归一化的损失，也不改变实际切线。

最后一步的 $w$ 在图上以普通向量逼近，误差可任取小。由谱段上盖 $\|\mathcal Rw\|\le\sqrt{\epsilon/5}$，有 (1) 前两项，并保留 $\langle x,K_N(h)x\rangle\ge3/5$。这些 $x$ 的 $M^s$ 图一致有界，因 $W\chi_0$ 是固定紧支光滑长度窗，证明与[加权交换 (4)](window.md)相同。故两端可加固定共同大能带窗，损失小于 $1/12$。在该带上 $j(M/N^p)$ 可换成一。横窗换为固定充分大的 $R_0$，按 (7) 中的估计，损失也可取小于 $1/12$。这里先截能量时若要横位置紧，可把能量窗选成 $p_1(b)j_1(M^2)f_1(k)$，在原紧 $b,k$ 带内 $p_1=f_1=1$。$j_1$ 为平顶光滑质量窗，其偶余弦原像以任意精度在一次范数用有限支撑逼近，故保留长度谱尾紧。这样得到 (1) 末行的固定带版本。

## 所留缺口

所得终端单窗有任意预定的次指数对数精度，但宽度仍为 $N$。若在同一加权图问题中能使任意尺度 $N$ 上的 (1) 末行与前两行冲突，就排除无穷多个全一系数。单有[真空强副本的弱零][vacant]或只有固定 $N$ 下的消失尚不够。特别不能从 (4) 的单站条件直接读出该站在原点。

[far]: ../../20261211-conformal-locality/marginal/far.md
[true]: ../../20261211-conformal-locality/horizon/true.md
[ends]: ../../20261211-conformal-locality/horizon/ends.md
[halve]: ../../20261211-conformal-locality/horizon/halve.md
[osc]: ../../20261211-ising-c4-07-radial-comparison/pole/oscillator.md
[null]: ../../20261211-ising-c4-05/action/null.md
[weight]: ../mellin/weight.md
[vacant]: ../generator/vacant.md
