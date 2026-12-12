# 以标记能量作 Fourier 变量的整条纵轴公式

**ising-05 子研究，Lacia 的条件证明。** 采用[楔边界 (1)–(5)](../sector/boundary.md)、[变角公式 (1)–(5)](../sector/transport.md)、[零时条带 (3)–(8)](../sector/plane.md)及它们的输入。依赖 t16w 的[移动定宽窗 (2)](../../20261211-conformal-locality/horizon/carrier.md)和[一次对数带 (1)](../../20261211-conformal-locality/horizon/threshold.md)。以下只用一枚实际切线。相对于对数换元，改用线性频率，得到纵坐标上固定尺度的卷积和对任意缓变纵窗的比较。没有证明所需条带的消失。

## 一个等距换元

按[变角稿](../sector/transport.md)的 $d$ 标架写物理波，去真空，外测度 $da\,dq/(2a)$，内部质量 $m$，
$$
                 b=\frac{q^2+m^2}{2a},\qquad N=i a\partial_q.
$$
内部测度任意，保留全部重数。设 $\widehat g$ 为光滑紧支正横频窗，$\psi$ 先取固定源能带中的向量，令
$$
   z_\delta=\delta^{-1/2}H_{n,g}W_\delta\psi,\qquad
   e=\frac{q^2}{2a},\qquad q=\sqrt{2ae}.
$$
只用 $q>0$。取 $\omega\in C_c^\infty((0,\infty))$，$P=P(a,m^2)$ 光滑紧支且 $a$ 离零，允许 $m=0$。定义
$$
  \boxed{\quad
     Y_\delta(v;a)=\frac{1}{\sqrt{2\pi}}\int_0^\infty
       e^{-ive}\left(\frac a q\right)^{1/2}
                      P(a,m^2)\omega(q)z_\delta(a,q)\,de .
   \quad}                                                         \tag{1}
$$
这里和下文的内部变量省略。由 $dq/de=a/q$，该变换对乘好两窗的波等距，右端的输出测度为 $dv\,da/(2a)$ 乘内部测度。由 07 [模型动量 (2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)，$e$ 在极限恰为所标原子的能量。直接保留这个频率，无需把纵坐标除以角窗中心。

给 $\chi$ 光滑紧支在 $(0,\inf\operatorname{supp}\omega)$，$\|\chi\|_2=1$。取 $0\le\zeta\le1$ 光滑，在 $[-1,1]$ 上为一，支在 $[-3/2,3/2]$。在物理输出空间写
$$
     \mathcal Y_\delta(v;a,k)
               =\chi(k)\exp\!\left(\frac{iv k^2}{2a}\right)
                                                Y_\delta(v;a).
$$
对几乎每个 $v$，两者 Hilbert 范数相等。约定 $\omega$ 不恒为零。存在最多五枚固定 Schwartz 应力测试 $A_j$，转移满足
$\Delta a\ge c_0,\ \Delta b\le-c_0$
且在严格类空紧集内，以及固定的输出物理动量乘子 $L_j(v)$，使
$$
 \begin{aligned}
       &\|L_j(v)\|\le C_M(1+|v|)^{-M}\qquad(\forall M),\\
       &G_{\delta,j}(v)=\delta^{-1/2}
              \zeta(\sqrt\delta v)\,e^{iva}
                   A_j(0,\sqrt2 v,0)W_\delta\psi ,\\
       &\boxed{\quad
          \left\|\mathcal Y_\delta-
                      \sum_{j=0}^4 L_j*G_{\delta,j}\right\|_{L^2(dv)}
                           \longrightarrow0 .
              \quad}                                               \tag{2}
 \end{aligned}
$$
$A_j(0,x,y)$ 用实验室坐标。测试和乘子由固定各窗决定，乘子在不同目标网中采用同一动量函数。中间光滑窗保留了一个比一次对数大得多的区间。去掉它会引入尚未控制的远时误差。

## 先在实频率上换元

先对[双楔源](../sector/boundary.md)证明 (2)。以下 $b$ 属于**输出** $k$ 时读作 $(k^2+m^2)/(2a)$。改用
$$
     z=e-\frac{k^2}{2a}=\frac{q^2-k^2}{2a},\qquad
     q=\sqrt{k^2+2az},\qquad \theta=\frac{k-q}a.
$$
在各窗上 $z$ 位于固定正紧段，$\theta$ 有界。$\mathcal Y_\delta$ 正是以下波的 $z$ 酉 Fourier 变换，
$$
       \chi(k)\left(\frac a q\right)^{1/2}P(a,m^2)\omega(q)
                                                z_\delta(a,q).
$$
令 $P_j=T_j(0)\Omega$ 为[变角稿](../sector/transport.md#真空波的换元)的五个点型真空波，$\widehat\vartheta=1$ 于 $\operatorname{supp}\chi$ 的邻域，$\vartheta$ 为该稿的实 Schwartz 横窗。设
$$
   M_j(z)=\chi(k)\left(\frac a q\right)^{1/2}P(a,m^2)
                   \omega(q)\widehat g(q)\theta^j .
$$
按[变角稿 (4)–(5)](../sector/transport.md#真空波的换元)的实角换元，所变换的波在 $L^2(dz)$ 中等于
$$
       \delta^{-1/2}\sum_{j=0}^4 M_j(z) D_\delta
                        \frac{i}{b+z}\widehat\vartheta(k)P_j
                            +O(\sqrt\delta).                       \tag{3}
$$
此处分母在**真空**一侧。为估计误差，先在一枚固定实角紧段内应用[零面式 (5)](../sector/boundary.md#与原始角导数的接口)，其误差在固定高阶能量对偶图上连同所需任意有限角导数为 $O(\sqrt\delta)$。主要波的活动角取值以 $z$ 为参数，$\partial_z\theta=-1/q$，绝对值有统一正上下界，故可以按角及其余变量的二次空间换元。真空项在角上作光滑 Fourier 级数，按[变角稿 (5)](../sector/transport.md)将 $\theta(a,k,z)$ 的角系数及紧 $a,k$ 窗移过 $D_\delta$。在固定紧盒和固定 $z$ 段上，所需光滑半范数只付级数序号的固定幂，取足够多角导数可和，交换费用 $O(\delta)$。外面留一份能量截断以消去对偶图权。代入后的真空波满足 $k_\theta=q,\ b_\theta=b+z$。用同一交换估计移回 $a,k$ 乘子，$\widehat\vartheta$ 在所需区恒一，且 $z$ 离零，故费用仍是 $O(\delta)$。除 $\sqrt\delta$ 得 (3)。这里没有将 $m^2$ 乘子送过 $D_\delta$。

## 固定的卷积

令
$$
               L_j(v)=\frac1{\sqrt{2\pi}}\int e^{-ivz}M_j(z)\,dz.
$$
$z$ 的任意有限阶导数统一有界且紧支，得 (2) 首行。对 (3) 的主项先取 $i/(b+z)=\int_0^\infty e^{iv'(b+z)}dv'$ 的 Abel 版本。此时 $z$ 独立于 $a,k$，先变换 $z$ 给 $L_j(v-v')$。与[整面式 (3)](../sector/plane.md#不用模权的换元)完全相同，
$$
  D_\delta S_j(v')\Omega
      =S_j(v')\psi_\delta-J_\delta S_j(v')\Omega
                                      \quad(v'>0)
$$
且右侧在 $v'<0$ 为零，$\psi_\delta=W_\delta\psi$，$S_j$ 在 $(u,v,y)$ 的 $u=0,v=v'$ 上用 $\vartheta$ 磨光。整条 $v'$ 轴上，第二项与 $L_j(v-v')$ 的卷积为零，因 $z$ 与真空 $b$ 的和严格为正。可先在每个固定 $v$ 用卷积核的可积快降撤 Abel，能量对偶图由输出乘子支付。故
$$
  \mathcal Y_\delta(v)
     =\delta^{-1/2}\sum_j\int_\mathbb R
                      L_j(v-v') S_j(v')\psi_\delta\,dv'
                                      +O_{L^2(dv)}(\sqrt\delta).    \tag{4}
$$
整轴误差直接由 (3) 的 Plancherel 得到，并未对无穷长纵坐标逐点求和。

在 (4) 主项的两端谱片之间，$b_{\rm out}-b_{\rm in}=-z$，且输出 $a$ 在正紧段，$k$ 在 $\chi$ 支撑内。先将输入 $a,|k|$ 限在固定充分小的邻域，误差于每个固定能量图为 $O_l(\delta^l)$，任意 $l$。在 (4) 的卷积中该误差暂按**每点** $O_l(\delta^l)$ 计，因为 $S_j$ 的两面图范数与 $v'$ 无关，$L_j$ 附带输出紧带。按[零时条带稿](../sector/plane.md#截取一份真正的降能测试)在上述全部差集上取一，在稍大的严格类空紧片外取零的测试给 $A_j$。可要求如[更新稿 (3)](../sector/update.md#统一真空消去的分解)从一枚紧局域测试作 Gevrey 转移卷积。频率替换在整个 $v'$ 卷积中先完成，再解除输入截断，仍只付每点任意次小量。此后使用
$$
 A_j(u=0,v',0)\psi_\delta
       = e^{iv'a}A_j(0,\sqrt2 v',0)e^{-iv'a}\psi_\delta .
$$
去掉最内酉，在归一及卷积后每点代价为 $C\delta^{3/2}(1+|v|)$。

## 轴端和密度

写 $T=\delta^{-1/2}$。在 $|v|\le2T$，上述每点误差可积成 $o(1)$ 的二次误差。若暂不加 (2) 的输入 $v'$ 截断，所得卷积数据在整个 $v'$ 轴二次范数有一致上盖，由[零时条带 (6)–(7)](../sector/plane.md#全面与横向窄带)，对双楔源在源物理能量上分二幂带求和即可。

还有对某个固定 $C$，
$$
       \|\mathbf1_{|v|>C\log(1/\delta)}Y_\delta\|_{L^2(dv)}=o(1).
                                                                    \tag{5}
$$
事实上在紧 $a$ 段，$N=i a\partial_q$，故先依一次对数角带去掉 $q$ 的普通 Fourier 变量 $|\xi|>C_0\log(1/\delta)$。对双楔源按原稿的紧能带版本和单轴界作稠密逼近，$C_0$ 仅依赖所用 $a,q$ 段。换元后相位是 $\xi q-v q^2/(2a)$，当 $|v|>C\log(1/\delta)$、$C$ 充分大时，导数的模至少 $c(|v|+|\xi|)$。振幅 $\omega(q)\sqrt{q/a}$ 及所需导数在共同紧段上一致有界，故核在该区域 $(v,\xi)$ 的二次范数趋零。$m^2$ 窗只作有界乘子。对每个固定 $T_0$ 还成立
$$
     \|\mathbf1_{|v|\le T_0}Y_\delta\|_{L^2(dv)}=o(1)               \tag{6}
$$
由[变角稿 (2) 前的低频证明](../sector/transport.md#一条能检测原子的频带)的同一 $q$ 测试，或先将 $N$ 限在任意大的固定紧带，再由共同光滑核上盖删去其补。

为在 (2) 得到整个 $dv$ 的比较，须处理 $v'$ 截断近旁。$\zeta(v'/T)$ 与 $L_j$ 卷积的交换范数至多 $C/T$，由核的一次绝对矩。乘在输出上后，用 (5) 及 $|v|\le2T$ 的结论即得 (2)。

## 截断约定

对没有额外前提的硬切，若探测器数据恰在 $|v|\simeq T$ 的固定宽度内集中，仅凭归一上盖不能控制该误差。若要使用硬切，可以在 $T'\in[T,3T/2]$ 中选一个共同半径。对任意 $D\ge1$，对 $T'$ 平均后，全部数据在 $||v|-T'|<D$ 内的二次质量至多 $CD/T$。取 $D=\sqrt T$，择 $T'$ 使此项趋零。卷积与该硬切的交换由这里的二次质量及 $L_j$ 在 $D$ 外的一次尾控制，故此时成立。这里的半径允许依赖源。

光滑版可由双楔源传到每枚固定紧源能带内的向量。左侧用[变角稿的单轴界](../sector/transport.md)，右侧用[整面上盖](../sector/plane.md#全面与横向窄带)和 $L_j$ 的一致一次上盖，都只需一个固定阶的源物理能量图范数。双楔源在该图内稠密。先固定逼近，再令 $\delta\downarrow0$，最后去逼近即可。同一办法传递 (5)–(6)。

## 缓变纵窗

若 $0\le f_\delta\le1$，$\operatorname{Lip} f_\delta\to0$，则
$$
 \boxed{\quad
   \int f_\delta(v)^2\|Y_\delta(v)\|^2\,dv
     \le C\delta^{-1}\sum_j\int f_\delta(v)^2
           \|A_j(0,\sqrt2 v,0)W_\delta\psi\|^2\,dv+o(1).
   \quad}                                                         \tag{7}
$$
确实乘子 $f_\delta$ 送过每个卷积只付 $O(\operatorname{Lip}f_\delta)$，再用 Young 和 $|\zeta|\le1$。允许对多个相同测试和输出窗的源先作有限线性组合。$f_\delta$ 可以是远离固定带的缓变子窗，不需要它等于一于一次对数带。下一页[标记能量的检测](lift.md)把 (7) 用在逐位置的叠加上。
