# 原单位剪切在整个切面外区的绝对截断

沿用[原单位切面和两磁窗](cut-endpoint-corridor.md)，以两窗附近为切面坐标原点。记 $a_l=\chi_l/l^3$，$\epsilon(l)\downarrow0$ 为[相邻根双流避让率](fixed-root-cancellation.md)，$P_x$ 为原单位方格的两条斜键之差。在每个实际面元先取这两条斜键的有向差，然后对每对磁端和每个面元分别取绝对值。对 $L\ge C_0R$ 有
$$
 \gamma\sum_{y,z}\omega_{yz}
 \sum_{|x|_\infty\ge L}|\langle P_x\sigma_y\sigma_z\rangle|
 \le C\sqrt{\epsilon(\lfloor cL\rfloor)}
         \frac{R^5\chi_L^2}{\chi_R L^6}
 \le C\sqrt{\epsilon(\lfloor cL\rfloor)}\frac{R\chi_R}{L^2}.     \tag{1}
$$
这里 $\omega_{yz}=R g(y/R)f(z/R)/A_R^2$。外区可任意删点，包括随磁端选取面元。证明分两次保留反射奇性。

## 两端都把奇、偶槽接到同一条法线

先证原剪切自相关的界
$$
   |\langle P_0P_v\rangle|\le
       C\epsilon(\lfloor c l\rfloor)\,a_l^2/l^2,
                \qquad l=|v|_\infty\ge l_0 .                         \tag{2}
$$
先取轴向 $v$，在方格内选垂直于 $v$ 的一条坐标轴 $e$，沿两方格共同穿过的过键镜折叠。写 $D_u=(\sigma_u-\sigma_{\theta u})/2$、$S_w=(\sigma_w+\sigma_{\theta w})/2$。给定异号域 $J$，$D,S$ 分别在 $J$、$A=J^c$ 中，两个条件零场模型独立。$P=\pm2(D_uS_w-S_uD_w)$。两方格的每一项取绝对值后都只需上盖一个非负的 $\mathbb E[G_J(u,u')G_A(w,w')]$，原根对 $u,w$ 与 $u',w'$ 位于镜旁第一层。

对每端各作一次[有界盒内两根改接](compact-shear-avoidance.md)。为说明过键镜无需固定面，取正侧固定半盒 $Q$，相邻两原根在盒内，另一端根对远在盒外。从远端用 Simon–Lieb 对盒外自由子图截断，两个出口分别为 $e_D b_D,e_A b_A$，$b_D,b_A$ 在盒内且各带必要标签，$e_D,e_A$ 在盒外。跨边同色迫使 $b_D\ne b_A,e_D\ne e_A$。省掉盒内因子后，剩两份同一盒外标签下的自由二点核，带上述盒外端点活跃条件。将新奇根取在 $b_D$，新偶根取在与 $b_D$ 位于同一法线柱的盒内法向邻站 $w_*$，边界上取朝盒内的一步。盒内有从 $b_A$ 至 $w_*$ 且避开 $b_D$ 的路。取一个切向坐标分层，先在异于 $b_D$ 的一层走到 $w_*$ 的截面坐标再返回；若原先在禁层先走切向一步，若已在别层则直接走。因 $w_*$ 与 $b_D$ 法向坐标不同，返回段始终安全。令 $b_D$ 带奇标签、此路带偶标签，对每份盒外标签，填法的条件概率有固定正下界。这由物理两半盒有限多个自旋的有限能给出。再沿相应跨边及盒内路用 GKS 接回两个盒外自由核，所付常数只依固定盒。对出口求和，即把第一根对换成两枚同柱近根，上盖原期望。以改好的一端为远端，再于另一端做同一比较；两盒相隔 $\asymp l$。两次比较各为一端的完整不等式，无须假设原长路只进盒一次。

由此只须估计有限个 $\langle D_rS_s D_{r'}S_{s'}\rangle$，每对新根同柱，正侧深度 $r,s$（另一端同理）为有界半整数。此记号略去各柱的切向位置。每个局部因子为
$$
 4D_rS_s=(\sigma_r\sigma_s-\sigma_{-s}\sigma_{-r})
                 +(\sigma_r\sigma_{-s}-\sigma_s\sigma_{-r}).
$$
括号各是同一个有界程法向键积的两个平移之差，步数分别为 $r+s,r-s$。故两因子乘积的期望是有限个中心化键协方差在共同法向 $e$ 上的二阶格差及其有界移位之和。对任意两枚有界程键积，相距 $\asymp l$ 的中心协方差由[有界程比较 (3)](fixed-root-cancellation.md)控制在 $C\epsilon(cl)a_l^2$。[穿源层的二阶格差估计 (5)](source-layer-cancellation.md)对这些键积同样适用。具体地，沿纵深 $\asymp l$ 的坐标或面对角方向 $b$，两端留反射深度 $\asymp l$，中段 $T^k(1-T)^2$ 提供 $C/l^2$。每端反射范数由相距 $\asymp l$ 的有界程键积协方差控制，故纵向中心二阶差 $\delta_b=\tau_b+\tau_{-b}-2$ 至多 $C\epsilon(cl)a_l^2/l^2$。取 $i$ 为原轴向位移的单位向量，用
$$
   2\delta_e=\delta_{i+e}+\delta_{i-e}-(\tau_e+\tau_{-e})\delta_i
$$
即可支付横向的两次差。深度或切向的有界偏移不影响估计。对每个原轴得到 (2)。最后沿 $|v_i|=l$ 的轴作转移，横向位移为对易幺正，两端 Cauchy–Schwarz 将斜向自相关上盖为轴向自相关的绝对值。[单位方格的轴向转移表示](shear-spectral-bound.md) 还给三个方向的低能谱质量 $\mu_i([0,1/l])\le C\epsilon(cl)a_l^2/l^2$。

## 在远处分开微观方格和两枚实际磁端

给定 $x,y,z$，取 $l=|x|_\infty\ge C_0R$，在切面的两个坐标轴中选 $|x_i|=l$。在 $i$ 方向取与物理法向镜 $\theta_n$ 对易的坐标镜 $\psi$，使 $P_x$ 与两磁端分侧，每侧距 $\psi$ 均为 $\asymp l$。物理法向镜使 $P_x$ 变号，于是原矩恰等于 $\langle P_xY^-\rangle$，其中
$$
    Y^-=(\sigma_y\sigma_z-\sigma_{\theta_n y}\sigma_{\theta_n z})/2 .
$$
将两磁端折到法向正侧，$Y^-$ 是两个 $D S$ 乘积的带符号和，奇偶腿至物理法向镜的深度均为 $O(R)$。反射 Schwarz 中 $P_x$ 的平方范数由 (2) 上盖，$\psi$ 仅可能改变原方格的平移和符号。

为估计 $Y^-$ 的平方范数，沿 $\theta_n$ 条件化 $\langle Y^-\psi Y^-\rangle$。每个绝对项由 $\mathbb E[G_J(u,\psi u')G_A(w,\psi w')]$ 上盖，$u,w$ 是折后两端的某种排列，另一侧亦然。两腿随 $J$ 分别递增、递减，[标签 FKG](cut-connected-response.md)将其上盖为平均腿之积。普通平均腿至多 $Ca_l$。若奇腿两正侧深度为 $b,b'=O(R)$，其均值为
$$
 \tfrac12 [G(t+(b-b')n)-G(t+(b+b')n)],\qquad |t|_\infty\asymp l .
$$
用法向反射偶性将括号写成两个端点奇投影的双差，至多为 $Cbb'$ 倍的法向中心二阶差上界。全程切向距离 $\asymp l$，故由[原磁二点函数二阶差](translation-current-estimate.md)至多为 $CR^2a_l/l^2$。因而两侧反射范数分别至多 $C\sqrt{\epsilon(cl)}a_l/l$ 与 $CRa_l/l$，逐个真实面元有
$$
   |\langle P_x\sigma_y\sigma_z\rangle|
       \le C\sqrt{\epsilon(cl)}\, R a_l^2/l^2.                       \tag{3}
$$
每个二倍壳有 $O(l^2)$ 枚方格，两个原窗的权之和为 $O(R^4/\chi_R)$。滑动红外给 $\chi_l/l^2\le C\chi_L/L^2$ 对 $l\ge L$ 成立，按壳求和即得 (1)。

## 在两笔取向都发散的半径截去整片外区

取 $s_R=\epsilon(\lfloor cR\rfloor)+R^{-1/2}$ 及
$L_R=\lceil\sqrt{R\chi_R}\,s_R^{1/8}\rceil$。因 $\chi_R\gtrsim R^{4/3}$，有 $L_R/R\to\infty$，而 (1) 的上界为 $O(s_R^{1/4})=o(1)$。所以在全部充分大的合法格距上，原带符号切面可截到 $o(\sqrt{R\chi_R})$ 的半径，先取逐磁端逐面元绝对值也成立。在正经典留数分支 $\chi_R\asymp R^2$，[两个取向的实际亏量](translation-current-estimate.md)同时满足
$$
 B_+(|x|_\infty\ge L_R),\quad B_-(|x|_\infty\ge L_R)
           \asymp R^3/L_R^2\asymp s_R^{-1/4}\longrightarrow\infty .
$$
原磁窗的配对差在此外区为 $O(R^2\chi_R/L_R^4)=o(1)$，故 $B_+-B_-=o(1)$ 也在整片外区成立。所用分支假设只用于两笔亏量的发散。对于四次、六次体项的完整 Ward 误差，余下的等式为 $rN(|x|_\infty<L_R)=\mathcal C_R+o(1)$；上述证明没有给出有限半径内这笔阶一系数。

沿一列格距，两笔亏量的发散与整外区绝对消去还可以同时**无条件**取得。选有轴向落差 $Q(L)-Q(2L)\ge c_0a_L$ 的二进 $L\to\infty$；[磁化率记录尺度](translation-current-estimate.md)保证有无穷多枚。取
$$
 h_L=\min\{L^{1/12},\ (\epsilon(\lfloor c_1 L\rfloor)+L^{-1})^{-1/4}\},
 \qquad b_{R,L}=\frac{R^5\chi_L^2}{\chi_R L^6},
$$
常数 $c_1>0$ 选到 (1) 对 $0.69L$ 适用。固定 $L$，从小向大取第一枚合法 $R=2^i+2$ 使 $b_{R,L}\ge h_L$。固定 $R$ 时 $b_{R,L}=O_R(L^{-2})$，而 $R\asymp L$ 时 $b_{R,L}\asymp\chi_L/L\gtrsim L^{1/3}$；故所选 $R\to\infty$ 且 $R/L\to0$。相邻合法 $R$ 之比不超过二，$\chi_R$ 非降，所以首次越过阈值给 $h_L\le b_{R,L}\le32h_L$。在 $V_L=\{|x|_\infty\ge0.69L\}$，有落差的那个固定比例矩形给两个取向各自的下界；逐取向的二倍壳上盖给反向界。结合 (1)，
$$
 B_+(V_L), B_-(V_L)\asymp h_L\to\infty,\qquad
 \gamma\sum_{y,z}\omega_{yz}\sum_{x\in V_L}
            |\langle P_x\sigma_y\sigma_z\rangle|=o(1).
$$
原两窗的 $|W(V_L)|\le CR^2\chi_R/L^4=o(1)$，故两笔发散亏量之差也为绝对 $o(1)$。这里 $R$ 是从给定好外尺度倒选所得；没有同时证明这列 $R$ 的接触有统一正下界。正经典分支的上一结论则可直接用在非零接触尺度上。

## 内侧的一片原权非负区

还可在固定原位移 $m_0=3R/2$ 上，把[两端之间的非负区](cut-endpoint-corridor.md)精确延长到一部分外侧。设
$$
 H_R(k)=\sum_i f_1(i/R)f_1((i+k)/R),\qquad W_R(d)=H_R(d-m_0),
$$
其中 $f_1$ 是原窗的切向形状。令 $d=y_q-z_q>0$。对一对真实磁端，总是保留两端之间的所有面元；在外侧则令 $h$ 为面元中点到较近磁端的切向距离，只保留
$$
                         W_R(d+2h)\ge W_R(d).                         \tag{4}
$$
保留第二切向坐标的整行。在此真实子集上的原带符号和非负，逐对法向、第二切向端点坐标及切面第二坐标均成立。

事实上固定上述坐标与两根至面元中点的绝对切向距离 $a,b$（各为半整数），再沿 $q$ 对共同平移求和。[四放置公式 (2)–(3)](flat-displacement-order.md)中实际源只取正向间隔。两根分侧的一种有源放置给 $W_R(a+b)(U+V)$，同侧的一种有源放置给 $\pm W_R(|a-b|)(U-V)$；其余放置的源权为零，$a=b$ 时同侧也无权。横向、法向因子对这两种放置相同且非负。若留下同侧项，(4) 恰是 $W_R(a+b)\ge W_R(|a-b|)$，故每组留下的和均非负。若使用分数权，则可对所有同侧项保留 $\min(1,W_R(d+2h)/W_R(d))$，其中原权为零者略去，结论仍成立。此处的匹配包含对共同平移的原窗加权，单独每个外侧面元仍可为负。

(4) 确实增加宏观宽度。光滑实紧支 $f_1$ 非零，其连续自相关在零处的二阶导数等于 $-\int |f_1'|^2<0$。经两阶中心差及一致 Riemann 和，存在固定 $\eta>0$，使离散自相关 $H_R$ 在 $|k|\le 2\eta R$ 严格凹。它关于零偶，故对 $m_0-\eta R\le d<m_0$ 和 $0<h\le m_0-d$，(4) 总成立。可取 $m_0-d\in[\eta R/2,\eta R]$，在一段原权严格正的磁端间隔上增加两片厚 $\asymp R$ 的外侧区。这个结论保持既定磁窗和接触，尚未下界整个内区的 Ward 系数。
