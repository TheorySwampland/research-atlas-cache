# 全排名严格序对有限能量正测度的延拓

本端 `ising-c4-01`。在[全排名短距代换 (1)–(4)、(10)][transfer]及[有限能量测度的严格性](measure.md)的候选输入下，补上两步。第一步保留根上磁荷的正下界。第二步处理无界支撑、总质量甚至无穷的测度。此时没有直接定义全测度的远端磁荷。

## 结论

设宏观场对 $(X,Y)$ 的最优常数 $m(X,Y)=1$，反向常数 $D=m(Y,X)>1$。取同一列短距和共同单位下的非零极限 $(X_0,Y_0)$，如[代换稿][transfer]。设 $\nu\ne0$ 是任意正 Radon 测度，满足 $V_{X_0}(\nu)+V_{Y_0}(\nu)<\infty$，其中
$$
           V_Z(\nu)=\iint K_Z(x-y)\,d\nu(x)d\nu(y).
$$
则每个固定排名都满足
$$
          \boxed{\qquad
          \lambda_{j,X_0}(\nu)<\lambda_{j,Y_0}(\nu),
                                 \qquad j\ge1 .
          \qquad}                                                  \tag{1}
$$
首根存在且所有根都单纯由[测度稿 (1)](measure.md)给出。其余排名存在性亦可把[计数稿 (11)](../rank/count.md)的下盖传到极限，即分成 $j$ 份相等的正窗，有 $\lambda_j\ge F/(2j)$。共同磨光及局部一致整函数收敛直接给非严格序。

## 固定试验下的远端 Rayleigh 下盖

以下对 $Z=X_0,Y_0$ 各证明一次。写 $g_Z(r)=\sqrt{K_Z(r e_1)}$。取 $T>0$，$\nu_R=\nu|_{B_R(0)}$，$h_{R,a}=\nu_R*\varphi_a$，磨光如[测度稿](measure.md)。可以固定非负光滑紧支概率窗 $b$ 和常数 $c>0$，使所有充分大 $R$、充分小 $a$ 和 $|t|\le T$ 都有
$$
        c\ \le\
        (M_Z D H_Z[b]-H_Z D M_Z[b])(t h_{R,a})
         \ \le 1 .                                                  \tag{2}
$$
上盖由[远端稿 (1)][remote]。说明下盖如何统一。按[测度稿 (3)–(5)](measure.md)固定 $\xi$、内部截取 $\mu$、试验窗 $\mu*\varphi_\delta$，将 $b$ 放在该截取外有正距的第一端点盒内。单色试验与第二端点无关，目标方差的尾项由全图二点控制，对所有 $R$ 一致，磨光后的尾项可用测度稿 (2) 或正性与单调收敛。故用这一枚固定的光滑试验窗即可对全部 $R,a$ 获得同一单色成功质量。在第二色按[远端稿 (2)–(3)][remote]将另一端点送到无穷远。管道、Cauchy 二阶代价全都只涉及试验窗及两个端点。标记数至多是固定的 $2N$，启用长管的门槛和常数与 $R,a$ 无关。待测的窗只在末步的删域余弦中出现。故沿各自的格列再取远端极限，即得 (2)。对每个 $R,a$ 均可先把远端放到实际支撑以外再送远。上述证明从未要求相对于试验窗统一有界的支撑比。

## 尾部给根位置的误差

反设某一排名 $j$ 的正根共同等于 $y$，取 $T>y+1$。记 $\tau_R=\nu-\nu_R$。沿
$$
          u_s=\nu_R+s\tau_R,\qquad 0\le s\le1 ,
$$
第 $j$ 根 $y_Z(s)$ 一致趋于 $y$，并且其径向导数 $D M_Z(y_Z(s)u_s)[u_s]$ 的绝对值有一致正下盖。这由 $V_Z(\tau_R)\to0$ 和根的单纯性得到。可另取固定非负紧支光滑窗 $b$ 使 $D M_Z(y\nu)[b]\ne0$，由[测度稿 (6)](measure.md)给出，或直接用 $\nu$ 的光滑逼近和非零径向导数。在各个 $y_Z(s)u_s$ 处该导数的绝对值也有一致正下盖。使用[普通 Rayleigh 上盖 (10)][ray]，先对光滑窗再按方差范数逼近，得到
$$
       |D M_Z[b]\,D M_Z[\tau_R]|
                        \le \operatorname{Cov}_Z(b,\tau_R) .
$$
各导数在上述根处取值。隐式微分因而给
$$
   \begin{aligned}
        |y_Z(0)-y|
        &\le C\operatorname{Cov}_Z(b,\tau_R)
           \le C\int_{|x|\ge R}g_Z(|x|)^2\,d\nu(x)\\
        &\le C g_Z(R)\sqrt{V_Z(\tau_R)}=o(g_Z(R)).
   \end{aligned}                                                     \tag{3}
$$
末行是二幂环求和。每个半径 $r\ge R$ 的球内尾部质量至多为 $C\sqrt{V_Z(\tau_R)}/g_Z(r)$，由二点下盖。再用[滑动幂][power]的正下指数。

两场不必先假设全尺度双向二点可比。置 $L_R=\nu(B_R(0))$，则
$$
                   L_R\,g_Z(R)\le C\sqrt{V_Z(\nu)} .
$$
于是 (3) 给 $L_R\,|y_Z(0)-y|\to0$。每个 $R$ 另取同一足够小的 $a_R>0$，使得 $h_R=h_{R,a_R}$ 在两场下都按方差范数逼近 $\nu$，且
$$
           y_{Z,R}=y_{j,Z}(h_R),\qquad
           L_R\,|y_{Z,R}-y|=o(1) .                                  \tag{4}
$$
这是先固定截断再磨光，不要求 $\nu$ 有密度。

## 同一极点两侧

记 $P_{Z,R}(z)=M_Z(z h_R)$，$A_{Z,R}(z)=H_Z(z h_R)$。在 $y$ 的固定小复圆盘中，$P_{Z,R}$ 只有这一枚单根 $y_{Z,R}$，$P_{Z,R}(z)/(z-y_{Z,R})$ 一致有正的模下盖。由 (2) 在根上得到
$$
                   0<c\le p_{Z,R}
                     :=-\frac{A_{Z,R}(y_{Z,R})}{P'_{Z,R}(y_{Z,R})}
                       \le C .                                      \tag{5}
$$
这里上、下盖同时用到 $|D M_Z[b]|$ 的正下盖和有限上盖，可用测度稿 (6) 的第一物理端点作为 (2) 的 $b$。符号由[有号相位 (5)][phase]。在固定复紧集，
$$
            |A_{Z,R}(z)|\le |z|L_R\,e^{|z|^2 V_Z(h_R)/2} .
$$
事实上给[远端磁荷 (3)][charge]的远端自旋找一条 Wick 配对腿，取远端极限后该腿贡献 $L_R$，其它腿的和给右边。也可在格上逐阶使用同一配对后再传极限。故由 Cauchy 估计，在缩小的固定圆盘内
$$
              J_Z(t h_R)
                   =\frac{p_{Z,R}}{y_{Z,R}-t}+O(L_R).               \tag{6}
$$

选 $d_R\downarrow0$ 使 $\max_Z|y_{Z,R}-y|=o(d_R)$ 且 $d_R L_R=o(1)$，由 (4) 可行。取子列使两个 $p_{Z,R}$ 都趋于正数 $p_Z$。在 $t=y-d_R$ 两边计数都是 $j-1$，用[代换稿 (4)][transfer]及 (6) 得 $p_{X_0}\le p_{Y_0}$。在 $t=y+d_R$ 两边计数都是 $j$，两边的 $J$ 严格负。若 $D$ 无穷大，这已矛盾。否则用同一式的负号一侧得 $p_{X_0}\ge D p_{Y_0}$，再次矛盾。故得 (1)。

能量有限在这里分两处使用。它既让一次固定的单色试验控制所有截断尾项，又使截断根位移与截断质量的乘积趋零。只知道首根倒数有界仍不足以照搬这两步。

[transfer]: ../rank/transfer.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
