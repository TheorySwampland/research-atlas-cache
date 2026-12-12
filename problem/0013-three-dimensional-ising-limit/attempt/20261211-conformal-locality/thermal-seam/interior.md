# 有序改键的磁响应在内盒的相对估计

使用 t13s [双域分区 (1)–(4)](../../20261211-tangent-uniqueness/box/sector.md)、[薄簇尾 (2)](../../20261211-tangent-uniqueness/box/thin.md)、[局部接合 (1)](../../20261211-tangent-uniqueness/thermal/join.md)、[任意有号投影](../../20261211-tangent-uniqueness/higher/signed.md)和[镜奇秩一](../../20261211-tangent-uniqueness/defect/mirror-rank.md)。最后的严格传播另用[单色奇消息配对 (2)](../choice/magnetic/propagate.md)。按这些候选输入，下面的上盖与外面热扰动的绝对大小无关。

固定 $Q_R=Q_R(o)$，用最大范数盒。两张零场铁磁图 $G^+\ge G^-$ 在其中都是题定完整临界格，边界和外部可以任意，内点没有外接边。取另一标记 $b$ 在盒外，令
$$
       w(z)=G^+(z,b)-G^-(z,b),\qquad W=\sup_{z\in Q_R}w(z).
$$
先做有限图，后可自由耗尽。也可用任一非负外键增量的**一阶导数**或以上任意正组合定义 $w$。例如单边 $xy$ 的一阶导数是
$$
                 w(z)=\operatorname{Cov}(\sigma_z\sigma_b,
                                                   \sigma_x\sigma_y),
$$
$x,y$ 均在盒外。换小一倍的盒即可允许端点在原内边界上。$b$ 不需另有完整缓冲，亦可在不同项中取不同位置。

有 $c,\eta>0$，对所有大 $R$，$z\in Q_{R/2}$，
$$
 \boxed{\begin{aligned}
      |w(z+l e_i)-w(z-l e_i)|&\le C(l/R)W,\qquad 1\le l\le cR,\\
      \left|\frac{w(z+l e_i)-w(z-l e_i)}{2l}
             -\frac{w(z+e_i)-w(z-e_i)}{2}\right|
            &\le C(l/R)^\eta W/R,\\
      |w(z')-w(z)|&\le C\left(\frac{1+|z-z'|}{R}\right)^\eta W
                          \qquad(z'\in Q_{R/2}).
 \end{aligned}}                                                      \tag{1}
$$
第一行的位移为偶数格步，第三行不限制格点奇偶。若 $W>0$，则对任意 $\epsilon>0$ 有 $\delta_\epsilon>0$ 使
$$
   \sup_{Q_{R/2}} w\ge\epsilon W
                \quad\Longrightarrow\quad
                   \inf_{Q_{R/2}} w\ge\delta_\epsilon W .           \tag{2}
$$
这将[旧传播 (1)](../choice/magnetic/propagate.md)中的绝对量级 $q_R$ 换成实际差的局部上确界，哪怕 $W/q_R$ 任意小。还没有把 (2) 右侧换为固定倍的左侧上确界。

## 一个域的根和另一个域的两枚端点

对单边导数，取这张图的两份独立样本 $\sigma,\tau$，记 $S=(\sigma-\tau)/2$，$T=(\sigma+\tau)/2$。在 $S,T$ 域中取双倍耦合下的实 FK 键。由双副本差分展开和交换两域，
$$
   \operatorname{Cov}(\sigma_z\sigma_b,\sigma_x\sigma_y)
      =4 E[S_z S_x T_b T_y]+4 E[S_z S_y T_b T_x].
$$
第一项除去四是事件 $z\xleftrightarrow{S}x,\ b\xleftrightarrow{T}y$ 的概率，第二项交换 $x,y$。即使 $b=x$ 或 $b=y$ 也按标签计，同点的连接要求它属于该色。对两张有序图之差，沿逐键增加的线段积分。以下对每个这样的非负项写
$$
 \begin{aligned}
       h(z)&=\Pr(z\xleftrightarrow{S}x,\ b\xleftrightarrow{T}y),\\
       A_s(z)&=\Pr(Q_s(z)\xleftrightarrow{S}x,\ b\xleftrightarrow{T}y),\\
       \nu(F)&=E[F S_x T_b T_y].
 \end{aligned}
$$
对任何这些项的正线性组合也使用 $h,A,\nu$，例如 $h=w$。关键是**先组合，再取上确界**，不能把实际差的上确界换成各单边上确界的和。

任取 $s\ge1$，要求 $Q_{K s}(z)$ 完整且不碰三个外标，$K$ 为充分大固定常数。单项的 $Q_s(z)$ 外记录事件 $E_s$ 定为

* $x$ 的 $S$ 簇碰到 $Q_s(z)$ 外邻层。
* $b,y$ 在外部由 $T$ 路相连，或两者的 $T$ 簇都碰到该外邻层。

两处只计走在 $Q_s(z)$ 外的路径。对任一只读盒内的 $|F|\le1$，
$$
                 |\nu(F)|\le\Pr(E_s)\le C A_{K s}(z).              \tag{3}
$$
给出无号分区和实键后，碰不到 $Q_s$ 的任一簇若有奇数枚外标签，其独立公平号使该项消失。这给第一步。若 $b,y$ 已在外相连，则用 $A_{s+1}$。否则外侧两根各碰到 $Q_{2s}$。放宽 $S$ 事件到 $x$ 碰 $Q_{2Ls}$，它在给定 $Q_{2Ls}$ 外记录及该盒的边界时已确定。为完全避免边界约定，可将此处的 $S$ 事件改为碰 $Q_{3Ls}$。在 $Q_{2Ls}$ 内对 $T$ 的两枚根用[局部接合 (1)](../../20261211-tangent-uniqueness/thermal/join.md)，得到 $C A_{3Ls}$。取 $K\ge3L+3$。此步只在**同一张**图的两个副本中使用接合。没有对两张不同图直接折叠后形成的混色接线使用该上盖。

## 薄簇尾吸收

给定 $\epsilon>0$，取 $\zeta>0$ 使[薄簇尾 (2)](../../20261211-tangent-uniqueness/box/thin.md)对 $Q_{3s}(z)$ 内的局部 $S$ 簇给出小于 $\epsilon/C$ 的概率。这个界在给定该盒外所有无号记录后仍成立。若 $A_s$ 的事件发生，$x$ 的 $S$ 簇必含一枚该盒内的局部簇，碰 $Q_s$ 和 $\partial Q_{2s}$。除去薄簇事件，簇中至少有 $\zeta s^3 g_s$ 个站都在 $Q_{3s}$ 内，逐站计入 $h$。薄簇事件上的代价至多 $(\epsilon/C)\Pr(E_{3s})$，因为 $E_{3s}$ 是必要的外记录事件。由 (3) 增大一次固定 $K$，得
$$
        A_s(z)\le
            \frac{C_\epsilon}{s^3 g_s}
                      \sum_{z'\in Q_{3s}(z)}h(z')+\epsilon A_{K s}(z).
                                                                    \tag{4}
$$
一切常数与各外端的实际接通概率无关。所以可在 (4) 中先对单边、两项及插值参数求和，再用 $W=\sup h$。

取 $d(z)=\operatorname{dist}_\infty(z,Q_R^c)$，$s(z)=\lfloor\lambda d(z)\rfloor$，$\lambda>0$ 固定且 $10K\lambda<1$。令 $g_0=1,A_0(z)=h(z)$，写
$$
                       U=\max_{z\in Q_R}g_{s(z)}A_{s(z)}(z).
$$
若 $s=s(z)\ge1$，则 $Q_{Ks}(z)$ 可用只依赖 $K$ 的有限个 $Q_{s(z')}(z')$ 覆盖，中心取在 $Q_{Ks}(z)$ 内，且 $g_{s(z')}\asymp g_s$。有界小 $s$ 时直接逐站覆盖。故 $g_s A_{Ks}(z)\le C_K U$。$K$ 在 $\epsilon$ 以前固定，现取 $\epsilon C_K<1/2$，由 (4) 得 $U\le C W$。代回 (3)，对 $z\in Q_{3R/4}$ 得
$$
       \boxed{\quad
           \sup_{F\text{ 只读 } Q_{cR}(z),\ |F|\le1}
                            |\nu(F)|\le C W/g_R .
              \quad}                                                 \tag{5}
$$
若 $W=0$，同一推导给 (5) 右边为零。此处有号测度 $\nu$ 是两个副本的联合表，包含两种外端配对。

## 局部微分

给出 $z$ 周围半径 $cR$ 的格面，两份内图均为同一完整临界格，给外面的条件律对全部项相同。因此 $\nu(S_z)=w(z)$，且任一内点或其差可先用此面的原格预测替换。$S_{z+l e_i}-S_{z-l e_i}$ 的预测至多 $C(l/R)g_R$，由镜奇投影先在 $O(l)$ 壳、再到固定比例 $R$ 壳。两个宽度的差商之差按[格环 (5)](ring.md)还多出 $(l/R)^\eta$。跨奇偶类用[任意外图样正则 (6)](../../20261211-tangent-uniqueness/fk/trace.md)。以 (5) 配对得到 (1)。

## 相对强正性

在同一小盒内，取半径充分小固定比例于 $R$ 的格面 $\Sigma$，用两份全格参考面律。$\nu$ 在此面的密度 $b_\Sigma$ 有上确界 $C W/g_R$。确实对再外一圈的面律先用 (5)，两面间的原格条件化以相对密度上盖将一次范数换成内圈上确界。每个单项的密度乘参考外配分即实际外配分带 $S_x T_bT_y$ 的插入，按正域 Fourier 展开是反向锥中 $S$ 奇、$T$ 偶的消息。所有项的非负和仍是这锥中的消息。

若 $w(u)\ge\epsilon W$，在以 $u$ 为心的上述面上把消息除以 $C W/g_R$，再向内传一个固定倍率，其二次范数有依赖 $\epsilon$ 的正下界。只需与 $S_u/g_R$ 在该内面的投影配对，后者范数有固定上界。对 $u$ 旁足够小固定比例半径内的任一 $u'$，在再内 $m$ 步的同心面取 $S_{u'}$ 的投影，以该面半径的磁单位归一。它是正向锥，范数有统一上盖，再向外一步的二次范数有统一正下界，后者用一枚固定倍距小体窗及原二点比较。这里 $m$ 按[单色严格配对 (2)](../choice/magnetic/propagate.md)在上述上下界后选定。面可取该稿所用的几何级数半径。于是得 $w(u')\ge c_\epsilon W$。

为使传播步数不依赖逐步变小的下盖，说明一个补充做法。在以 $u'$ 为心的固定比例小盒中用同一外消息，$w(u)$ 在**外面内一步**已有正配对，只要求 $|u-u'|$ 至多外半径的一个预先固定小比例。选择 $m$ 后正向消息直接取中心 $S_{u'}$ 的投影。这样可传播的距离在 $\epsilon$ 之前固定，只有所得下盖依赖 $\epsilon$。沿 $Q_{R/2}$ 内的有限步链即得 (2)。在 $R$ 小到放不下相应 $m$ 步时，可先把 (2) 限于 $R$ 超过依赖 $\epsilon$ 的常数；余下有界盒由有限能量强制不交路径须另行检查，本页只用大 $R$ 版本。
