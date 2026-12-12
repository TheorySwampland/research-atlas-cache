# 一般光滑剖面的局部推进

在单条实际切线上，采用[反向零旋转 (1)–(9)](turn.md)、[质量矩形 (1)–(5)](box.md)、[双楔代表 (1)–(9)](twin.md)、[双磁软输出 (1)](../light/vertex.md)、08 的[局部推进荷 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)及其候选前提。仍取有正距的两横窗和它们的中心化真空波 $Z$。下文只用局部推进和局部平移对严格类空的两点积的作用，亦可与 t16x 的[各自仿射式 (5)–(8)](../../20261211-ising-kac-fold/mirror/tilt.md)比较。

## 结论

[反向零旋转 (1)](turn.md)及该页的[内部无端点差式 (9)](turn.md#内部表达)可改用**任意**实 $g\in C_c^\infty(\mathbb R)$，不要求 $g'$ 避开两个横窗或 $\int g=0$。取
$$
       l(y)=y g(y)-2\int_{-\infty}^y g(r)\,dr.
$$
沿用该稿的 $\xi$、热时 $0<\epsilon\le1$，有
$$
 \boxed{\quad
     \left|\left\langle
               \big([N,H_g]-[a,H_l]\big)\xi,e^{-\epsilon a}Z
                              \right\rangle\right|
                               \le C_\xi\epsilon^\gamma
       \quad}                                                       \tag{1}
$$
其中 $\gamma>0$ 可减小。配对按[反向零旋转 (2)](turn.md)展开。两个横窗取固定紧盒后，常数对 $g$ 只需有限阶导数及其支撑盒。允许作复线性组合。

若 $l$ 未紧支，在 02 [双代表 (5)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#法向磨光)所用的半流等式中先把 $l$ 乘大截断。固定薄层宽度 $\delta$，平移荷端由 $b$ 上盖和概率表示强收敛。另一端只读 $l'$，截断后的导数在横向二次范数收敛；真空波的连续性见 07 [两种截断 (4)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#两种截断)。于是先撤大截断再开始双代表计算，余下的局部流中 $l'$ 仍紧支。另加常数原函数只会多出 $[a,b]=0$。

因此只须处理[反向零旋转 (7)](turn.md#局部推进流)中的
$$
           P_\delta
              =\int\lambda_\delta(u)\omega(v/L)\,v\, g'(Y)
                                     T_{vv}(u,v,Y)\,du\,dv\,dY ,
         \qquad    L=d_0/\delta .
$$
这里 $Y$ 表积分横坐标。$d_0>0$ 足够小，$\omega$ 支在 $[-2,2]$，在 $[-1,1]$ 为一。$\lambda_\delta=\delta^{-1}\lambda(u/\delta)$，支在 $|u|<\delta$，取共同 Gevrey 上盖。$x_0=A_{0,\delta}\Omega$ 为同页的移动截断代表，$D'_\delta\Omega=x_\delta$ 为反侧代表。它们均中心化。

## 交换子的读法

对任意实双磁窗 $\eta=f\otimes h$ 写 $Z_\eta=B_\eta\Omega$，$B_\eta$ 已中心化。对实光滑紧支应力涂抹 $P$ 定义
$$
       \mathcal C_\eta(P)=\langle P x_0,Z_\eta\rangle
                           -\langle A_{0,\delta}Z_\eta,P\Omega\rangle .
                                                                    \tag{2}
$$
这是 $\langle x_0,[P,B_\eta]\Omega\rangle$ 的型。可按照[双楔稿 (7)](twin.md#局部流的配对)先用真面的共同等时近似单位。也可以先在两磁点处各取光滑小体窗，再在固定 $\delta$ 下送回原点。后一取法只须在 $\langle P x_0,B_\eta\Omega\rangle$ 和 $\langle B_\eta x_0,P\Omega\rangle$ 中取平移光滑测试，用[类空点对的多项式能量上盖](../light/vertex.md#固定能带及两种次序)逐带求和。$A_{0,\delta}$ 严格类空，故两种读法一致。若 $P$ 与整个两点集类空，(2) 恰为零。

$P_\delta\Omega$ 满足[反向零旋转 (6)](turn.md#远尾与一次旋转)的估计，与 $A_{0,\delta}Z_\eta$ 配对已有 $O(\delta^\gamma)$。所以只需证明 $\mathcal C_\eta(P_\delta)=O(\delta^\gamma)$。以下下标及横窗权可先取实值，最后再作线性组合。

## 常数片的两个局部荷

取 $\chi_1,\chi_2$ 为两横窗的互不相交光滑邻域截断，在各自的稍小邻域恒一。以下 $d_0$ 取得充分小。将 $P_\delta$ 中的 $g'$ 换为 $\chi_i$，记作 $P_\delta[\chi_i]$。则
$$
                        \mathcal C_\eta(P_\delta[\chi_i])
                                           =O(\delta^\gamma).       \tag{3}
$$
确实，置 $V=v\partial_v-u\partial_u,\ U=\partial_u$，令 $J^\mu_X=T^\mu{}_\nu X^\nu$。两流均守恒，且
$$
             v T_{vv}=J^u_V+u J^u_U,\qquad
             J^v_V=v T_{uv}-u T_{uu},\qquad J^v_U=T_{uu}.
$$
对第一流用 $p=0$，第二流用 $p=1$。写 $s_p(u)=\int_{-\infty}^u r^p\lambda_\delta(r)\,dr$，$m_p=s_p(+\infty)$，$|m_p|\le C\delta^p$。另取普通时间 $t=(u+v)/\sqrt2$ 上的光滑阶跃 $\vartheta(t)$，跃迁支在很小的固定邻域 $|t|<c_0$。在这两流中将 $d s_p$ 换成 $m_p\,d\vartheta$，差按守恒和分部积分为
$$
     -\int(s_p-m_p\vartheta)
        \big[\omega(v/L)\chi_i'(Y)J^Y_X
              +L^{-1}\omega'(v/L)\chi_i(Y)J^v_X\big]\,du\,dv\,dY .   \tag{4}
$$
原函数差乘两个截断后紧支。第一项与两横窗严格类空。若 $uv>0$ 且原函数差不为零，必有 $|u|\le\delta$ 或 $|t|\le c_0$，故 $2uv\le \max(4d_0,c_0^2)$，令其小于 $\chi_i'$ 到两横窗距离的平方即可。

(4) 的第二项支在 $L\le |v|\le 2L$，称为帽沿。对正片可在 $u/\delta$ 乘一份在 $[0,1]$ 邻域恒一、支在 $(-2,2)$ 的光滑截断，负片取反向，因为所去部分与两磁点严格类空。在 $u=\delta u',\ v=v'/\delta$ 下，体积元不变，$T_{uv}$ 的权不变，$T_{uu}$ 的权为 $\delta^{-2}$。$V$ 项中 $\omega'/L$ 的 $\delta$ 同 $v$ 的逆幂或 $u$ 乘 $\delta^{-2}$ 抵消。$U$ 项中还有 $s_1-m_1\vartheta=O(\delta)$。故截后的两片真空波均按[反向零旋转 (6)](turn.md#远尾与一次旋转)有普通范数上盖及 $a\lesssim1/\delta,\ b\lesssim\delta$ 以外的任意幂尾。这也可直接由新坐标的固定光滑紧支应力窗得出。正片与 $D'_\delta$ 交换，负片与 $A_{0,\delta}$ 交换；负片在 $u<-\delta$ 的多余部分原函数差为零，正片同理。按同页 (7) 的帽沿计算，(2) 两项各自为 $O(\delta^\gamma)$。

余下的普通时间流只需在两磁点的薄因果邻域读取。$\chi_i\omega$ 在对应的一枚为一，另一枚为零。08 的[磁窗荷 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)给定点处的刚性微分。可先在两磁点取独立的小体窗使支撑严格类空，局部流与一枚交换，对另一枚用该稿 (2)；平移荷就是同一证明中常速度的情形。用固定能带矩阵元及其坐标导数的多项式能量上盖去磨光即可。$V$ 在 $u=v=0$ 为零，故第一流的贡献严格为零。$U$ 给一枚端点法向导数，与 $x_0$ 配对一致有界，因为 $x_0$ 有共同的任意固定阶平移图上盖。而 $m_1=O(\delta)$。这证明 (3)。

## 变系数的横向小片

令 $q=g'$。$q(1-\chi_1-\chi_2)$ 所给的流与两磁点类空。故只须处理
$$
 \mathcal C_{f\otimes h}(P_\delta[\chi_1 q])
          -\mathcal C_{(q f)\otimes h}(P_\delta[\chi_1])
                                                                    \tag{5}
$$
及另一枚端点的相同表达。被减项已由 (3) 控制。以下只对第一端写出证明。

把 $v$ 划为中心 $|v|\le C\delta$ 和二幂尺度 $|v|\asymp T$ 的段，$\delta\le T\le C L$，中心也标为 $T=\delta$。每个分割函数在 $v/T$ 上有共同光滑紧支上盖。令
$$
                         r=\sqrt{\delta T}.
$$
取 $d_0$ 小，使全部 $r$ 均小于固定的两窗及邻域余量。对每一段单独将 $f$ 按尺度 $r$ 作有界重叠的光滑分割 $f=\sum_i f_i$，各片支在 $|y-y_i|\le r$。有 $\sum_i\|f_i\|_2\le C r^{-1/2}\|f\|_2$，各固定阶导数只损失 $r^{-1}$ 的固定幂。

对 $f_i$ 而言，若 $|Y-y_i|>C_1 r$，则该段薄流与第一磁窗严格类空，因为 $2|uv|\le C r^2$；第二磁窗与 $\operatorname{supp}\chi_1$ 内的流原已类空。因此在 (5) 的两项都可以加上
$\chi_{i,r}(Y)=\chi((Y-y_i)/r)$，其中 $\chi$ 在 $[-C_1,C_1]$ 邻域为一，紧支，$\chi_1$ 在各新增支撑上恒一。再把 $q(y_i)$ 的两份贡献抵消，所余是两类 (2)。

* 第一类取磁窗 $f_i\otimes h$，流的横窗为 $\chi_{i,r}(Y)(q(Y)-q(y_i))$。
* 第二类取磁窗 $r^{-1}(q-q(y_i))f_i\otimes h$，流的横窗为 $r\chi_{i,r}(Y)$，并带负号。

故磁窗的二次范数费用至多 $C\|f_i\|_2\|h\|_2$，流的横窗在 $Y=y_i+rY'$ 的坐标中为 $r$ 乘共同有界的光滑紧支窗。由于 (5) 先按同一端点系数 $q(y)$ 扣除，分割尺度随 $T$ 改变不会改变 (3) 中的被减项。

## 每段的范数及求和

任一所述流 $P$ 按 $v$ 正负取两片。中心段用在 $|v|<\delta$ 过渡的光滑分割，故每片仍有相同尺度估计。对整段或任一片的真空波 $w$ 有
$$
      \|w\|\le C r,\qquad
      \|\mathbf1_{\{a>U/\delta\ {\rm 或}\ b>U/T\}}w\|
                  \le C_n r U^{-n}\qquad(U\ge1).                    \tag{6}
$$
确实 $T_{vv}$ 的振幅为 $b^2$ 乘原始偏振，$v$ 窗含一次 $v$，其变换为 $O_n(T^2(1+Tb)^{-n})$。横窗变换为 $O_n(r^2(1+r|k|)^{-n})$。法向窗给 $(1+\delta a)^{-n}$。在 $db\,dk\,d\rho_j(M)/b$ 取 $B_0=Tb,\ k'=rk$，并用 $\rho_j([0,L_0])\le C L_0$，则 $\delta a=((rM)^2+k'^2)/(2B_0)$。于是横向和质量积分合计至多损失 $C r^{-2}$，正好得到 (6) 的平方。$B_0$ 在零端有 $(T b)^4$，且两种动量尾都可任意增幂。

在 (2) 第一项，正片用 $x_\delta=D'_\delta\Omega$ 和正片流交换，负片用 $A_{0,\delta}$。$D'_\delta$ 可再取与 $A_{0,\delta}$ 同样的推进参数截断，记为 $D'_{0,\delta}$。后者支撑在开对楔中，因为它是原正侧紧截断支撑绕 $(4\delta,-4\delta)$ 的模反射，核另有固定虚移。$A_{0,\delta}$ 在正楔内。固定阶图上每次截断的损失为任意幂小，所有小片和求和只付 $\delta^{-1}$ 的固定幂，故这些损失可合并舍去。如此 (2) 的每一项只需将 (6) 的波与 $C Z_{\eta_i}$ 配对，其中 $C$ 可取 $A_{0,\delta}$、其伴随、$D'_{0,\delta}$ 的伴随。对这三者使用[质量矩形 (1)](box.md)及[双磁软输出 (1)](../light/vertex.md)时先在实推进参数上逐点作，几何费用仅随参数指数增长，由 Gaussian 支付。均值及翻号条件在每个参数均保留。

对于 $U=1,2,4,\ldots$ 用矩形 $a\le U/\delta,\ b\le U/T$，即取
$$
                   d=U/T,\qquad D=U^2/r^2 .
$$
固定 $\delta_+<s_0<1/4$。[质量矩形稿 (1) 及末节](box.md)给 $P_{d,D} C Z_{\eta_i}$ 的范数上盖为 $C U^{2s_0}r^{-2s_0}\|f_i\|_2\|h\|_2$，也包含 $d>1$ 的情形。输出真空已从 (6) 的应力波排除。对 $U$ 各档利用 (6) 求和，再对 $i$ 用二次范数的上盖，得单个 $T$ 段在 (5) 中至多
$$
                         C r^{1/2-2s_0}.                             \tag{7}
$$
这给小 $r$ 段的严格增益。

对较大 $r$，用[双磁软输出 (1)](../light/vertex.md)。磁窗的固定有限阶费用连同片数，至多 $C r^{-m}$，$m$ 可增大。吸收 $D$ 的固定幂及 $U$ 快降，得第二个上盖
$$
                          C r^{-m}(\delta/r^2)^\theta,
                              \qquad\theta>0 .                     \tag{8}
$$
实际只在 $T=r^2/\delta\ge1$ 时使用。若 $U/T>1$，对这些更高的 $U$ 在 (6) 增加任意幂，按 (7) 的证明补足所需的 $T^{-\theta}$ 即可。

选 $0<\kappa<1/2$ 充分小使 $\theta-\kappa(m+2\theta)>0$。在 $r\le\delta^\kappa$ 求和 (7)，在 $r>\delta^\kappa$ 求和 (8)，两者都有 $\delta$ 的严格正幂上盖。可保留有限阶 $g$ 半范数及原有界测试的多项式费用。故 (5) 为 $O(\delta^\gamma)$，从而 $\mathcal C_\eta(P_\delta)$ 及 $\langle P_\delta x_0,Z\rangle$ 都有该界。

## 内部式的末项

将这个估计代入[反向零旋转 (7)–(8)](turn.md#局部推进流)，其后的热截断及应力测试逼近不变，证 (1)。为读取其内部式 (9)，还要扣 $iG_{g'}B$。对 $\xi_e(b)=q_d(\log b-x_0)\psi$，虽然 $G_{g'}\zeta$ 未必为零，但
$$
           \langle G_{g'}B \xi_e,Z\rangle=0 .
$$
这由 $Z$ 与 $G_{g'}$ 的截面都不依赖 $b$，且 $\int_0^\infty b\partial_b q_d(\log b-x_0)\,db/b=0$ 得出。换热截断时的误差仍有 $\epsilon$ 的严格正幂，按[反向零旋转末节](turn.md#内部表达)即可。因此该页 (9) 对本页全部 $g$ 成立。
