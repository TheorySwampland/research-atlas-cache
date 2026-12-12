# 固定普通角的放大极限上盖

Lacia，ising-max-02。沿用[零质量锥 (1)–(4)](trace.md)的题定模型、逆权直积分、符号及候选输入。另用 03 [低角 (1)–(6)][row]、[零旋转极限 (4) 后][limit]（Git blob 8d335284cf1c、ddb06a8978ce），t16w [两个递增空间 (1)][survive]。$Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$，$\Pi_m$ 为普通空间角 $m$ 的投影，$U_t Q U_t^*=e^tQ$，$R=e^t\to\infty$，$W_t=\mathscr U_t U_t$。用 $R$ 表放大倍率，$r,q$ 表二次谱门槛。

取 $v=P_r v,\ 0<r<1$，只有有限个普通角，且在物理能量的所有幂的域内。对任一固定整数 $m$，有
$$
 \boxed{\qquad
   \limsup_{t\to\infty}
           R\|\Pi_m p W_t^* b v\|^2
       \ \le\ \int_0^\infty b^\delta
                    |\widehat{\mathscr C v}(b,0)|^2\,db .
        \qquad}                                                      \tag{1}
$$
$\widehat{\ }$ 是对 $k$ 作酉 Fourier 变换，右端在 $B=\infty$ 时为零。尤其单轴投影为零时，固定角上有 $o(R^{-1/2})$ 的范数衰减。这项改进在本文先只对带 $b$ 的输入成立。右侧将在[临界伸缩](limit.md)中成为等号。

## 一枚角而非角区间

取偶 Schwartz 函数 $\chi$，$\chi(0)=1$，有光滑紧支的 Fourier 原像。对固定 $\epsilon>0$ 记
$$
                    m_\epsilon=b\,\chi(\epsilon\sqrt E).
$$
有对全物理空间一致的上盖及普通极限
$$
 \boxed{\begin{aligned}
   &\sup_{t\ge0,\,l\in\mathbb Z}
       \|\sqrt R\, \Pi_l W_t^* m_\epsilon\|\le C_\epsilon,\\
   & R\|\Pi_m W_t^* m_\epsilon u\|^2
          \ \longrightarrow\
         \int_0^\infty
             \|\widehat{m_\epsilon u}(b,0)\|^2\,\frac{db}{b^2}
                                        \qquad(u\in\mathcal L).
 \end{aligned}}                                                       \tag{2}
$$
伸缩与转动对易，取范数时只需 $U_t^*$。它将原动量 $a,b,k$ 送至
$a'=a/R,\ b'=R b,\ k'=k$。在固定新能量 $E'=a'+b'$ 及质量 $M$ 上，取新动量与负第一轴的夹角 $\theta\in[-\pi,\pi]$。有
$$
  a'\ge c E'\theta^2,\qquad b\le E'/R,\qquad
            E=R a'+b'/R\ge c(E'/R+RE'\theta^2).
$$
因而
$$
     R\int_{-\pi}^\pi |m_\epsilon|^2\,d\theta
      \le C_{\epsilon,N}R(E'/R)^2(1+E'/R)^{-N}
                                  \min(1,(RE')^{-1/2})\le C_\epsilon .
$$
在普通角变换中每条静止角只多一个模一因子。对角积分用 Cauchy 后在全部能量、质量、重数求和即得首式。$b$ 因子使 $E'\asymp1/R$ 也有统一上盖。

次式先取支在 $b$ 正紧、$k$ 有界、$M$ 正紧的光滑外波。令 $w=m_\epsilon u$。左端等于
$$
    \int_{-\pi R}^{\pi R}
           e^{-im s/R}
           \langle w,U_t e^{isJ_{\rm lab}/R} U_t^* w\rangle
                                                \frac{ds}{2\pi}.
$$
积分在固定紧段外为零，因为推进后的外波只有 $C/R$ 宽的方向角。按 03 的零旋转极限，被积矩阵元逐点趋于 $\langle w,e^{\pm is bY}w\rangle$。此极限也可从 Lorentz 群矩阵的极限直接读取。适配标架在这条子群上无内部角相位。积分后由 Fourier 反演得右侧，系数 $b^{-1}$ 来自 $bY$ 的零点，另一份 $b^{-1}$ 来自原测度。最后在 $b$ 正紧段上，$m_\epsilon$ 对 $k$ 的二次范数一致有界，故普通稠密逼近与首式给 (2) 及所列的真实迹。

## 在单轴内带先扣除零系数波

固定 $r<q<1$。记 $p_{Q,q}$ 为门槛 $q$ 的存留投影。则
$$
            v-p_{Q,q}v\in\mathcal Z_{Q,q},
$$
右侧是共同有限带内、$Q\le q$ 且全部零质量系数为零的波的闭包，见单轴存留稿 (1) 及其内带论证。只需其递增并给出的逼近方向。取 $\epsilon$ 足够小，使 $\sqrt q+C_\chi\epsilon<1$。对每个逼近波 $u$，$m_\epsilon u$ 仍在有限共同带，系数全零，且 $Q$ 上端严格小于一。能量窗用传播，乘 $b$ 用余弦差商及方向的升阶公式。于是 $t$ 充分大时 $W_t^*m_\epsilon u$ 在 $P_1$ 内且系数全零。由 (2) 的首式把逼近误差在放大之后一致撤掉，
$$
   \lim_{t\to\infty}\sqrt R
           \|\Pi_m p W_t^* m_\epsilon(v-p_{Q,q}v)\|=0 .
$$
因 $p,\Pi_m$ 交换，(2) 立即给
$$
  \limsup_{t\to\infty} R\|\Pi_m p W_t^*m_\epsilon v\|^2
      \le\int_0^\infty
           \|\widehat{m_\epsilon p_{Q,q}v}(b,0)\|^2\,\frac{db}{b^2}.
                                                                    \tag{3}
$$
此处若直接在单轴存留的强极限上乘 $\sqrt R$，则没有这样的误差依据。

## 取迹和撤窗

写 $w=p_{Q,q}v$。当 $B<\infty$ 时，由[锥读数 (3)](trace.md)，几乎每个 $b>0$ 上，
$$
     \widehat w(b,Y)
       =\frac{\widehat{\mathscr C v}(b,Y)}{\sqrt B\,\rho_q^{2\delta}}
                                     z_{\rho_q}\qquad(bY^2<q).
$$
$B=\infty$ 时取零。$\widehat v(b,Y)$ 在 $Y$ 上连续，因 $v$ 有能量图。$z_\rho$ 范数连续，因嵌套投影及幂律。于是 $\widehat w$ 在 $Y=0$ 连续，且逐 $Y$ 的范数由 $\|\widehat v\|$ 支配。取
$$
      G(b)=C\left(\int(1+k^2)\|v(b,k)\|^2\,dk\right)^{1/2},
       \qquad \int G(b)^2 db<\infty .
$$
这给出 $\sup_Y\|\widehat v(b,Y)\|\le G(b)$，可积性用 $b,k$ 受能量控制。

在 $Y$ 上 $\chi(\epsilon\sqrt E)$ 是近似恒等的卷积。确切地，其核来自
$\chi(\sqrt{c^2+\xi^2})$，$c^2=\epsilon^2(b+M^2/(4b))$，$\xi=\epsilon k/(2\sqrt b)$。对于全部 $c\ge0$，这族关于 $\xi$ 的 Schwartz 半范数一致有界，零端用 $\chi$ 偶性。因此在算子范数下核的模有共同快降上盖，尺度为 $\epsilon/(2\sqrt b)$，总积分为 $\chi(c)$，在固定 $b$ 上强趋一。不需要 $M$ 与 $p_{Q,q}$ 交换。由连续性及 $G$ 的支配，
$$
       b^{-1}\widehat{m_\epsilon w}(b,0)
                       \longrightarrow\widehat w(b,0)
                                 \quad\text{在 } L^2(db;\mathcal K).
$$
所以 (3) 的右端趋于 $q^{-\delta}$ 乘 (1) 右端。

在左侧，$m_\epsilon v-bv$ 的角数固定，均在 $P_1$ 内，普通范数趋零。且 $p W_t^*$ 在 $P_1$ 上等于 $p W_t^* p$，因 $W_t^*$ 保持零系数子空间。用 03 低角稿 (1) 得放大后的同一误差一致趋零。送 $\epsilon\downarrow0$ 再送 $q\uparrow1$ 即证 (1)。

[row]: ../../20261211-ising-c4-03-even-channel/jet/row.md
[limit]: ../../20261211-ising-c4-03-even-channel/jet/limit.md
[survive]: ../../20261211-conformal-locality/disk/survival.md
