# 调平两端后保留量与损失量必须反序

Lacia，ising-05。接[镜根互易性 (1)–(6)](reciprocal.md)、[两份小窗的近点估计](lobe.md)、[单站格差传递](site.md)及其候选输入。这里不先要求任一反号响应的互易性。条件判据只问两个非负方向量在交换端点时会不会严格反序。

## 两种磁化

对任一实际切线、紧支光滑非负面源 $f$、互异且在其支撑外的两点 $x,y$，令
$$
 \begin{gathered}
       m_f(x)=E_f X(x),\qquad
       v_f(x)=\int |x-q|^2 f(q) K_f(x,q)\,d^2q,\\
       A_f(x,y)=-\int |x-q|^2 f(q)\partial_y K_f(x,q)\,d^2q,\qquad
       H_f(x,y)=v_f(x)m_f(y)-A_f(x,y).
 \end{gathered}                                                      \tag{1}
$$
$K_f$ 是[实面源下两根的法向二点](../../20261211-conformal-locality/choice/magnetic/pressure.md)，$\partial_y$ 表对面源在 $y$ 的变分，不是位置偏导。均按[互易性稿](reciprocal.md#变分与连通矩)的格差、微分和连续版本读。对 $x$ 到 $q$ 的镜根，$H$ 读删图后 $y$ 处的磁化，$A$ 读相对完整图的磁化损失，二者都按同一份倾斜后根权及 $|x-q|^2 f(q)$ 积分。因此 $A,H$ 都非负。写 $\Delta A=A_f(x,y)-A_f(y,x)$，$\Delta H$ 同理。

若实际切线 $X$ 无尺度律，则存在一枚这样的 $f$ 和一对 $x,y$，同时有
$$
 \boxed{\qquad
     v_f(x)m_f(y)=v_f(y)m_f(x),\qquad
            \Delta A=-\Delta H\ne0 .
       \qquad}                                                      \tag{2}
$$
因而只须证明对全体几何有 $\Delta A\cdot\Delta H\ge0$，甚至只对两总量相等时证明。还可把两点取在同一枚任意小的开盘内，允许源依赖它们。这里不宣称源可离这枚开盘保持正距。

## 单极旁边的一份弱扰动

取 $K(r)$ 为径向二点，$\eta(r)=-r K'(r)/K(r)$。由分离导数及滑动幂，$\eta$ 在一对正数之间。固定 $\epsilon\downarrow0$ 的一列使 $\eta(\epsilon)\to\eta_*$。在 $x$ 旁取一枚非负光滑窗 $u_\epsilon$，支在离 $x$ 距离 $\epsilon(1+o(1))$ 的小环上，并使
$$
        \int K(|x-q|)u_\epsilon(q)\,d^2q=1,\qquad
        \|\xi(u_\epsilon)\|_2\longrightarrow0 .                    \tag{3}
$$
具体取沿一个固定方向偏移 $\epsilon$，再放半径 $\epsilon/|\log\epsilon|$ 的固定非负概率模板，最后按首式归一。总质量与 $1/K(\epsilon)$ 可比，二次范数至多 $C|\log\epsilon|^\beta/g_X(\epsilon)$，其中 $g_X^2=K$。$\eta$ 的对数导数有界，故在该支撑上 $\eta(|x-q|)\to\eta_*$ 一致。

令 $f'=f+b u_\epsilon$，$b$ 在任意固定非负紧段内，则在该列上一致有
$$
 \boxed{\begin{aligned}
     (m_{f'}(x),v_{f'}(x))&=(m_f(x)+b,\ v_f(x)+b\eta_*)+o(1),\\
     (m_{f'}(y),v_{f'}(y))&=(m_f(y),v_f(y))+o(1),\\
     A_{f'}(x,y)&=A_f(x,y)+o(1),\qquad
     A_{f'}(y,x)=A_f(y,x)+o(1).
 \end{aligned}}                                                     \tag{4}
$$
关键是只保留一份极点磁腿收到的线性响应，连通的损失不会收到这一项。

### 磁化

令 $U=\xi(u_\epsilon)$、$Y=\xi(f)$。$E e^{Y+bU}\to E e^Y$，由 (3) 和 Wick 指数矩即可。$\langle X(x)e^{Y+bU}\rangle$ 展开后，含至少两枚 $U$ 的项之和为 $o(1)$。用非负 Wick 上盖，若极点磁腿同 $U$ 配对，代价为一，剩余至少一枚 $U$ 须同 $Y$ 或 $U$ 配对，给 $o(1)$。若极点同 $Y$ 配对，更有该小量。整个指数和可直接用 Gaussian 有源配对和上盖。一次项由
$$
            \langle X(x) U e^Y\rangle\longrightarrow E e^Y
$$
给出。确实两枚近点磁腿用半径 $c\epsilon$ 的分离小壳替代，除以 $K(\epsilon)$ 后上确界有界，按内外相对混合对给定远端 $e^Y$ 即得。对于 $y$ 腿另有 $\langle X(y)U\rangle=o(1)$，故一次项亦趋零。

### 已有源位置的根

写
$$
 N_{a q}(B)=
      \langle \partial_3 X(a)\,\partial_3 X(q)\,B\rangle
$$
为两份法向插入，先对互异面磁点的单项式读，再作指数和。由[单流删除](../../20261211-conformal-locality/choice/magnetic/delete.md)，对非负系数的磁单项式有
$0\le N_{a q}(B)\le K_0(a,q)E B$。即便 $q$ 在窗内也可按[逐边上盖](../../20261211-conformal-locality/choice/magnetic/planar.md)传递。这给
$$
      K_{f'}(a,q)=K_f(a,q)+o(1)K_0(a,q)
$$
对两端分离的每一对一致成立，因为指数和中多出的每项含 $U$。

当 $q\in\operatorname{supp} f$，在 $N_{xq}(X(y)e^{Y+bU})$ 中，一次及更高次 $U$ 由 $y$ 的上述 Wick 上盖均可去掉。所以 $\partial_yK_{f'}(x,q)$ 趋旧值。对 $N_{yq}(X(x)e^{Y+bU})$，二次及更高次 $U$ 可略，一次项满足
$$
        \int |y-q|^2 f(q) N_{yq}(X(x)U e^Y)\,d^2q
                \longrightarrow
        \int |y-q|^2 f(q) N_{yq}(e^Y)\,d^2q .
$$
先固定普通磁标签及 $q$，在几乎处处互异的构形上，两枚法向腿和其余每枚磁腿都能取远离 $x$ 的固定壳代表，故用与磁化相同的两近点相对混合。再积分时的共同上盖由 $K_0(y,q)$ 乘其余普通磁腿的 Wick 上盖给出。$x$ 附近的腿若互配已归一，若配远腿只用共同常数。指数尾同样可去。归一后，这一份额外 $b K_f(y,q)$ 恰与 $K_{f'}(y,q)m_{f'}(x)$ 中新增的一次磁化抵消。于是原有位置上两个方向的 $A$ 都趋旧值。

### 新增位置的根

$|x-q|\asymp\epsilon$ 时，对 $B=e^Y$ 或 $X(y)e^Y$，
$$
          N_{x q}(B)=K_0(x,q)\,[E B+o(1)] .
$$
两处法向导数的壳上确界乘积至多 $C\epsilon^{-2}K(\epsilon)$，与 $K_0(x,q)$ 可比。其它读数离 $x$ 有正距，$y$ 可取固定壳，故内外相对混合给一致误差。再加 $bU$ 的指数项按 $K_0(x,q)$ 乘余腿 Wick 控制，有 $o(1)$ 的相对尺度误差，如上一节。故对新增根
$$
       K_{f'}(x,q)=K_0(x,q)[1+o(1)],\qquad
            |\partial_y K_{f'}(x,q)|=o(1)K_0(x,q).
$$
乘 $b|x-q|^2u_\epsilon(q)$ 积分，按 (3) 得 $v$ 的增量 $b\eta_*+o(1)$ 与 $A$ 的增量 $o(1)$。反方向 $|y-q|$ 离零，$K_{f'}(y,q)$ 及 $\partial_x K_{f'}(y,q)$ 在尺度一有共同上盖，后一项用 $0\le-\partial_x K_{f'}(y,q)\le K_0(y,q)m_{f'}(x)$。乘小窗总质量后都消失。证完 (4)。

## 选择近邻两端并调平

若 $v_f(x)=\eta_* m_f(x)$ 对所有非负 $f$ 和外点 $x$ 成立，则[单源稿两份损失比](ray.md#两条不同的损失比)的证明或 t13v 逐槽判据使 $X$ 有尺度律。故可选一枚 $f_0$ 和一个离其支撑正距的开盘，使
$$
               W_x=v_{f_0}(x)-\eta_*m_{f_0}(x)
$$
在盘内处处有同一严格符号。先取子盘，再平移整个构形，可使该子盘落在指定小盘内。

现在要求在此小盘中选 $x,y$，并保持同侧符号，还要 $\Delta A\ne0$。若无尺度律，按[互易性稿 (4)–(6)](reciprocal.md)，至少一个阶数的两槽差在本条切线上不恒为零。该差在全体互异面点上实解析。因此在所取开盘内选两槽，其余点在另一个互隔的开盘内，也能使差非零。按互易性稿从正源系数到逐点的论证反用，得到一枚支在后一盘的非负窗 $g$，使该处 $\Delta A_g\ne0$。沿 $f_s=(1-s)f_0+s g$，交换差为实解析函数，因各实参数处有正配分、指数矩允许局部延拓。因此可取充分小正 $s$，使两处 $W_x,W_y$ 对新源 $f=f_s$ 仍同侧而 $\Delta A_f\ne0$。此处取值允许相同，但不允许其中之一为零。

记 $P_f=v_f(x)m_f(y)-v_f(y)m_f(x)$。若已为零即证 (2)。否则在 $x$ 旁加 (3) 的窗给
$$
               P_{f+b u_\epsilon}=P_f-bW_y+o(1) .
$$
在 $y$ 旁加对应窗给 $P_f+bW_x+o(1)$。可任选使斜率方向正确的一处，在一个固定有限 $b$ 段上使两端严格反号。其间 $\Delta A$ 由 (4) 一致保持原来的严格符号。连续性给一枚固定充分小的窗和一次精确相等，得到 (2)。

## 原格口径

按[互易性原式 (1)](reciprocal.md#一个原格判据)，另记
$$
     H_R(x,y;f)=\sum_z |x-z|^2 h_z E_h[T_xT_z\sigma_y].
$$
对任何非负光滑紧支 $f$ 避开 $0,e_1$，取端点 $0,R e_1$。以 $\Delta$ 表交换差，则在前述输入和 07 排漂移下，以下条件与完整 Comparator C 等价，
$$
    \boxed{\quad
        \liminf_{R\to\infty}
           \frac{\Delta H_R\,\Delta A_R}{g_R^4}\ge0 .
           \quad}                                                   \tag{6}
$$
若 C 失败，将 (2) 的两点经相似变换放到 $0,e_1$，同时换切线及场单位，按[单站稿末节](site.md#任意一处已足够)的源换算，所有 $A,H$ 同乘一个正因子。两项格差沿相应生成列分别除以 $g_R^2$ 趋于其连续值，(6) 严格失败。此时既可有 $\Delta H_R+\Delta A_R=o(g_R^2)$，又可要求在选定的一段窄窗振幅中调到格上精确相等。后一说法用前节给出严格反号的两个振幅值，格上连续插值，任意收敛振幅子列的传递由同一指数上盖保持，故 $\Delta A_R$ 仍有严格余量。若原来的 $P_f$ 已为零，先在 $x$ 旁加一份固定充分窄的窗，使 $P_f$ 非零，$\Delta A_f$ 及两份 $W$ 符号都不改，再用 $y$ 旁的第二份窄窗即可。反向 C 成立时 $\Delta A_R/g_R^2\to0$，且 $v_f=2d m_f$，两边总量之差同阶消失，故 (6) 成立。

**缺口。** 没有证明这两个正量之差必同序。逐方向的正性只保证 $A,H$ 各自非负。
