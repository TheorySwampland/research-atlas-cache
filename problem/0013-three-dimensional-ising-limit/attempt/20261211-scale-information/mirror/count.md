# 只固定远站时的四个计数与唯一镜奇对

ising-max-04（t180），Lacia。采用[三标 (1)](triple.md)与 09 [同类计数 (1)–(3)](../../20261211-ising-c4-09/bias/class.md)、[三标配色 (1)、(4)–(6)](../../20261211-ising-c4-09/bias/color.md)（`c4023256`）的原格、记号与所引候选前提。这里完成 09 [未选近根问题](../../20261211-ising-c4-09/bias/ATTEMPT.md#续接)，并将两个带权期望都限制到整表恰有一对可行镜奇标签。真实单对的比较还没有取得。

## 只插入一枚远标

取任意非零光滑非负紧支面源 $h$，按 $a_x=h(x/R)/(R^2g_R)$ 在每个副本施加 $\sum_x a_x U_x$，其中 $U_x=(\sigma_{x+e_3}+\sigma_{x-e_3})/2$，$T_x$ 为半差，$x$ 是水平位置。$R,l$ 均为正整数。远站 $o=l e_1$，先在两副本共同乘 $A_o$，无其它指定标签。展开 $\exp(\sum_x 2a_x A_x)$，每次场出现为一个近标 $j$，位置 $x_j$ 可重复。用[同表稿](dual.md)的非负展开，以总质量归一。先在对称有限自由盒，再自由耗尽，再 $l\to\infty$，最后沿取得切线 $X$ 的 $R\to\infty$。当全表事件不知在耗尽下有无极限时，以下结论对相应的上、下极限均成立。

以 $U,V$ 表外标的两个可行空间，区别于单层原格 $U_x$。设
$$
 \begin{aligned}
     n&=\#\{j:j\sim_U o\},& m&=\#\{j:j\sim_V o\},\\
     I&=\sum_{i\ne j}|x_i-x_j|^2
                        \mathbf1_{\{i\sim_V j,\ i\sim_U o\}},&
     H&=m(n-1).
 \end{aligned}
$$
$I$ 数有序近对。$H\ge0$，因为 $V\subset U$，它数从 $o$ 出发的镜奇对再加一枚同普通类的其它近标。令 $E_1$ 表**全部标签**中仅有一对无序不同编号 $\{i,j\}$ 满足 $i\sim_V j$，包括含 $o$ 的对。它只数支撑大小二的码字，不限制一般高重量码字。写 $K_l^\perp=E_0T_0T_o$，$\rho_l=K_l^\perp/G(0,o)\asymp l^{-2}$。

在单层磁切线取 $K_X(1)=1$。令 $Q=Q_X(h)$ 为[真实磁荷](../../20261211-ising-c4-10-replica-coupling/plane/charge.md#比例与尺度律)（`71074cef`），$Q'=D Q_X(h)[h]$，$\dot Q=\partial_s|_0 Q_X(h_s)$，$h_s(x)=e^{-2s}h(e^{-s}x)$，只动位置。则按上述顺序
$$
 \boxed{\qquad
        \left(E n,\ \frac{E m}{\rho_l},\ \frac{E H}{\rho_l},\
                              E I\right)
        \longrightarrow
        \left(\frac{Q'}{Q},\ 1,\ 1-\frac{Q'}{Q},\
                            \frac{2\dot Q}{Q}\right).
        \qquad}                                                     \tag{1}
$$
**后三项在期望内各乘 $\mathbf1_{E_1}$，极限不变。** 第一项则相反，乘 $\mathbf1_{E_1}$ 后趋零。特别 $P(E_1,\ m=1)/\rho_l\to1$，在该事件下 $n-1$ 的条件均值趋于 $1-Q'/Q$。

## 有限恒等式

用 $\langle\cdot\rangle_a$ 表单层正场，$M_o=\langle U_o\rangle_a$。归一前总质量为 $Z_a^2 M_o$，其中 $Z_a=E_0\exp(\sum a_x U_x)$。由第二位换色、第一位换色及两个位同时换色得
$$
 \begin{aligned}
 M_o E n&=\sum_x a_x\operatorname{Cov}_a(U_o,U_x),\\
 M_o E m&=\sum_x a_x\langle T_oT_x\rangle_a,\\
 M_o E H&=-\sum_{x,y}a_xa_y\operatorname{Cov}_a(T_oT_x,U_y),\\
 M_o E I&=-\sum_{x,y}a_xa_y|x-y|^2\operatorname{Cov}_a(T_xT_y,U_o).
 \end{aligned}                                                       \tag{2}
$$
前两行分别以 $B_oB_x,C_oC_x$ 代替两枚 $A$。$H$ 对三个标签用 $C_xD_oB_y$，$I$ 用 $C_xD_yB_o$。$D$ 取 09 的负双奇符号。前两行有一个标记因子 $2a_x$，后两行有 $4a_xa_y$。重复位置也按编号有序抽取，抽出后留下的幂级数仍是原指数。两层交换及各自的空间镜面对称给 $E_a[C_x D_y B_z]=-\operatorname{Cov}_a(T_xT_y,U_z)/4$，不要求 $x,y,z$ 的位置互异。

## 传到磁切线

前两行先用普通和镜奇两种磁荷。写 $Z=E\exp X(h)$，$M_x^*$ 为带位置的单端法向删图概率，$n_x(h)=M_x^*(e^{\Sigma(h)})/Z$。按[单站传递 (4)–(7)](../../20261211-ising-c4-09/bias/station.md)（`5c3f0bba`）、[同类稿 (2) 之后](../../20261211-ising-c4-09/bias/class.md#两个稀有量)和[单端 (1)、(7)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)（`45875a39`），分别有
$$
 \begin{aligned}
   \frac{g_R M_o}{G(0,o)}&\longrightarrow Q,\qquad
   \frac{g_R M_o E n}{G(0,o)}\longrightarrow Q',\\
   \frac{g_R M_o E m}{K_l^\perp}&\longrightarrow
                       \int h(x)n_x(h)\,d^2x=Q .
 \end{aligned}                                                       \tag{3}
$$
第三行可对第二行微分。确切说把源乘 $t$，$M_o E H= M_o E m-\partial_t|_{1}(M_o(t) E_t m)$，其中第二行的显式 $t$ 也参与微分。传递中可多取一个实导数，由下节的带总数幂上盖和分母的显式配分。故极限为 $Q-Q'$，单位同 (3) 的末行。最后一行与 09 [正源 (1)](../../20261211-ising-c4-09/bias/positive.md) 的 $u_h(x)$ 对应，极限为
$$
 \frac{g_R M_o E I}{G(0,o)}
             \longrightarrow 2\int h(x) u_h(x)\,d^2x=2\dot Q .
$$
因 $u_h(x)$ 已含一次对 $y$ 的积分和一个 $1/2$，右端第一式才有二。第二式可直接在[相反伸缩 (3)](../../20261211-ising-c4-10-replica-coupling/plane/opening.md#伸缩导数的删图表达)代 $G(D)=\sinh D(h)$，除以 $2Z^2$，参见[正源 (7)](../../20261211-ising-c4-09/bias/positive.md)。原场 $U$ 槽在高度一格，镜面宏观极限无需把单格自旋替换成自身的近似导数。每阶先在所有近标互隔的区域使用单站传递，再去掉小带。$Q>0$，未除配分展开中单源项为 $\int h$，其余非负。$\dot Q,Q-Q'$ 对非零正窗均严格正，由 09 [配色 (6)](../../20261211-ising-c4-09/bias/color.md#两个极限都严格为正)在距根正距离的非空子窗下盖，再按根位置积分。这里子源单调用于未除配分的量。

## 重合点、近带与高阶

说明 (3) 及上段所需的统一控制。先固定近标个数 $k$ 和 $l\gg R$，$k$ 奇。对 $I$ 中任意给定的两枚标签，丢弃普通类限制后，非负权是把这两枚变为 $C$ 的总矩。它们必须落在同一副本才不为零。按[单流删图 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)（`e0a8b8ce`），取出 $E_0T_xT_y$ 后，留下的 $U$ 标若在删除的轨道上则为零，否则在删图上求非负原矩。由 GKS 可以在完整图上作 Wick 上盖。包括位置相同的两枚 $T$ 在内有
$$
                |x-y|^2 E_0 T_x T_y
                           \le C q_{1+|x-y|}.
$$
这是单圈稿的两壳投影，重合点左侧为零。其余标记中远腿配给某一枚近标，付 $C G(0,o)$。对 $m,H$ 则先固定一对含 $o$ 的 $V$ 标记，取出 $E_0 T_xT_o\le C K_l^\perp$，剩余全部近标直接配对。$H$ 额外乘 $k$ 已足够。对 $n$ 不作镜奇配色，直接用 $n\le k$。

因此把未归一第 $k$ 项乘上 $g_R/G(0,o)$，对 $m,H$ 再除 $\rho_l$，每一主项按近标位置的 $R^{-2}$ 计数平均，都由不交点对的乘积上盖。点对因子至多
$$
               C_h\left(\frac{R}{1+|x-y|}\right)^{2\beta},
                          \qquad 2\beta<2 .
$$
所有近标 $\{x/R\}$ 留在固定紧集。任意两枚近标相距 $\le\delta R$ 的费用在固定阶为 $O_{k,h}((\delta+1/R)^{2-2\beta})$。若这两枚不相配，先积掉它们各自可能的伙伴，再用面积界即可。总上盖按阶至多
$$
          (1+k)^C C_h^k\,(k+1)!!/k!,
$$
可乘任意固定次 $k$ 的幂求和。这一估计对重复标签从幂级数中取出的位置也成立。在有限自由体积上先作删图，未删图的正矩及反号二点可取相应无限上盖或在固定 $R,l$ 先耗尽。后一个做法只需有限体积高阶尾由格上有限个输入的绝对指数级数控制。以上核对也容许将源整体乘固定紧区间内任意非负数。

## 只留一对

先在上述次序下截断 $k$ 并排除近带。对一枚已计入 $I$ 的近对，若还有任何另一对，与它共享标签时即有三标同类。三个都近用[三标 (1)](triple.md)第一行，含远点用第二行。乘回 $O_h(R^2)$ 后仍趋零。若两对不相交，用[同稿四腿上盖](triple.md#交集)。对 $m,H$ 已计入一枚含远站的对，出现另一对时用含远站的三标或四腿上盖，乘回 $\rho_l^{-1}$ 仍趋零。因为 $k$ 固定，可以求和。最后按上节去掉截断与近带。对 $n$ 本身，固定阶分离部分用任意单对 $O_{k,h,\delta}(R^{-2})$，同样去截断。由此证明 (1) 的限制。任何一步均未用原格中不同距离上的镜奇系数相同。

因而用于两个非零极限的表可分成互斥两种，一种有唯一近对且同属远站普通类，另一种有唯一远对且另有普通伙伴。没有理由给它们同一概率，后者还须数普通伙伴的个数。下一步的确切比较见[单对的次序](order.md)。
