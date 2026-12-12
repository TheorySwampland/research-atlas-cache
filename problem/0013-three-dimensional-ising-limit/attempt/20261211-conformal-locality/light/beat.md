# 相反的横向调制给出两侧相同的单磁响应

在任一实际切线上，采用 t16x 的[单磁实核 (1)–(6)](../../20261211-ising-kac-fold/mirror/real.md)、[零面磁点型 (1)–(5)](../shellflux/point.md)、[负转移 (1)–(4)](../marginal/negative.md)、[磁质量 (1)](scalar.md)及其同题候选输入。本文对实核另取一组测试，使 $\epsilon\to0$ 时非真空的两侧差也趋零。使用 $E=1+a+b$，$2\,du\,dv-dy^2$，平移相位 $au+bv-ky$，$\delta_+=\beta-1/2<1/4$。这里 $K$ 是频率，磁二点写 $K_X$。

## 陈述

令 $R\ge2,\ \epsilon=R^{-2}$，$1\le K\le cR$，$c>0$ 为任意固定常数。取 $\chi$ 为实光滑紧支于 $(c^2,\infty)$ 的函数，无须定号。令
$$
 \begin{gathered}
      F(z)=\int\frac{\chi(d)}{d+z}\,dd,\qquad
      F_*(z)=F(z-K^2/R^2),\\
      \mu_K=\mu(e^{iKx}),\qquad
      j_R=J[F(N^2/R^2)],\qquad
      C_{R,K}=\frac{R^2}{K^2}(1-\mu(\cos(Kx)))j_R .
 \end{gathered}
$$
这里 $N$ 为磁质量，$x$ 为内部位置。$T_{R,F}^\sigma(f,h)$ 取[实核稿 (1)](../../20261211-ising-kac-fold/mirror/real.md#两个方向的核)的 $T_\epsilon^\sigma$，即用 $F(2(\alpha+i\sigma0)(\gamma-i\sigma0)/R^2)$ 乘在两槽磁点的有号动量转移 $(\alpha,\gamma)$ 上。纵频用 $\widehat h_+(b)=\int e^{ibv}h(v)\,dv$。$f,h$ 为横向及光向上的实光滑紧支测试。剖面及测试允许先作复线性延拓，$H_{e^{iKy}}=b e^{iKY}\mu_K$，$Y=i\partial_k$。令
$$
 \begin{split}
   B_{R,K}^\sigma
      &=-\frac{R^2}{K^2}\Big(
        i[H_{e^{iKy}}, T_{R,F_*}^\sigma(e^{-iKy}f,h)]
                                      + T_{R,F}^\sigma(f,h')\Big),\\
   A_{R,K}^\sigma&=(B_{R,K}^\sigma+B_{R,-K}^\sigma)/2 .
 \end{split}                                                         \tag{1}
$$
在 $-K$ 项保持相同的 $F_*$。$A^\sigma$ 为 Hermitian 型。令 $v_-\le v_+$ 覆盖 $h$ 的支撑。有下列结论。

* 两侧真空波及伴随真空波在每个 $R,K$ 上相同，等于普通向量 $z_{R,K}$，且在真空单磁波的外部测度 $db\,dk/b$ 规范中，
$$
 \boxed{\quad
       z_{R,K}(b,Y)= ib\,\widehat h_+(b) f(Y) C_{R,K}
             + O_{f,h,\chi,c}(R^{\delta_+}/K)
                       \quad\text{于 Hilbert 范数}.
 \quad}                                                             \tag{2}
$$
* 对 $C_+$ 为 $u<0,\ v>v_+$ 内紧局域平移光滑的有界算子，$C_-$ 为 $u>0,\ v<v_-$ 内同类算子，
$$
                   A^\sigma_{R,K} C_\sigma\Omega=C_\sigma z_{R,K}.
                                                                         \tag{3}
$$
  等式先按型，右端是普通向量。
* 每给定 $\eta>0$，存在固定整数 $n,m$。若 $h$ 的 $0$ 至 $n-1$ 次矩为零，则
$$
 \boxed{\quad
       |\langle \xi,(A_{R,K}^+-A_{R,K}^-)\psi\rangle|
            \le C_{f,h,\chi,c,\eta}
                    \frac{R^{1+\beta+\eta}}{K^2}
                               \|E^m\xi\|\|E^m\psi\| .
 \quad}                                                               \tag{4}
$$
  同一上盖用于未取偶部的 $B^+-B^-$。常数只用测试的固定有限阶半范数，位置支撑固定。特别，取 $K\ge R^{(1+\beta)/2+\eta}$ 即有严格幂小量。此处不需已知光面位移荷将固定能带送入高阶能量图。

因此可在 $K/R$ 固定非零时用整份内部位置特征函数，也可令 $K/R$ 按上述范围趋零。式 (4) 的消矩条件只施加于两侧差，(2)–(3) 的真空及楔公式不需消矩。

## 真空与两份楔

$\chi_*(d)=\chi(d+K^2/R^2)$ 的支撑有与 $R,K$ 无关的正下界。因而两枚核都满足实核稿 (1)，且该稿的图上盖一致。$H_{e^{iKy}}$ 的算子范数在 $b\le L$ 至多 $L$。由[磁点稿的剖面保图](../shellflux/point.md#剖面保持的域)，实虚两部在能量半阶图上的费用至多为 $1+K$ 乘一份固定的输入图范数。具体在内部纤维，实剖面 $g=\sin(Ky),\cos(Ky)$ 可用支在 $[-2,2]$、在 $[-1,1]$ 等于自变量的光滑函数作用于 $G_g$，作 Fourier 反演。$\|K_* e^{itG_g}v\|\le\|K_*v\|+|t|K\|v\|$，$K_*^2=2ab$，再乘 $b$ 即得。这保证 (1) 在 $E^m$ 的某一固定图定义，粗界可取 $C R^2(1+K)$，横窗只需一次范数。每份共轭项的有侧支撑、与外楔的对易和在真空上的伴随取值，按实核稿 (5) 的卷积证明分别使用。实部、虚部的剖面都光滑有界，导数有限。若只采用紧支剖面的共轭，可先乘覆盖横窗的紧支截断，取一致上确界和一阶导数上盖，再按该稿及点型的图界取弱极限。这里需要的是严格的 $v$ 余量。于是有 (3)。两枚真空腿相同，因为在 $a,b\ge0$ 两岸核相同，且 $H_g\Omega=0$。两侧各有 $(B_{R,K}^\sigma)^*=B_{R,-K}^\sigma$。

对 $K$ 项，先在 $b$ 正紧带计算真空腿。去掉因子 $ib\widehat h_+(b)R^2/K^2$，在横频 $k$ 读到
$$
       \widehat f(k)\left(
        J[F((N^2+k^2)/R^2)]-
        \mu_K J[F((N^2+k^2-2Kk)/R^2)]
        \right).                                                     \tag{5}
$$
确实先调制为 $e^{-iKy}f$，再乘外部 $e^{iKY}$ 时原波的横频变成 $k-K$，$F_*$ 抵消其中的 $K^2$。$\mu_K$ 不作用于外动量。第二项的 $b$ 因子来自 $H_g$，第一项来自 $\widehat{h'}_+=-ib\widehat h_+$，这给出 (5) 的号。

由实核的共同支撑，$s\ge-c^2$ 时
$$
       |F'(N^2/R^2+s)|\le C(1+N^2/R^2)^{-2}.
$$
按质量幂上盖该右边的二次范数至多 $C R^{\delta_+}$。将两份 $F$ 的参数都改回 $N^2/R^2$，在 (5) 内部只损失 $C(k^2+K|k|)R^{-2+\delta_+}$。$\widehat f$ 迅降，$b\widehat h_+(b)$ 在 $db/b$ 平方可积。乘回因子并取偶部即得 (2)。还可用 $0\le1-\mu(\cos(Kx))\le K^2\Lambda^2/2$ 与[磁热波图上盖](scalar.md#Gaussian-的图上盖)按 $F$ 的 Laplace 表示积分，得到
$$
                           \|C_{R,K}\|\le C R^{\delta_+}.              \tag{6}
$$
因此在除去正紧 $b$ 带后，真空波仍是普通向量。没有对内部因子作小 $Kx$ 的 Taylor 展开。

## 高类空转移的向量上盖

写 $\Delta T=T_{R,F_*}^+(e^{-iKy}f,h)-T_{R,F_*}^-(e^{-iKy}f,h)$。下面的论证也适用于 $F$ 或不调制的横窗。对 $1\le L\le c_0R$，$c_0>0$ 固定充分小，证明
$$
     \boxed{\qquad
       \|\Delta T\,\mathbf1_{E\le L}\|
          \le C(1+L)^m R^{\beta-1+\eta}.
      \qquad}                                                        \tag{7}
$$
没有 $K$ 的正幂出现在上盖中。由实核稿 (1)，磁转移在
$$
       -2\alpha\gamma/R^2\in\operatorname{supp}\chi_* .
$$
若 $\alpha<0$，可以有 $\gamma>0$ 很大。为先证明所需的 (4)，在 (7) 的**输出也限 $b\le L$**。此时 $|\gamma|\le L$，故 $\alpha<0$ 被 $a_{\rm in}\le L$ 和 $|\alpha|\ge cR^2/L$ 排除。以下先在此限制下证明，再处理未限制的正 $\gamma$ 尾。

在 $\alpha>0,\ \gamma<0$ 部分，用纵频二幂窗 $-\gamma\asymp G$，$0<G\le 2L$。令 $Q=R^2/G$，则 $\alpha\asymp Q$，输入 $a\le L\ll Q$。把 $h$ 写成 $n$ 阶导数 $h=\partial_v^n h_0$，$h_0$ 仍光滑紧支，因前 $n$ 个矩为零。每一块的 Fourier 乘子有显式因子 $G^n$，提走后为
$$
        (-i\gamma/G)^n\widehat h_{0,+}(\gamma)
        \,\chi_*(-2(\alpha/Q)(\gamma/G))\,\vartheta(-\gamma/G)
$$
乘固定常数。其中 $\vartheta$ 是支在严格正紧带的固定二幂窗。$n$ 固定后，任一固定阶导数在变量 $\alpha/Q,\ \gamma/G$ 上至多按 $1+L$ 的固定幂增长，幂次可与 $n$ 无关，常数允许依赖 $n$。

按[负转移 (2)](../marginal/negative.md#把转移放到固定矩形)作换元
$$
     r=Q^{-1/2},\qquad (a',b',k')=(a/Q,b,k/\sqrt Q).
$$
$\alpha/Q$ 支在固定正紧段，$b$ 至少降低 $cG$，输入 $a'\le L/Q$。因而两槽所需横频可用 $|k'|\le C\sqrt{1+L}$ 截断。换元后该块按相同的物理涂抹公式为
$$
        G^n g_X(r)\, r
                  \int_{I/r} e^{-iK r x} f(rx)\,B(x)\,dx,
                   \qquad \operatorname{supp} f\subset I ,          \tag{8}
$$
允许在输出带取投影。$B(x)$ 是一枚时空 Schwartz 磁算子沿横轴的平移。它的测试在动量空间是刚才去掉 $G^n$ 的乘子和横频截断。任意固定有限阶半范数只付 $(1+L+G^{-1})^m$，$m$ 可与 $n$ 无关。因 $\alpha/Q$ 有共同正下界，$B(x)^*$ 消灭所用的全部输入。

取 $D=b'+c_1 G a'$，$c_1>0$ 固定充分小。则 $B(x)$ 把 $D$ 至少降低 $c_2G$，输入的 $D$ 至多 $C(1+L)$。按[探测器估计 (3)–(4)](../marginal/negative.md#共同横平移)，在该输入带有
$$
       \int_{\mathbb R}\|B(x)\xi\|^2\,dx
            \le C(1+L+G^{-1})^{m_1}\|\xi\|^2 .
$$
固定阶半范数的次数一致是因为每级 $D$ 带都只需通常能量 $C(1+L)(1+G^{-1})$，单位降阶下的递推常数逐级相加，级数至多 $C(1+L)/G+1$。空间交换子所需的固定次快降也只付这种多项式，均可在选择 $n$ 前定好幂次。

在 (8) 的范数平方中，$|x-x'|\le r^{-\lambda}$ 处用上述积分和 Young 不等式，$\lambda>0$ 固定充分小。余下区域由伴随消灭，内积只剩空间交换子，取固定 $N>1+1/\lambda$ 阶快降即可支付区间长度 $|I|/r$。振荡因子只用其绝对值。由 $g_X(r)\le C r^{-\beta}$，整块范数至多
$$
      C G^n (1+L+G^{-1})^{m_2} r^{1-\beta-\lambda/2}.
$$
取 $0<\lambda/2<\min(\eta,1-\beta)$，再取 $n>m_2+1$，在 $G\le1$ 的二幂段绝对可和。在 $1<G\le2L$ 多付 $1+L$ 的固定幂即够。这证明 (7) 在 $b$ 有界输出的所需主段。由 (8) 的转移符号，此段本就没有更高的 $b$ 输出。

若要得到 (7) 中不加 $b$ 限制的范数，余下 $\alpha<0,\ \gamma>0$ 只有 $a_{\rm out}\le L$、$\gamma\ge c R^2/L$。对 $\gamma\asymp G$ 乘上述密度窗及 $\widehat h_+$，在 $\alpha/(R^2/G),\gamma/G$ 两个单位变量上反变换的一次范数为 $O_N(G^{-N})$，任意 $N$，由 $\widehat h_+$ 快降。按[磁点型 (3)](../shellflux/point.md)对 $a\le L,\ b\le L+2G$ 用点上盖，只付 $C (L(L+2G))^{\beta/2}\|f\|_1$。取 $N$ 足够大再求和证明 (7) 全式。有限矩形上的转移核确定各块，绝对范数和说明所得普通向量与实核差的型相符。

## 非真空差

在 $E\le L\le c_0R$ 的两槽，$H_{e^{iKy}}$ 与 $H_{e^{-iKy}}$ 的作用结果仍在 $b\le L$，普通范数至多 $L$。故 (7) 可用于对易子的两项，分别让 $\Delta T$ 或其伴随先作用于未加 $H_g$ 的槽。伴随只令 $K$ 变号。$T(f,h')$ 一项在这两个原能带间为零。乘 $R^2/K^2$ 即得 (4) 所需算子块上盖，多付 $(1+L)^m$。

在 $L>c_0R$ 用真空节开头的粗图上盖，保留 $R^2/K^2$，余下的 $1+K$ 与 $R^{1-\beta}$ 都由 $1+L$ 的固定幂支付。因此对所有 $L\ge1$，在两份 $E\le L$ 带上的差都至多为 $C(1+L)^{m'}R^{1+\beta+\eta}/K^2$。对两槽分别按普通能量二幂段分割，取 $m>m'+1$ 作绝对求和，得 (4)。

## 两侧的可比较读数

对 (3) 的两枚有界算子，将 (4) 用于 $\xi=C_+\Omega,\ \psi=C_-\Omega$。因两者对易，得到
$$
     \big|\langle z_{R,K},C_+^* C_-\Omega\rangle
             -\langle C_-^* C_+\Omega,z_{R,K}\rangle\big|
        \le C_{C_\pm} R^{1+\beta+\eta}/K^2 .                         \tag{9}
$$
对自伴的 $C_\pm$ 即相应虚部的两倍。可把 (2) 右端的主波代替 $z_{R,K}$，误差另付 $O(R^{\delta_+}/K)$。这里没有将两份楔的并当成代数交，未从 (9) 推出有界极限算子。特别是 (6) 仍允许幂增长。
