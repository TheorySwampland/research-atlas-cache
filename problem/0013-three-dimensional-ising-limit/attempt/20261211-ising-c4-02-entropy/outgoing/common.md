# 全部方向并列时的普通极限和四支投影

Lacia，ising-max-02。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线。采用 t16v 冻结稿 [定宽 (1)–(4)][packet]、[平均空间 (1)–(3)][space]、[四支返回 (1)–(4)][return]、[共同型 (1)–(4)][pencil]（502462a7）、t16x [传递 (1)–(7)][advance] 及[流 (1)–(2)][flow]（91dd28b4），本端[单轴 (1)–(3)](axis.md)（061f53e5）及各自候选物理前提。在同一增广网去真空，正质量。闭张成这一步也见 07 [二支 (1)][pair]（41bcf38e），其冻结交接提及两根光轴同时移动时可作四相位。这里用两余弦**之和**的传播，直接处理所有方向并列的谱序交。特别保留第二支的核。

## 一个与平均方式无关的偏移投影

记 $L=2\sqrt P$，$P$ 是全体 $Q_n$ 的谱序最小上盖。写 $E,\mathbf p,M$ 为物理能量、空间动量及质量。令
$$
     G=\sqrt{E+M},\quad F=\sqrt{E-M},\quad
     r=\operatorname{diag}(G,-G,F,-F)
               \quad\text{于 }\mathfrak H=\mathcal H^{\oplus4}.
$$
下文 $r$ 也作有号频率变量。写 $I v=(v,v,v,v)$，不除二，$W(t)=I^* e^{itr}$，$P_b=\mathbf1_{L\le b}$，负门槛为零。对每个实 $\ell$ 定义正交投影
$$
    \operatorname{ran}E_\ell=
       \overline{\operatorname{span}}\{
            e^{-isr}Iv:\ s\in\mathbb R,\quad v=P_{s+\ell}v\}.
                                                                    \tag{1}
$$
则 $E_\ell$ 递增强连续，$E_{\ell+u}=e^{iur}E_\ell e^{-iur}$。有
$$
 \boxed{\begin{aligned}
    &P_{s+\ell}W(s)(1-E_\ell)=0 \qquad (s\in\mathbb R),\\
    &\lim_{t\to+\infty}
        \|P_{t+\ell_t} W(t)h-W(t)E_\ell h\|=0
                      \qquad(\ell_t\to\ell,\ h\in\mathfrak H).
 \end{aligned}}                                                       \tag{2}
$$
这里没有 $\beta<1$ 或调制参数。本页的 $E_\ell$ 属于**共同光荷**，区别于单轴的 $E_\ell^1$。

证明。协变性直接换 $s$，给强连续。第一式为正交补定义。若 $h=e^{-isr}Iv$ 是一枚生成元，则
$$
     W(t)h=(2\cos((t-s)F)+2\cos((t-s)G))v\in P_{t+\ell}\mathcal H
                                                      \quad(t\ge s)
$$
由定宽稿 (3)。有限和再取闭包，因 $\|W(t)\|\le2$，得固定门槛的第二式。又 $W(t)^*W(t)\to1$ 弱，由传递稿 (3) 的外变量非驻相。故两固定端点之间谱窗测得的极限范数平方恰为两投影之差的读数。夹逼及强连续允许 $\ell_t$。特别，两次取正交投影的次序不用在移动的波上交换。

## 逃逸空间和真直和

写 $E_{-\infty}=\bigwedge_\ell E_\ell$，$\Gamma=1-E_{-\infty}$。有
$$
 \boxed{\quad
   E_{+\infty}=1,\qquad
   \Gamma=\operatorname{diag}(\Gamma_+,\Gamma_-,1,1),
       \qquad \Gamma_{\mp}\ge\Pi_\pm .
   \quad}                                                            \tag{3}
$$
$\Gamma_\pm$ 是物理 Hilbert 空间上的正交投影，与物理平移和普通空间转动强对易。$\Pi_\pm$ 表整未来、过去标准项。以下不称 $\Gamma_\mp=\Pi_\pm$，也不称 $\Gamma_\pm$ 保持单磁子空间。

先证上端。若 $h\perp\bigcup_\ell\operatorname{ran}E_\ell$，则对所有 $s$，$W(s)h=0$，由渐近等距即得 $h=0$。按 (2)，$\Gamma$ 的像恰是 $W(t)h$ 在 $L-t$ 上谱紧的输入，核中每个输入在任意有限门槛的低侧均渐近保留全部范数。定宽稿 (1) 及反射给两支 $F$ 全在该像。单轴前沿 (1) 及 $P_b\le\mathbf1_{2\sqrt{Q_n}\le b}$ 给 $E_\ell\le E^1_{\ell,n}$，所以 $E_{-\infty}$ 正交于该轴两条标准线，尤其有上述 $G$ 支的下盖。

物理平移保持紧性，因可在能量紧带上一致用 $\cos(s\sqrt{H_u})$ 的有限和逼近 $e^{icH_u}$，和式全轴有统一上盖，$H_u$ 是未来因果方向上的能量。各余弦在 $L$ 上双向传播有限，详见平均空间稿的物理平移段。此处 $W(t)h$ 的能量上尾由 $h$ 的四个能量上尾控制，故原证明直接用于普通极限。于是 $\Gamma$ 与对角物理平移强对易，普通转动同理。又 $\Gamma$ 由协变性与 $r$ 强对易。联合谱的 $\operatorname{sgn} r$ 和 $\operatorname{sgn}(E-r^2)$ 选出四个分量，证 (3)。

在 $\Gamma\mathfrak H$ 上，用 $\mathsf R$ 表低谱投影为 $E_\ell\Gamma$ 的自伴算子。由 (2) 及两端谱紧，
$$
    \|g(L-t)W(t)h-W(t)g(\mathsf R)h\|\longrightarrow0
       \quad(h\in\Gamma\mathfrak H,\ g\in C_b(\mathbb R)).
                                                                    \tag{4}
$$
先对阶梯窗，再在紧段上一致逼近，余量由两端尾控制。$\mathsf R$ 连续无原子。$e^{iur}$ 与 $\mathsf R$ 的谱投影满足上述平移协变。

## 只取四支即可得到完整多项式

在 t16v [平均空间][space] 中将 $h\mapsto[W(t)h]$ 投至该稿四条件的闭空间，记作 $\mathcal J$。那么
$$
 \boxed{\quad
      \mathcal J^*\mathcal J=\Gamma,\qquad
      \operatorname{ran}\mathcal J\text{ 闭，约化 } S_u,W_s,
                       \ E,\mathbf p,C_1,C_2 .
      \quad}                                                         \tag{5}
$$
这里 $S_u$ 是参数平移，$W_s$ 在该稿为 $e^{is(L-t)}$。事实上 $\Gamma\mathfrak H$ 中的输入给四条件，因 $r$ 与 $E$、普通转动生成元强对易，且 $S_u$ 对应 $e^{iur}$。由渐近等距，其像是等距闭像。$1-\Gamma$ 的输入和任何 $L-t$ 谱紧列正交，只需先截该紧列的两端，后用 (2)。这就识别投影，特别对单个 $G$ 符号，定宽带内收缩在**整份输入上**是偏等距。保 $W_s$ 的断言由 (4)，其余由四支返回稿 (1)，也可用 $C_i$ 的酉对应 $\exp(i c p_i/r)$。这里 $p_i/r$ 按联合谱定义。普通转动也约化。

把移动带直接取成 (5) 的闭像，用该稿的 Weyl 表示 $L^2(dr;\mathcal O)$，$\mathsf R=-i\partial_r$。没有丢掉四支上的任何 Gram 内积。按同稿多项式 (1)–(4)，$C_i(r)=C_i+rD_i$，能量、动量为二次型族，$D_i$ 强对易，$|D|\le1$。在此**全部**输出重数上有
$$
 \boxed{\begin{aligned}
    &2H_0(r)=|C(r)|^2+r^2,\qquad \mathbf H(r)=r C(r),\\
    &2\tau_0=1+|D|^2,\qquad\boldsymbol\tau=D,\\
    &U(r)U(r)^*=\mathbf1_{|C(r)|>|r|},\qquad
      V(r)V(r)^*=\mathbf1_{|C(r)|<|r|}.
 \end{aligned}}                                                       \tag{6}
$$
$V$ 取整份 $G$ 输入，实边相位不影响末式。首行逐型在所有实 $r$，末行几乎处处实 $r$。确实已在四支像上有首行的联合谱等式。各项在公共能量型域上是多项式，取三个合格参数比较系数即得前两行。该域等于 $\bigcap_i\operatorname{Dom} C_i$，因在某个合格参数上由联合谱相等，$D_i$ 有界。强对易的联合谱上 $|C(r)|^2-r^2=\pm2M$，零界面无谱，按 $\Gamma\mathfrak H$ 的正交分解即得末行。$U(r)$ 等距，$V(r)$ 初投影为 (3) 两个投影在相应坐标下的纤维。单磁列上的压缩仍可是真收缩。

此外，按 t16x 流稿的记号，$A_k(r)=e^{ik(C_n(r)-r)}$，$\mathcal L_n$ 为两根标准线的联合内函数，$H_+=\mathbf1_{\mathsf R>0}$。因已在全空间，可取任一常向量 $v\in\mathcal O$ 应用其 (2)，得
$$
 \boxed{\quad
    1-\mathcal L_n(z)\mathcal L_n(z)^*
      =2\,\Im z\int_0^\infty A_s(\bar z)^*(1-D_n)A_s(\bar z)\,ds,
                            \qquad \Im z>0 .
       \quad}                                                        \tag{7}
$$
按正型积分。流稿 (1) 的极限投影现在也是整个空间上的 $\mathcal L_n H_+\mathcal L_n^*$。这里 (7) 用了 [传递 (7)][advance]，(1)–(6) 没有用它。

**范围。** 共同偏移有限部分给存在性、正交性、闭像与 (6)，其数值可能依赖实际切线。固定并列时，$F$ 已可能在一根轴上逃逸而在共同谱上保留。不能以单轴逸出代替 (3) 的等号。11 [混合反测 (1)](../../20261212-ising-11-scale-rigidity/arrival.md)提醒即使四份全保也尚需实际网的约束。

[packet]: ../../20261211-tangent-uniqueness/shell/arrival/packet.md
[space]: ../../20261211-tangent-uniqueness/shell/arrival/space.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[advance]: ../../20261211-ising-kac-fold/mellin/advance.md
[flow]: ../../20261211-ising-kac-fold/mellin/flow.md
[pair]: ../../20261211-ising-c4-07-radial-comparison/parabola/pair.md
