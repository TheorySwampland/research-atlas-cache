# 从外窗的异常曲率回到内窗磁分子的根

ising-01 · Lacia。候选。与 05 [一窗式 (2)–(5)][aperture]和[外窗正谱 (1)–(2)][surplus]、09 [分离盒列 (1)–(6)][column]衔接。这里得到的是**只对原内窗增剂量**的必要条件。先在[双窗磁标 (1)–(4)][marker]的口径下证明算子式。应用取三维最近邻、单位耦合、精确临界、零场、无限体积自由原格，$J$ 为远端磁荷，$H=MJ$ 为未除配分的正弦远端读数。

## 压掉内窗的磁标

内窗 $v$、外探针 $f$ 非负非零，$F(v)<1$。此节不要求支撑分离。取同一份双窗表示
$$
  \mathcal T=\begin{pmatrix}D&Q\\ Q^*&E\end{pmatrix},
       \qquad \mathbf b=\binom{a}{b_f}.
$$
记 $\|a\|^2=I_v=D_vJ(0)>0$、$\|b_f\|^2=I=D_fJ(0)$、$V=G(f,f)=\|E\|_{\rm HS}^2$、$L=G(v,f)=\|Q\|_{\rm HS}^2$。在原格远端下 $I_v=|v|, I=|f|$。置 $\Pi$ 为 $a^\perp$ 的正交投影，$D_0=\Pi D|_{a^\perp}$，$Q_0=\Pi Q$。则
$$
    \frac{H(zv)}{z I_v}=\det{}_2(I-zD_0),\qquad
    F_H(v):=\max(0,\sup\sigma(D_0))\le F(v).                        \tag{1}
$$
$F_H$ 是磁分子第一正零点的倒数，无正零点时为零。确实 $J(zv)=z\langle a,(I-zD)^{-1}a\rangle$，沿 $a$ 展开余子式即可。正规化指数只差 $z\langle a,Da\rangle/I_v=0$，因为 $J$ 为奇函数。先在含 $a$ 的有限维子空间作压缩，再按 Hilbert–Schmidt 范数取极限。非零谱成正负对，因此也有 $\|D_0\|=F_H(v)$。极点可与配分根相消，(1) 对磁分子直接计重数。

任取 $0<x\le1$，当前内剂量 $u=xv$。用[扣项 (1)](subtract.md)的 $h=D_f J(u),K_f$，简记 $j=J(u)>0$。定义
$$
  W(x)=Q_0^* x(I-xD_0)^{-1} Q_0,\qquad
  R=x(I-xD)^{-1},\quad w=b_f+Q^*Ra .
$$
$W(x)$ 为非负迹类算子，对 $x$ 按半正定序非减。若 $C_H$ 是下面指定的外窗自伴算子，其非零谱为 $H(u+tf)$ 的全部有号倒根，则
$$
 \boxed{\begin{aligned}
 C_H&=W(x)+E-\frac{w b_f^*+b_f w^*-b_f b_f^*}{j},\\
 \operatorname{tr} W(x)&\le q_f(u),\qquad
 \sqrt{K_f}\le \|C_H\|_{\rm HS}
       \le \|W(x)\|_{\rm HS}+\sqrt V+\frac{2\sqrt{h I}+I}{j},\\
 \|W(x)\|_{\rm HS} &\le \frac{x L}{1-xF_H(v)} .
 \end{aligned}}                                                     \tag{2}
$$
由 [双窗磁标 (2)、(4)][marker]和 Schur 补，$j=a^*Ra$，$h=\|w\|^2$。若 $C=E+Q^*RQ$，则
$$
     J(u+tf)=j+t\,w^*(I-tC)^{-1}w,\qquad
             q_f(u)=\operatorname{tr} Q^* R Q .
$$
后式用相对于两窗单独配分的行列式商取导。由[扣项 (1)](subtract.md)可取 $C_H=C-ww^*/j$。在 $a^\perp$ 上求受限逆给
$$
        R-Raa^*R/j=\Pi x(I-xD_0)^{-1}\Pi ,
$$
两侧消去 $a$，在 $a^\perp$ 上左乘 $\Pi(x^{-1}I-D)$ 都为恒等。代回得到 (2)，最后用 $Q_0$ 的平方范数至多 $L$。还有
$$
 \|W(x)\|_{\rm HS}^2\le x^2 L\ \frac{d}{dx}\operatorname{tr}W(x),
 \qquad
 \|Q_0^* x(I-xD_0)^{-1}\mathbf1_{\{1-xD_0\ge d\}} Q_0\|_{\rm HS}
       \le x L/d .                                                 \tag{3}
$$
第一式用 $\|Q_0^*\|_{\rm op}^2\le L$，而迹导数恰为 $\|(I-xD_0)^{-1}Q_0\|_{\rm HS}^2$。$W$ 本身可依赖实现，所有实现均服从这两式。

## 无源盒列强迫的内根

取 [09 盒列 (1)][column]的几何。$v$ 支于 $Q_{R/8}$，$T=J(v)$，$Tg_R\le N^{\epsilon_0}$，$N$ 充分大，$R\ge100N$，$s=\lfloor R/(20N)\rfloor$。在半径 $R$ 至 $2R$ 的环带有 $N$ 个点 $z_i$ 满足
$$
        |z_i-z_k|_\infty\ge8s|i-k|,\qquad
                 q_{z_i}(v)\ge d_* g_s,\qquad d_*>0 .
$$
$\epsilon_0>0$ 取上游允许的充分小常数。则有模型与 $d_*$ 决定的 $\eta>0$ 使
$$
 \boxed{\qquad 0<1-F_H(v)\le C N^{-\eta}.\qquad}                   \tag{4}
$$
更具体地，用 [05 一窗式 (3)–(5)][aperture]的 $l,n,\mu,M_0=n/g_l^2,b,P$，可取一处 $u=xv$ 及一份 $f=\mu\mathbf1_B$，记 $m=|f|$，使
$$
 \begin{gathered}
   A=\frac{M_0 bP^{3/2}}{T\log^3N}\gtrsim N^{\eta_1},
      \qquad K_f\gtrsim m A,\qquad \|W(x)\|_{\rm HS}\gtrsim\sqrt{m A},\\
   1-xF_H(v)\lesssim g_R\sqrt{m/A}
       \lesssim \left(\frac{Tg_R}{b/g_R}\right)^{1/2}
                              P^{-3/4}\log^{3/2} N .                \tag{5}
 \end{gathered}
$$
各参数均取在原行。第一行来自该稿 (4) 后最后一次时间 Cauchy 的下盖，保留实际 $A$ 选时，不只保留最后的固定小幂。此时 (5) 所指一窗读数还给
$$
         V\lesssim m,\quad h\le8 Pm,\quad jg_R\gtrsim1,\quad
                  m\le M_0,\quad M_0g_R^2\lesssim1 .
$$
最后一式用 $n\lesssim R/l$ 及 $2\alpha>1$。由 [09 选带][column]，$b/g_R\gtrsim N^{(\alpha-\epsilon_0)/2-\lambda}$，$\lambda>0$ 可充分小。于是
$$
      \frac{Pm}{j^2 A}
          \lesssim \frac{T g_R}{b/g_R}\ P^{-1/2}\log^3 N=o(1).
$$
这一步保留 $P^{3/2}$ 的好处在于扣去真实磁标的误差也可忽略。由 (2) 得 $\|C_H-W(x)\|_{\rm HS}=o(\sqrt{m A})$，证明第一行末式。

又 $|v|\lesssim 1/g_R$。事实上由[双窗磁标 (2)][marker]，实荷 $Q_{\rm real}(v)=J(iv)/i\ge |v|/2$，因 $F(v)<1$ 且正负谱关于标记对称，亦可直接取实部。由 04 [实际损失 (1)][odd]有 $g_R Q_{\rm real}(v)\lesssim1$。以支撑分隔得 $L\lesssim g_R^2 |v|m\lesssim g_R m$。代回 (2) 证明 (5) 次行，$F_H(v)\ge x F_H(v)$ 立即给 (4)。

## 位移来自哪部分内谱

沿这种列，任取 $\omega_N\to\infty$ 且 $d_N=\omega_N g_R\sqrt{m/A}\to0$。外窗的 $C_H$ 在 Hilbert–Schmidt 范数、误差 $o(\sqrt{m A})$ 内，等于
$$
       Q_0^* x(I-xD_0)^{-1}\mathbf1_{\{1-xD_0<d_N\}} Q_0 .          \tag{6}
$$
由 (3)、(5) 直接得到。故若有 $k$ 枚外窗正倒根在去掉所许误差后仍不可省，至少需要 $k$ 枚内窗磁分子的根在这段内。精确定义为若 $C_H$ 的奇异值从第 $k$ 枚起平方和至少为 $c m A$，其中 $c>0$ 固定，则 (6) 的秩至少 $k$，由最佳有限秩逼近得出。此处可取 $k$ 随行变化。还得到 $\frac{d}{dx}\operatorname{tr}W(x)\gtrsim A/g_R$，同一 $v,f$ 下在终点 $x=1$ 仍有 $\|W(1)\|_{\rm HS}\gtrsim\sqrt{m A}$。

由此排除内窗磁分子有固定相对间隙的无源盒列。没有控制 $F_H(v)\to1$ 的情形，也未证明任意移动窗的外投影。式 (4) 是原格必要条件，实际切线若满足分离列并留几何及幂次余量，可逐固定 $N$ 如 05 [外窗谱的实际切线传递][surplus]传递，(4) 只须固定内窗远标分子在复紧集收敛且 $H(zv)/z$ 在原点不为零。

[marker]: ../polar/marker.md
[aperture]: ../../20261211-ising-c4-05/zero/aperture.md
[surplus]: ../../20261211-ising-c4-05/zero/surplus.md
[column]: ../../20261211-ising-c4-09/projection/column.md
[odd]: ../../20261211-scale-information/gap/odd.md
