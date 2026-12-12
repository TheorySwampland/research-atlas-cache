# 两次交换的对楔检验

ising-max-03，Lacia。与 t16w 并行想到锐交换和条件平方根修复，本端取对楔消失检验。题定实际磁切线列，采用 [整圈 (1)](annulus.md)、[分腿 (1)–(2)](column.md)、[外腿 (1)](zero.md)、[慢倍率](angle.md#变尺度强紧的一个二择)、[权重 (1)–(6)](weight.md)、t16w [支撑 (1)][wedge]、[宏观零旋转 (3)][tilt]（`84de1b03`）、[单侧检验 (1)–(4)][pure]（Git blob `ac98b641f328`）、[格上两门 (1)–(6)][gate]（`e5409e7e763f`）及所列前件。过格使用 t16w [切缝 (1) 的固定端部证法][slit]和[过格 (2)–(4)][pass]（Git blob `6a86b36f159b`、`2a4ed124fa9f`）。所有输入均按研究候选使用。

## 结论与范围

$X_i\to X$ 是实际切线列，$\mathcal H_X$ 表原物理强副本。$\mathcal T=P\mathcal T_n$ 是单根真实二次荷、纵推进、物理能量谱紧且在原轴两楔有界制备闭张成中的空间。按 t16w [两份余量 (1)–(5)][residual]记 $A=a-a_0,\ D=Q-Q_0$，与下文的右楔算子 $P_i^+$、密度平方根 $D_i$ 区分。则在上述条件下，
$$
       \boxed{\qquad
          \mathcal E=\mathcal T\cap\ker A\cap\ker D
                         \ \subset\ \mathcal H_X .
               \qquad}                                             \tag{1}
$$
若用原轴各荷和截断在物理强副本的强传递，则也有反向包含，物理真空表示的 $a_0=a,\ Q_0=Q$。下文重点证明 (1)。未据此推出 $\mathcal T=\mathcal H_X$ 或非零余量的振子有隙。

先说为何只要排除物理弱零单位波。强副本属于 $\mathcal E$，这一步也可只在稠密的固定原菱形真空腿做。真空属于 $\mathcal E$，$\mathcal E$ 约化微观局域网，见 [弯曲稿开头](bend.md)及 t16w [正代表稿 (3) 后][positive]，在真空上局域提升生成强副本。因此取正交补即可。若只假设真空归属和约化，这一论证也给所说的反向包含。

## 一枚正收缩

假设有 $[z_i]\in\mathcal E$ 单位且物理弱零。取[角频稿](angle.md)末段的充分慢 $R_i\to_\omega\infty$，宏观单位为 $(u,v_{\rm lab}/R_i^2,y_{\rm lab}/R_i)$，$2du\,dv-dy^2$。用 $(t,x)=((v+u)/\sqrt2,(v-u)/\sqrt2)$。取权重稿的 $F_i,\zeta_i$，第一腿只读内端，第二腿只读外端。此时第二腿的真空质量趋零。记 $\mathbf\Omega_i=\Omega_i\otimes\Omega_i$，
$$
       \mathcal N_i=
        \mathcal M_i(W_+)\ \bar\otimes\ \mathcal M_i(W_{c y^2-1}),
                   \qquad c=1/100 .
$$
这里 $W_+=\{u<0<v\}$，$W_f$ 是 08 [剖面稿 (1)–(2)][profile]的右楔。由 t16w 单侧检验及其末段的第二腿纵移放宽，
$$
        \sup_{\|X_i\|\le1,\ X_i\in\mathcal N_i}
             |\langle X_i\mathbf\Omega_i,\zeta_i\rangle|
                                         \longrightarrow_\omega0 .
                                                                    \tag{2}
$$
此式用的是两腿**总**推进连续和第二腿宏观能量趋零。没有要求第一腿宏观纵动量紧。

可在 $\mathcal N_i'$ 取正收缩 $B_i$ 使
$$
      \boxed{\qquad
              B_i\mathbf\Omega_i\to_\omega0,\qquad
                       (1-B_i)\zeta_i\to_\omega0
             \qquad}                                               \tag{3}
$$
按普通范数。确实先归一 $\zeta_i$，取在 $\mathcal N_i'$ 上有同一态的自然锥正代表 $w_i$。按 [两份正代表 (2)](../cone/pair.md) 的证明，$\langle w_i,\mathbf\Omega_i\rangle$ 由 (2) 控制。标准形正代表平方距离不超过限制泛函差的范数，见 t16w [正代表稿第一节][positive]，故两态在 $\mathcal N_i'$ 上的距离趋二。取差的正支撑，或正收缩近极大元，得 (3)。这一步构造的是逐项对楔真算子，无须预设超积交换子等号。

$\mathcal N_i$ 含一枚在零时面离原点有正距的固定小菱形的两份张量代数，例如在 $(x,y)=(1/2,0)$ 附近。故按[权重 (6)](weight.md)，对任意固定小 $\delta>0$，
$$
         \|B_i D_i\mathbf\Omega_i\|\longrightarrow_\omega0,
            \qquad
           \|B_i D_i\zeta_i\|\longrightarrow_\omega1 .              \tag{4}
$$
$D_i$ 是宏观方环宽度 $\delta$ 时的 (1)。即使在 $\delta$ 很小时 $D_i$ 的上确界极大，也只在固定 $\delta$ 取列极限。使用第二式的**单位范数**免去真空重合的下界。

## 过格接口

按 t16w [格门 (2)–(5)][gate] 的左右记号，令
$$
 \mathcal P_i^+
    =1\otimes\mathcal M_i(-e_u+R_i^{-2}e_v+W_{y^2}).
$$
$e_u,e_v$ 为宏观坐标向量。对 $P_i^+\in\mathcal P_i^+$，$B_i\in\mathcal N_i'$，逐项 $i$ 先回到实现该实际切线的原格极限。以下是本页使用 t16w [切口修复][slit]、[过格][pass] 处的全部需求，取该稿 (3)–(4) 及切缝 (1) 第二式即得 (5)，也可直接用其 (2)。

* 在这层格极限的 Hilbert 空间内，实际磁切线的零面空间嵌为强副本。两枚算子有提升 $\widehat P,\widehat B$，在此副本上实现原算子，范数不增。$T_L=T_-,T_R=T_+$ 是两枚格酉的极限。允许下式各范数都读格极限上界。
* 令 $\nu=\alpha-1/2>0$，要求
$$
 \begin{gathered}
   [\widehat P,T_L]=0,\qquad [\widehat B,T_R]=0,\\
   \|[\widehat P,\widehat B]T_L\mathbf\Omega_i\|
                           \le C\delta^\nu\|P_i^+\|\|B_i\|.
 \end{gathered}                                                       \tag{5}
$$
首行第一式只需在 $\mathbf\Omega_i$ 上，第二式只需在 $T_L\widehat P\mathbf\Omega_i$ 及 $T_L\mathbf\Omega_i$ 上。常数与 $i$ 和小 $\delta$ 无关。**第三式不是由原代数的交换自动得到**，因为中间一枚锐交换的态可以不在强副本上。这里明确把这个条件单列。按过格 (4)，两枚提升都与穿过折线的格矩阵对易，其交换子在这些矩阵的真空作用支撑内为零。切缝 (1) 第二式控制剩余范数，端点留固定宽度即可，不需要其任意细端部的贴壁臂加强。
* 按格门 (5)–(6)，若 $T=T_R T_L$，则
$$
 \begin{aligned}
    \|T\mathbf\Omega_i-D_i\mathbf\Omega_i\|&\le C\delta^\nu,\\
    \|T(\Omega_i\otimes F_i)-D_i\zeta_i\|
                                &\le C\delta^\nu\|F_i\| .
 \end{aligned}                                                       \tag{6}
$$
第二行的 $F_i$ 只读很小内端和很大外端。固定 $i$ 先取格极限时任一这样的函数可用实际片迹有界连续柱测试作二次逼近。格门稿 (3) 保持输入二次范数，故费用与张量秩、$F_i$ 的一致范数无关。

## 用同一范数比较两边

由单轴支撑稿，给定 $0<\eta<1/4$，可固定一列 $P_i^+\in\mathcal P_i^+$，$\|P_i^+\|\le K_\eta<\infty$，且
$$
        \lim_\omega\|P_i^+\mathbf\Omega_i-\Omega_i\otimes z_i\|
                                                    <\eta .
$$
此处用的是**原单位**固定平移 $(-1,1)$ 和固定曲率，故 $K_\eta$ 不读 $\delta$。由 (4)、(6) 得
$$
       \liminf_\omega\|\widehat B T\widehat P\mathbf\Omega_i\|
                             \ge 1-C\delta^\nu-\eta .                \tag{7}
$$
先用酉性和收缩性把 $\widehat P\mathbf\Omega_i$ 换成 $\Omega_i\otimes F_i$。特别没有用 $D_i$ 去乘制备误差。

另一方面，(5) 使同一条向量距
$T_R\widehat P\widehat B T_L\mathbf\Omega_i$ 至多 $C\delta^\nu K_\eta$。于是
$$
 \begin{split}
      \|\widehat B T\widehat P\mathbf\Omega_i\|
        &\le K_\eta\|\widehat B T_L\mathbf\Omega_i\|
                                     +C\delta^\nu K_\eta\\
        &\le K_\eta\|B_i D_i\mathbf\Omega_i\|
                                     +C'\delta^\nu K_\eta .
 \end{split}                                                         \tag{8}
$$
第二行将 $T_R$ 乘回，以 $[\widehat B,T_R]=0$ 和 (6) 即得。取列极限后 (4) 消去首项。最后固定 $\eta,K_\eta$ 送 $\delta\downarrow0$，与 (7) 矛盾。这给出 (1)。

这次比较不要求把 $P_i^+$ 分解成两份一致有界的单独制备，也没有把任一中间的锋利切口当作普通连续态。后续仍须区分两份余量同时为零与非零但任意小。

[wedge]: ../../20261211-conformal-locality/marginal/wedge.md
[tilt]: ../../20261211-conformal-locality/marginal/tilt.md
[pure]: ../../20261211-conformal-locality/marginal/pure.md
[gate]: ../../20261211-conformal-locality/marginal/gate.md
[slit]: ../../20261211-conformal-locality/marginal/slit.md
[pass]: ../../20261211-conformal-locality/marginal/pass.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[positive]: ../../20261211-conformal-locality/marginal/positive.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
