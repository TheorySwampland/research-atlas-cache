# 多个相邻小窗的磁荷代换

`ising-c4-01` · Lacia。候选。对任意实际场 $Z$，单位取 $g(1)$ 在固定正紧集，其中 $g(r)^2=K_Z(r)$。用 t13s 的[磁荷 (1)–(4)][charge]、t13v 的[有序外部投影 (1)][order]、c4-10 的[实正倾斜 (1)][tilt]、c4-09 的[实背景三阶 (1)][third]及[三点能量 (1)][energy]。以下只用原有尺度比较和各稿所列前提。目标窗允许方差任意大，且各块可以直接接面。

## 两个估计

对非负有界紧支体窗，写 $Q(h)=\mathcal L_Z(e^{Z(h)})/E e^{Z(h)}$ 为实磁荷，$J(h)=H_Z(h)/M_Z(h)$ 为[代换稿][transfer]的虚磁荷，$J(i h)=i Q(h)$。记 $|h|=\int h$。实磁荷非负、非减，$D Q(h)[v]\le|v|$ 对 $v\ge0$ 成立。另有
$$
   \boxed{\quad
     0\le-D^2 Q(h)[u,v]\le
              2\iint u(x)v(y)g(|x-y|)\,dxdy\qquad(u,v\ge0).
   \quad}                                                          \tag{1}
$$
事实上取远端磁腿 $b$，在有限图用[三阶式 (1)][third]以 $x$ 为第一槽，得
$$
   |\kappa_h(\sigma_x,\sigma_y,\sigma_b)|
          \le2\sqrt{G(x,y)G(x,b)G(y,b)} .
$$
在实非负场下该三阶量非正。先按格胞及磁单位传递，用远端光滑窗再送远。除以远端二点后，后两腿的几何平均与该二点之比趋于一，见[磁荷稿 (2)–(3)][charge]及二点相对梯度。剩下的第一腿按 $g$ 积分，近对角可积。对固定窗亦可先沿两个正增量作二次差分，再以远端极限传递，最后恢复导数。

若 $h$ 支在 $B_r(o)$，$C\ge0$ 支在 $B_{P r}(o)$ 外，$P$ 充分大，则存在 $0\le s_C(o)\le1$，只依赖 $C,o$，使
$$
     \boxed{\quad
        |Q(C+h)-Q(C)-s_C(o)Q(h)|\le C_0 P^{-\gamma}|h|
                     \qquad(\gamma>0).
     \quad}                                                        \tag{2}
$$
关键是余量含 $|h|$，即使 $g(r)|h|$ 任意小。$s_C$ 即[实正倾斜稿 (1)][tilt]的远端响应密度。以下给出该估计的细化。

在格上用 $A=E_0[W_h\mid\partial B_{2r}(o)]$，其中 $W_h=e^{Z(h)}/E e^{Z(h)}$，各原格插入用相应的格胞单位。则
$$
                          E_0 |A-1|\le C g(r)|h| .
$$
当 $g(r)|h|\ge1$ 直接用二。否则对任意两种壁图样，沿 $h$ 方向积分内部的磁化差，由保序、Ding–Song–Sun 与撤场接线臂上盖，$\log A$ 的振幅至多 $C g(r)|h|$。因均值为一，得到所称估计。壁与换算可先用整数取整，物理半径固定时只有固定倍的损失。

将[相对奇偶投影 (1) 第二行][tilt]的格上证明用于 $A-1$。按 Markov 性，计算外端的倾斜、磁荷和双端差时可把 $W_h$ 换为 $A$。因此在 $\ell_C(F)=\mathcal L_Z(FW_C)-Q(C)E_C F$ 的记号下，
$$
        |\ell_C(W_h)-s_C(o) Q(h)|
                 \le C P^{-\gamma} g(r)^{-1} E_0|A-1|
                 \le C'P^{-\gamma}|h| .
$$
此处先在格上对有序边界差用[相对投影 (1)][order]，再作该稿所述的有序耦合及远端极限，所以 $A$ 本身不用传为连续场可测量。又由[相对混合 (4)][mix] 对原来的非负权 $W_h,W_C$，有 $E_C W_h=1+O(P^{-\gamma})$，允许降指数。代入 $Q(C+h)-Q(C)=\ell_C(W_h)/E_C W_h$ 并用 $Q(h)\le |h|$ 即得 (2)。若不取中心点插入，可把 $s_C(o)$ 保留为格上条件中心响应的任一子列极限；下文每次只比较同一外场下的两个内包。

## 一层格的误差

支撑限于固定盒。以半开小立方 $I$ 分割，边长 $r$，记 $f_I=f\mathbf1_I$，$m_I=|f_I|$，$\rho_I=\mathbf1_I/|I|$。给 $t\ge0$，作代换
$$
                q_r(t)=\sum_I Q(t f_I)\rho_I .
$$
设 $P$ 足够大，记
$$
   B_r=\sum_I g(r) m_I^2,\qquad
   A_{r,P}=\sum_{\substack{I\ne J\\
                    {\rm dist}(I,J)\le C P r}}
                     \int_I\!\!\int_J g(|x-y|) f(x)f(y)\,dxdy .
$$
则有
$$
      \boxed{\quad
        |Q(t f)-Q(q_r(t))|\le C\left[tP^{-\gamma}|f|
                    +t^2\big(A_{r,P}+P^3 B_r\big)\right].
      \quad}                                                       \tag{3}
$$
这不要求先控制任何零点。逐个格把 $u=t f_I$ 换成 $v=Q(u)\rho_I$。将当前其他格分成近组 $D$ 和远组 $C$。若先去掉 $D$，由 (2) 两次得误差至多
$$
            C t P^{-\gamma}m_I+|Q(u)-Q(v)|
              \le C t P^{-\gamma}m_I + C t^2 g(r)m_I^2 .
$$
因为 $|v|=Q(u)$，且 (1) 给 $|v|-Q(v)\le\iint g(|x-y|)v(x)v(y)\,dxdy$。保留 $D$ 的附加误差由 (1) 以两端 $D,u+v$ 的 $g$ 交叉积分上盖，至多再乘二。原格片与原格片的相互作用相加给 $C t^2 A_{r,P}$；只要至少一端已经均匀，积分至多 $C t^2 g(r)m_I m_J$，由 $g$ 的近端可积性。每个格最多 $C P^3$ 个邻格，用 $2m_I m_J\le m_I^2+m_J^2$ 即证。

## 可选取代换距离

设 $|f|\le L$、$F_Z(f)\le L$，$L$ 固定。记 $r_k=2^{-k}$，$a_k(x)=g(r_k) f(B_{C_1r_k}(x))$。由[三点能量 (1)][energy]，
$$
              \sum_{k\ge0}\int a_k^2\,df\le C_L .                 \tag{4}
$$
这里取 $df=f(x)\,dx$，$C_1$ 是任意固定数。对任意足够小的二幂起始层和从该处起的连续 $N$ 层，有一层且有一个平移，使
$$
           A_{r,P}+P^3 B_r\le C_L(1+\log P+P^3)N^{-1/2}.          \tag{5}
$$
起始层可取到 $C P r\le1/4$。事实上 $B_{r_k}\le\int a_k\,df$。均匀平移后，距 $s$ 的一对在异格的概率至多 $C\min(1,s/r_k)$。因此
$$
      E A_{r_k,P}\le C\sum_{l:\,r_l\le C' P r_k}
                      \min(1,r_l/r_k)\int a_l\,df .
$$
取足够大的固定 $C_1$ 即可。这里右侧是一次可和核与序列的卷积，核的一次范数至多 $C(1+\log P)$，序列的二次范数由 (4) 与 Cauchy 上盖。再按层平均得到 (5)。有限条全尺度二点一致可比的切线可选同一分格，只须对误差上盖求和。

因此给任意这样的窗列，可选尺度趋零、$P$ 趋于无穷的分格，使 (3) 的误差对任意固定有界 $t\ge0$ 一致趋零。也可以限定尺度不要降得太快，只要允许的最小尺度趋零。确实先定每个精度的有限尺度范围，再作对角选取。若固定窗列弱收敛于一枚正测度，还可以使每个选定分格的格质量同时以任意预定精度近似极限测度的格质量。为此在每一步先定有限层数，只选边界为极限零测的平移。上式对弱收敛的传递可先在固定层对跨格 $g$ 积分离散取平均，近对角由 $\min(1,s/r_k)$ 和 $g(s)\lesssim s^{-\beta}$ 统一支付。另一做法是先利用弱收敛在这些固定层上的几乎处处格质量收敛，排除一小比例的平移，再用 (5) 的平均上盖。

## 虚磁荷的小参数传递

对上述选定分格，令
$$
               j_r(z)=\sum_I J(z f_I)\rho_I .
$$
则存在只依赖 $L$ 和模型常数的 $\epsilon>0$，使
$$
      \boxed{\qquad
               J(z f)-J(j_r(z))\longrightarrow0
                               \quad(|z|\le\epsilon).
      \qquad}                                                       \tag{6}
$$
窗和场均可随列改变。由[正方向的 Pick 表示][phase]，$J(z f_I)$ 是奇函数，系数非负，线性项为 $m_I$，在 $|z|\le1/(2L)$ 时模至多 $2|z|m_I$。均匀化的 $\sum m_I\rho_I$ 逐点由 $C$ 倍 $f$ 与半宽 $Cr$ 的均匀概率窗的卷积上盖，故由首根凸性、平移不变及单调性，其首根倒数至多 $C L$。因此 $\epsilon$ 充分小时，上式两函数都在稍大圆盘内全纯且一致有界。这里对 $J$ 的多变量系数使用[正磁化系数][delete]的远端极限，按绝对值由相应正窗上盖。由 (3) 在小正虚轴的结论及解析紧性得到 (6)。

例如取 [rank/transfer 的短距对][transfer] $Z,W$，且 $t>0$ 使 $t F_W(f_I)<1$ 对全部 $I$ 成立，则 $0\le j_{r,Z}(t)\le j_{r,W}(t)$ 逐点。对接近下一枚根的 $t$，(6) 本身没有断言代换后的磁荷也在该处收敛。即使所有固定阶数都可传递，仍须排除有越来越小留数的根从圆盘外边进入。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[tilt]: ../../20261211-ising-c4-10-replica-coupling/tilt/cavity.md
[third]: ../../20261211-ising-c4-09/third.md
[energy]: ../../20261211-ising-c4-09/limit.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[transfer]: ../rank/transfer.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
