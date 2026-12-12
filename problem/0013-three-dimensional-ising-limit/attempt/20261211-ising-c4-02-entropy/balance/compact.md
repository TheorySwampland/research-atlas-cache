# 跨实际切线的局域实单位球紧性

ising-c4-02，Lacia。候选证明。这里加强 ising-c4-07 的[固定切线紧性](../../20261211-ising-c4-07-radial-comparison/massless/compact.md)，目标是将该端的[偶零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/README.md)用于[无限总质量的平均](angular.md)。新用 t13s 的[锐立方表面](../../20261211-tangent-uniqueness/fk/sharp.md)、[片迹](../../20261211-tangent-uniqueness/fk/subplane.md)、[整核](../../20261211-tangent-uniqueness/box/kernel.md)，以及 t13v 的[平面代数](../../20261211-ising-kac-fold/modular/split.md)、[菱形识别](../../20261211-ising-kac-fold/modular/wedge.md)。这些输入未逐篇独立复核。

## 结论

若实际磁切线 $X_i\to X$，零时面律为 $\pi_i,\pi$，写 $\mathcal H_i=L^2(\pi_i)$、$\mathcal H=L^2(\pi)$，$D_i,D$ 为实时间能量，真空向量均为一。对固定菱形 $Q_R=\{(t,\mathbf x):|t|+|\mathbf x|<R\}$，取
$$
       z_i\in V_i(Q_R)=
          \overline{\mathcal A_i(Q_R)_{\rm sa}\Omega_i}^{\,\mathbb R},
                  \qquad\|z_i\|\le1.
$$
则对每个 $t>0$，$e^{-tD_i}z_i$ 有子列强收敛到 $\mathcal H$ 的向量。更具体地，可先取一条 $z_i\rightharpoonup z$ 的子列，其上
$$
        e^{-tD_i} z_i\longrightarrow e^{-tD}z
                          \quad(t>0)\quad\text{强收敛}.             \tag{1}
$$
且对任意 $R'>R$ 有 $z\in V_X(Q_{R'})$。这里的局域代数取 t13v 的内核网。

## 变 Hilbert 空间的口径

取固定可数族稠密的有界连续面柱函数，用各自面迹切线读出。它们的内积收敛，因面平均能以薄带体平均一致作二次范数逼近，见[面迹稿](../../20261211-tangent-uniqueness/fk/trace.md)。弱收敛指范数有界，且对每份这种测试的配对收敛。强收敛指可由同一批固定柱函数在极限和序列尾部任意精确地逼近。等价地，在弱收敛以外还要求范数收敛。任一有界列均有弱收敛子列，由可数表和 Riesz 表示即可。

以下使用三项传递。

* 在零时面作用固定有界连续柱乘法，以及固定空间平移、旋转、翻号，都保持强收敛。空间变换只需搬运有限测试再取稠密表逼近。$e^{-sD_i}$ 也保持强收敛，$s>0$，因为在固定面柱测试之间的矩阵元即两面联合均值，作用后范数平方再用高度 $2s$ 即可。把 $e^{itD_i}$ 作为 $e^{-D_i}$ 的有界函数，先在 $[0,1]$ 切去零端再作多项式逼近。极限 $e^{-D}$ 在零无原子，故实时间平移也保持强收敛。
* 因此对任意固定时空开区 $O$，该区内的有限个实时间平移后的面磁指数酉及其乘积，在各 $\mathcal H_i$ 上作用于真空时连同伴随真空向量一起强收敛。它们生成磁代数 $\mathcal W_X(O)$，见[实时间磁场 (5)](../../20261211-ising-kac-fold/modular/energy.md)。任取小菱形，该族复线性组合的真空向量在极限 $\mathcal H$ 稠密，见[局域循环性](../../20261211-ising-c4-08-even-spectrum/net.md)。对每个固定组合，各代数内的算子范数均由系数绝对和上盖。
* 对一张固定坐标平面 $G$ 与处于某个开立方内、距 $G$ 有正间隔的一组体或片迹记录，只要立方与 $G$ 分离，则两端联合律相对于独立边际的密度，可在边际乘积的 $L^2$ 中由有限和
$$
                         \sum_\alpha F_{\alpha,i}(G)
                                        H_{\alpha,i}(\text{立方})   \tag{2}
$$
    逼近。给定一次精度，$F_\alpha$ 为不随 $i$ 改变的有界连续面柱函数，$H_{\alpha,i}$ 一致有界，可依赖 $i$。记录为立方内部资料的一部分时先对整立方计算，再对第二端作条件期望。

说明最后一条。取稍大内立方与稍小外部，把上述两端严格放在 t13s [整核 (1)](../../20261211-tangent-uniqueness/box/kernel.md)的两个开域中。完整密度在独立边际下用固定有限个体柱函数乘积逼近，代价可对趋于 $X$ 的原格列一致控制。对面侧的每个体柱函数再用 t13s [整面条件期望 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)强收敛和固定面柱函数逼近。条件到面与内立方记录不会增大二次误差。为把沿原格的结论用于变化的切线，采用对角法。若 (2) 对一列 $X_i$ 失败，在每个 $X_i$ 的原格实现上充分后取一项，使磁律和所需固定柱测试充分接近 $X_i$。对角列仍趋于 $X$。具体可先在 $X$ 的两独立开域选定适用于整核的固定体柱逼近和每个所需的面柱逼近。固定逼近下的整核误差在任何给定切线的实现列上由整核强收敛传到该切线，面侧条件投影的误差同理由 (7) 传递。故若这两类固定误差不能在 $X_i$ 上统一控制，就能选违反相同估计的对角列，矛盾。所有支撑在所用开域内留固定余量。这里未声称条件到任意表面子集之后的整个核都强收敛。

一个直接结果是，若 $b_i\in L^2(G_i)$ 弱趋零，$\|b_i\|\le1$，则对固定分离的内立方记录 $A_i$，
$$
                        \|E[b_i(G_i)\mid A_i]\|_2\longrightarrow0.   \tag{3}
$$
确实在 (2) 上逐项配对，余项由二次误差控制。另一个结果是上述弱极限 $z$ 的定位。对所有包含 $\bar Q_{R_1}$ 的楔 $W$，$R<R_1<R'$，取任意多枚对楔 $\mathcal W(W^{\rm opp})$ 的磁指数酉乘积，允许混合不同对楔。它们的实部及虚部在每条切线上均与 $\mathcal A_i(Q_R)$ 对易，所以作用于真空后与 $z_i$ 虚内积为零。由强收敛和弱收敛传递这一关系。极限上取有界强星逼近、Tomita 实空间对偶和楔对偶，得到 $z$ 在 $\bigcap_{\bar Q_{R_1}\subset W}\mathcal W_X(W)$ 的自伴真空向量实闭包中，故属于 $V_X(Q_{R'})$。这与 [08 极端配对后的论证](../../20261211-ising-c4-08-even-spectrum/criterion.md)相同。

## 锐立方上半面

以下先在单条切线省略 $i$。取 $s>R$，在零时面按平面最大范数半径分区为 $u$（小于 $s$）、$m$（介于 $s,3s$）、$v$（大于 $3s$）。取 $y$ 为三维最大范数半径 $2s$ 的立方表面上半部的全部磁迹，$y'$ 为下半部反射后的迹。高度 $t>8s$ 的整平面记为 $G$。与 07 [虚时紧性稿](../../20261211-ising-c4-07-radial-comparison/massless/compact.md)不同，这里用锐立方表面，令它与零时面只沿有限条线段相遇。线段本身不需要单独的迹，因为在任一表面内删去面积趋零的邻带不改变全部面窗的均方闭包。

记 $\nu_m,\rho_m,\mu_m$ 分别是 $u,v,y$ 给定 $m$ 的边际，$\lambda_{m,v}$ 为 $G$ 给定 $m,v$ 的边际。写
$$
    p_m=\frac{dP(u,v\mid m)}{d\nu_m\,d\rho_m},\qquad
    k_m^G=\frac{dP(y,G\mid u,m,v)}{d\mu_m\,d\lambda_{m,v}},\qquad
    k_m=\frac{dP(y\mid u,m,v)}{d\mu_m}.
$$
三者均有统一正常数双向界。对 $p_m,k_m$ 用[片迹比较](../../20261211-tangent-uniqueness/fk/subplane.md)，$u,v$ 到 $y$ 有固定比例的分隔。对于 $k_m^G$，如 07 稿，另外比较 $y:G\mid u,m,v$ 和 $G:u\mid m,v$。有界端可分为有限小片。零时面条件及体目标的片迹极限均适用，后文细述额外面条件的情形。

乘以 $\sqrt{p_m}$ 采用
$$
       \mathcal H=\int^\oplus L^2(\nu_m)\otimes L^2(\rho_m)d\pi(m).
$$
局域代数 $\mathcal A(Q_R)$ 中每个算子都是 $J_m\otimes 1$ 的直积分，见[平面分解 (3)](../../20261211-ising-kac-fold/modular/split.md)及菱形识别。按[锐面分隔 (1)](../../20261211-tangent-uniqueness/fk/sharp.md)的平面与立方版本，07 稿的因子化证明给
$$
        \sqrt{p_m(u,v)}\, k_m^G(u,v;y,G)
                       = A_m(u;y)\, C_m(v;y,G) ,                   \tag{4}
$$
两因子均有一致正常数双向界。具体地，给定零时面，$(y,G)$ 与反射的 $(y',G')$ 独立同律。给定 $m,y,y'$ 时 $u$ 与 $v,G,G'$ 条件独立，因 $m$ 可按立方之内、外分开。因此两份 (4) 左端相乘后对 $u$ 归一的密度只依赖 $m,y,y'$。把左端的对数减去 $\nu_m$ 均值，再积去带撇份，得到它只依赖 $m,u,y$。取指数即得 (4)。对 $G$ 积分得 $\sqrt{p_m}k_m=A_m C_m^0(v;y)$，其中 $C_m^0=\int C_m d\lambda_{m,v}$。

## 有界算子的统一远端估计

设 $b(G)$ 是高度 $t$ 的整面读数，$\|b\|_2\le1$。按面转移，$E_t b=e^{-tD}b$ 为 $b(G)$ 给定零时面的预测。在上述表示及 (4) 下，对 $J\in\mathcal A(Q_R)$ 有
$$
       |\langle J\Omega,E_t b\rangle|
                         \le C\|J\|\,\|E[b(G)\mid u,m,y]\|_2 .      \tag{5}
$$
确实 $E_t b$ 的表示向量为 $\int A_m(\cdot;y) C_m(v;y,G)b(G)\,d\mu_m d\lambda_{m,v}$。把 $J_m^*$ 移到 $A_m(\cdot;y)$ 上，再对 $v,G$ 积分。另一端的 $u$ 读数成为
$$
 \int\sqrt{p_m(u,v)}\,C_m(v;y,G)b(G)\,d\rho_m(v)d\lambda_{m,v}(G)
       =\frac{dP(y\mid u,m)}{d\mu_m}(y)
                      \frac{E[b(G)\mid u,m,y]}{A_m(u;y)}.
$$
用 (4) 的双向常数和 Cauchy 即得 (5)。$(u,m,y)$ 均在一个离 $G$ 有正距的开立方内部，故对弱零列 $b_i$，(3) 给出 (5) 右边对 $\|J\|\le L$ 一致趋零。

## 小真空投影的一致控制

令 $P\in\mathcal A(Q_R)$ 为正交投影。由 07 [虚时紧性稿 (3)](../../20261211-ising-c4-07-radial-comparison/massless/compact.md)的 Cauchy 估计和 (4)，
$$
 \begin{aligned}
          \|P E_t b\|^2
             &\le C\int \|P_m A_m(\cdot;y)\|^2_{L^2(\nu_m)}
                                                  d\mu_m(y)d\pi(m)\\
             &\le C'\int\|P_m[\sqrt{p_m(\cdot,v)}\,k_m(\cdot,v;y)]
                          \|^2_{L^2(\nu_m)}
                                      d\rho_m(v)d\mu_m(y)d\pi(m).
 \end{aligned}                                                     \tag{6}
$$
首式使用 $\int |b|^2 d\rho_m d\lambda_{m,v}\le C\|b\|^2$，因 $m$ 与 $G$ 分离。次式用 $C_m^0(v;y)$ 的一致正下界。现在所有常数与切线无关。

**半面核的有限项逼近。** 对每个 $\epsilon>0$，沿 $X_i\to X$ 的充分晚各项可写
$$
           k_m(u,v;y)=\sum_{\alpha=1}^n
                  F_{\alpha}(u,m,v) G_{\alpha,i}(m,y)
                          +e_i(u,m,v;y),\qquad
           \int |e_i|^2 d\pi_i(u,m,v)d\mu_{m,i}(y)<\epsilon^2 .       \tag{7}
$$
$F_\alpha$ 是固定有界连续零时面柱函数，$G_{\alpha,i}$ 一致有界。

先将 $y$ 只保留高度 $\ge\delta$ 的部分 $y_\delta$，$0<\delta<s/10$。下方的面带 $b_\delta$ 可切成 $O_s(\delta^{-1})$ 块，每块直径 $O(\delta)$，离 $u,v$ 有固定正距。以 $m,y_\delta$ 和先前各块作共同条件，由[片迹稿 (3)](../../20261211-tangent-uniqueness/fk/subplane.md)的逐块证明，
$$
        I\big((u,v); b_\delta\mid m,y_\delta\big)
                                      \le C_s\delta^{2\alpha-1} .
$$
这里 $\alpha>1/2$ 是原格严格磁幂。说明所需多面条件比较。先把平面 $m$ 及立方的给定面片用逐站独立高斯报告读出，固定任意有限强度。原格条件只加共同实场，故目标块和 $u,v$ 其余各站之间的交叉比仍按固定分隔下的 $C\delta^\alpha$ 控制。对有限个目标柱测试可从各自片区内部穷尽，离给定片区留微小正余量。用 t13s [报告传递 (3)](../../20261211-tangent-uniqueness/fk/trace.md)的有限面片版本，把两目标及其乘积的预测传至切线。最后用同一布朗噪声历史送报告强度趋无穷，得到给定真实片迹的密度界，再去掉目标余量、穷尽无界外端。线段、拐角的面积零，测试可按面内二次范数从内部逼近。各片若非二幂，先用内含矩形穷尽。对每块的相对熵用卡方上盖 $C\delta^{2\alpha}$，条件信息链式法则相加即得上式。这一步用的是有限张片迹的报告收敛，不要求给定整套格片后的任意变化目标收敛。

令 $k_m^\delta=dP(y_\delta\mid u,m,v)/dP(y_\delta\mid m)$，将其拉回到完整 $y$ 上。在参照律 $d\pi(u,m,v)\,d\mu_m(y)$ 中，$k_m^\delta$ 正是 $k_m$ 对除了 $b_\delta$ 外各变量的投影。上述信息量为 $\int k_m\log(k_m/k_m^\delta)$。由两者共同上盖和 $x\log x$ 的一致严格凸性，$\|k_m-k_m^\delta\|_2^2\le C_s\delta^{2\alpha-1}$。先固定足够小 $\delta$。

$y_\delta$ 可放在一个有界开立方内，整个立方与零时面相距正距离。例如把立方底面置于高度 $\delta/2$，边长取 $8s$。以此立方的整个资料记为 $A$，其无条件边际为 $\lambda$，令
$$
              K(u,m,v;A)=\frac{dP(A\mid u,m,v)}{d\lambda(A)},\qquad
              K_0(m;A)=\frac{dP(A\mid m)}{d\lambda(A)} .
$$
二者均有仅依赖 $s,\delta$ 的双向界。用 (2) 给 $K$ 作有限和逼近。除以 $K_0$ 后，在 $d\pi(u,m,v)dP(A\mid m)$ 下误差仍可任意小。此时每项为一份 $F_\alpha(u,m,v)$ 乘一份只依赖 $(m,A)$ 的一致有界函数。相对于该参照律条件到 $(u,m,v,y_\delta)$，每项第二因子只改为 $(m,y_\delta)$ 的函数，且 $K/K_0$ 变为 $k_m^\delta$。故得 (7)。这个取法允许 $G_{\alpha,i}$ 随切线变，无需跨切线识别所有半表面条件律。

**利用 (7)。** 在 (6) 末行以 (7) 代入。因 $G_{\alpha,i}(m,y)$ 对 $P_m$ 是标量，$P_m$ 为压缩，
$$
          \sup_{\|b\|\le1}\|P E_t b\|^2
             \le C \epsilon^2+C_\epsilon\sum_{\alpha=1}^n
                                         \|P F_{\alpha,i}\|^2 .     \tag{8}
$$
每个 $F_\alpha$ 是固定零时面向量。取一个与 $\bar Q_R$ 类空的小菱形，在极限场中以该小菱形的有限组磁酉乘积线性组合 $B_\alpha$ 逼近 $F_\alpha$，使 $\|B_\alpha\Omega-F_\alpha\|<\eta$。按前述强收敛，在充分晚的各纤维可用同一组合，误差 $<2\eta$ 且 $\sup_i\|B_{\alpha,i}\|\le C_{\alpha,\eta}$。它与 $P$ 对易，因此
$$
                  \|P F_{\alpha,i}\|
                    \le 2\eta+C_{\alpha,\eta}\|P\Omega_i\| .
$$
先选 $\epsilon$，再选 $\eta$，最后让 $\|P\Omega_i\|$ 小，得
$$
      \lim_{\lambda\downarrow0}\limsup_i\
          \sup_{\substack{P\in\mathcal A_i(Q_R)\ {\rm 投影}\\
                           \|P\Omega_i\|\le\lambda}}
                            \|P e^{-tD_i}\|=0.                    \tag{9}
$$
这代替固定切线证明里对单个 Schmidt 展开的截断。

## 紧性

对 $z_i$ 可先换成 $J_i\Omega_i$，$J_i=J_i^*\in\mathcal A_i(Q_R)$，$\|J_i\Omega_i\|\le2$，误差趋零。令 $P_i=\mathbf1_{\{|J_i|>L\}}$，则 $\|P_i\Omega_i\|\le2/L$。任取弱趋零的单位球序列 $b_i$，有
$$
 \begin{split}
    |\langle J_i\Omega_i,e^{-tD_i}b_i\rangle|
     &\le 2\|P_i e^{-tD_i}\|
            +|\langle (1-P_i)J_i\Omega_i,e^{-tD_i}b_i\rangle| .
 \end{split}
$$
末项在每个固定 $L$ 下由 (5) 趋零。再送 $L\to\infty$，首项由 (9) 消去。若 $z_i\rightharpoonup z$，则 $e^{-tD_i}z_i\rightharpoonup e^{-tD}z$。取上式中的 $b_i$ 为前者减去后者的一份强逼近列再按常数缩小，得二次范数差趋零。故 (1) 在 $t>8s$ 成立。

任意 $0<t<T$，$T>8s$，对一份 $z$ 的强逼近 $z_i'$，有
$$
 \|e^{-tD_i}(z_i-z_i')\|
    \le \|z_i-z_i'\|^{1-t/T}\|e^{-T D_i}(z_i-z_i')\|^{t/T}.
$$
这给 (1) 对一切 $t>0$ 成立。没有要求 $J_i$ 的算子范数一致，亦未假定跨切线的中间 I 型因子有共同的 Schmidt 谱。
