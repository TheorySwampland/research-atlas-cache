# 一般终端的薄层与谱端模

ising-01 · Lacia。候选。接[放大稿](amplification.md)、[定量放大 (8)–(9)](packet.md#量化放大次数)、[相位反测 (1)](phase-test.md#首根余量必须极薄)及 05 端[清环 (1)–(2)](../../20261211-ising-c4-05/zero/barrier.md#结论)。分离团另有更强的[三次门槛](transition.md)。本页不要求预先分团，允许有未分团的背景。

## 结论

沿用[放大稿 (1)](amplification.md#条件与结论)的全部假设。特别仍需同窗三次统一严格差。$a=1+c_0\kappa,\ b=1-c_0\kappa,\ \Theta$ 也按该稿选取。对非空非负有界紧支体窗，取任一满足下式的模 $r(\kappa)\to0$，可预先要求 $r(\kappa)\ge2\kappa$，
$$
          \frac{\kappa J_Z(a u)}{|u|}\le r(\kappa)
                         \quad(F_Z(u)\le1-\kappa,\ F_W(u)\le1).
$$
可由[总质量谱端 (2)](../rank/mass.md#量词与结论)及[放大稿 (4)](amplification.md#两种首次接触)得到。$\beta$ 是滑动上幂。取
$$
                    0<\lambda<(1-\beta)/3 .
$$
若 $F_W(f)\le1$，且 $f$ 几乎每个 $x$ 有半径 $r_x>0$ 使
$$
 \boxed{\qquad
         F_Z(f\mathbf1_{Q_{r_x}(x)})\le1-\kappa,\qquad
         \sup_{s\ge r_x} g(s) f(Q_s(x))
                                  \le \kappa r(\kappa)^{-\lambda},
 \qquad}                                                           \tag{1}
$$
则在 $\kappa$ 充分小时有
$$
 \boxed{\qquad
      F_Z(af)<1,\qquad
       J_Z(a u)<\Theta J_W(bu)\qquad(0<u\le f).
 \qquad}                                                           \tag{2}
$$
右边的质量门槛允许乘任意固定倍，缩小 $\kappa$ 即可。还存在固定 $p<1$，使 $\sup_{0<u\le f}\kappa J_Z(a u)/|u|\le r(\kappa)^p$。此处的模只需上盖指定终端球内的全部子窗。若只取这些子窗的模，第一次接触时排除弱星空极限可对每枚固定窗另用小质量时的正分式，见文末。

## 只要求插值后的壁费用小

在[线性稿 (4)](linear.md#叶奇部的一份插值)的单场条件下，令 $s$ 是盒 $D$ 的最长边，虚源 $v$ 支在盒内，$F(v)\le1-c\kappa$，$d_D$ 为壁距。取
$$
    B=g(s)J(v),\qquad
    L_D=\frac1\kappa\int_D g(d_D)(s/d_D)^{a_0}\,dv,\qquad
      \zeta=\frac{a_0}{2+\beta+a_0},\qquad 0<a_0<1-\beta .
$$
若 $B^\zeta L_D^{1-\zeta}$ 充分小，则整个剂量段的归一消息仍满足
$$
            \|o_D\|_\infty+\|e_D\|_\infty^{1/2}
                           \lesssim B^\zeta L_D^{1-\zeta}.
                                                                    \tag{3}
$$
不需要 $L_D$ 有上盖。若 $B/L_D$ 不小，直接用线性稿。若比值小，置 $\tau=(B/L_D)^{1/(2+\beta+a_0)}$，则
$$
              \tau^{a_0} L_D=\tau^{-2-\beta} B
                                     =B^\zeta L_D^{1-\zeta} .
$$
记共同值为 $P$。这里不能只将内核单独投影到外壁，再对薄层用一致范数误差。两份消息相乘时还要控制内核在其自身壁上的模。以下用多层给壁与几何剂量退步。

### 等宽薄层与递增的剂量余量

按[退步稿 (3)–(5)](retreat.md#有限层内壁)的记号从外至内编号 $j$，第零张壁为原壁，第 $j$ 张壁在距离 $s_j\in[(3j-1)\tau s,3j\tau s]$ 处，记 $\phi_j(t)$ 为只保留该壁内部源时的全正壁相位。选固定 $0<c_1<\min(c/4,1/16)$。所有内图的格上首根至少为 $A=1+c_1\kappa$，由删域单调及固定窗传递。固定小常数 $\delta>0$，置
$$
                t_j=A-c_1\kappa(1+\delta)^j .
$$
取 $N$ 为首次 $t_j\le1/2$ 或 $(1+\delta)^j\ge\tau^{-a_0}$ 的编号。则 $t_N\ge1/3$，且 $N\le C(1+\log(1/\tau))$。因 $\tau$ 可预先要求足够小，$6N\tau$ 足够小，所有盒共同长宽比有界。每个固定试验的 $N$ 有限。

选择这些内壁使
$$
 \begin{aligned}
      &\int_{\{d_D>s_j\}}g(d_D-s_j)\,dv
                             \lesssim \kappa L_D,\\
      &\int_{\{s_j<d_D<s_{j+1}\}}
                     g\big(\min(d_D-s_j,s_{j+1}-d_D)\big)\,dv
                             \lesssim (1+j)^{\beta+a_0}\kappa P .
 \end{aligned}                                                       \tag{4}
$$
首行还可将距原壁大于 $6(1+j)\tau s$ 那一部分单独上盖为 $C\int g(d_D)\,dv$，近壁部分则按第二行的量级上盖。确实对每个 $j\ge1$ 在自身区间平均，距原壁至多 $6(1+j)\tau s$ 的部分费用至多是 $C g(\tau s)$ 乘该部质量。用原带幂费用和滑动上幂即为 $C(1+j)^{\beta+a_0}\tau^{a_0}\kappa L_D$。每张壁选此费用合用位置即可，$j=0$ 直接用原权。由 $N$ 的对数上盖有 $(1+N)^{\beta+a_0}\tau^{a_0}\lesssim1$，得首行。薄层两端分别按各张壁的近区上盖。

### 一次退步

给大固定数 $K$，假设 $K P$ 充分小。若 $j<N$ 且 $\phi_j(t_j)\ge K P$，则
$$
                     \phi_{j+1}(t_{j+1})> K P .
                                                                    \tag{5}
$$
由[相位反测的正核缩放](phase-test.md#首根余量必须极薄)，因为 $t_{j+1}=t_j-\delta(A-t_j)$ 且 $t_j>1/2$，有 $\phi_j(t_{j+1})\ge K P/2$。若下一张壁相位至多 $K P$，按[退步稿 (5) 的证明](retreat.md#向内退一个剂量)，内核在其自身壁上的归一消息减一为 $O(KP)$，奇部递增。投影到第 $j$ 张壁后奇部至多
$$
                C\tau^{-2-\beta}B+o_{\rm grid}(1)
                                  =C P+o_{\rm grid}(1).
$$
这是[线性稿 (7)](linear.md#外壁小片)的外片与中转上盖，常数不依赖 $K$，只要求 $K P$ 在固定小区间内。中间薄层在剂量 $t_{j+1}$ 的首根倒数余量至少 $c_2\kappa(1+\delta)^{j+1}$。故[给壁稿 (2)](../rank/wall.md#有限图)及 (4) 第二行给薄层消息减一的上盖
$$
                 C(1+j)^{\beta+a_0}(1+\delta)^{-j}P\le C'P .
$$
合并时分母仍为一加两枚居中消息的配对。故整份相位至多 $C''P+o_{\rm grid}(1)$，提升无跳跃，因为更早剂量也有同样的小消息上盖。取 $K>4C''$，再取充分晚的格即证 (5)。这里几何增大的剂量余量抵消了退至第 $j$ 层的多项式费用。

### 最深一层

若 $(1+\delta)^N\ge\tau^{-a_0}$，则[鬼相位 (1)](../../20261211-ising-c4-09/ghost.md#结论)及 (4) 首行给 $\phi_N(t_N)\lesssim L_D(1+\delta)^{-N}\le P$，按格极限上盖理解。若先有 $t_N\le1/2$，近壁部分用 (4) 后的细分和 $\kappa(1+\delta)^N\lesssim1$，仍至多花费 $C P$。远壁部分用
$$
       \int_D g(d_D)\,dv\lesssim
                (g(s)|v|)^{a_0/(\beta+a_0)}
                    (\kappa L_D)^{\beta/(\beta+a_0)}
                                         \lesssim P .
$$
这是 $g(d_D)\lesssim (s/d_D)^\beta g(s)$ 及 Hölder，末步用 $g(s)|v|\le B$，$B/L_D$ 小且 $a_0/(\beta+a_0)>\zeta$。如此两种停止方式的相位都至多 $C P$。取 $K$ 还大于这一常数的两倍，由 (5) 即得 $\phi_0(1)\le K P$。全段相位单调，按[小相位递增 (4)](monotone.md#条件虚场的奇部本身递增)的模振荡及居中证明 (3)。这一步只需 05 的[中转 (1)、(3)](../../20261211-ising-c4-05/relay.md)，不需要它的清环屏障。

## 回到完整终端树

在[切分稿](cut.md#树和估计)中可令 $a_0$ 任意接近 $1-\beta$。确切地取 $\beta/3<\eta<1-\beta,\ 0<a_0<\eta$。原陈述中较强的 $a_0<\eta-\beta/3$ 可放宽，因为[收链证明](cut.md#从盒质量换回壁积分)只需 $3(\eta-a_0)>0$，带权版同样只需 $3(\eta-a_0-\sigma)>0$，见[磁荷稿 (4)](threshold.md#证明加权树估计)。其余各处取 $0<\sigma<\min(a_0,\eta-a_0,\gamma_0)$，$\gamma_0$ 是投影核的小幂。特别 $\beta+a_0<1$ 与切面平均保留。

先取 $a_0$ 使 $\zeta>\lambda$，再取 $\lambda/\zeta<p<1$。记 $r=r(\kappa)$，在[放大稿 (5)](amplification.md#两种首次接触)的同时首次接触中用
$$
                 L=r^{-\lambda},\qquad \nu=r^p .
$$
原几何保证 $g_C h(C)\lesssim L\kappa$。三份壁权及 $H=X+V$ 满足[放大稿 (7)](amplification.md#用较小一侧统一计价)，关键的小量为
$$
               L\nu^\zeta\to0,\qquad
              \sup_{\tau\le K_0\nu^{-1/3}}\tau L\nu
                    \le K_0 r^{2p/3-\lambda}\to0.
                                                                    \tag{6}
$$
前者适用于 $Z$ 侧。物理叶在 (3) 的右端至多为 $C V_D$，因为叶上 $B\lesssim U_D$，$L_D\lesssim Y_D$。所以尽管 $Y_D$ 本身可大，仍有[放大稿 (8)–(9)](amplification.md#用较小一侧统一计价)。其误差中 $L$ 只通过 $L\nu^\zeta$ 和 $L\nu$ 出现。后者适用于 $W$ 侧。每组底盒退去固定比例的薄条，源有固定比例的壁距，故直接按[分离团稿 (6)](packet.md#两侧的组估计)在矩形上应用 05 清环，得[放大稿 (11)](amplification.md#底盒消息)，不要求 $L$ 有界。其它逐组与随机薄条估计不变。故按固定精度有[放大稿 (12)](amplification.md#一次放大)，全部常数一致。

采用[定量放大 (8)–(9)](packet.md#量化放大次数)的证明。现在子表换成所有子窗，权 $P(E)$ 换为 $r\,|u|/\kappa$，接触倍率 $B_*= \nu/r$，叶磁荷由此权上盖。首步仍先排除比例接触。以后每次若
$$
          J_W(bu)\ge t_j\big[J_Z(au)-R_j r\,|u|/\kappa\big]
$$
对接触窗的全部子窗成立，则用提前停下的组底和内核自身的子窗序，得到 $t_{j+1}=H_0t_j^3,\ R_{j+1}=C_5(1+R_j)$，有效至 $t_*=K_0\nu^{-1/3}$。超过时只把系数降到 $t_*$，最后一次放大到 $H_0 K_0^3/\nu$。总次数至多 $C+\log_3(1+|\log\nu|)$，故末次 $R_j\le C(1+|\log\nu|)^C$，有 $R_j r=o(\nu)$。在接触窗 $J_Z(ah)=\nu |h|/\kappa$ 上，预取 $H_0 K_0^3>2 C_b$ 即与 $J_W(bh)\le C_b |h|/\kappa$ 矛盾。

若 $r$ 只控制终端子窗，第一次接触仍可取到。在固定试验下，质量趋零的 $u\le f$ 满足 $F_Z(u)\to0$，由共同密度上盖与二点可积性。正分式即给 $J_Z(au)\le2|u|$，而 $\nu/\kappa\to\infty$。比例接触对小首根倒数也由[终端稿 (4)](stopping.md#选取第一枚接触子窗)排除。故可取弱星非空极限，随后所有物理叶均包含在某枚指定终端球内。若在限制半径下端时另用了统一的小半径，其子窗由上述 $2|u|$ 上盖及 $r\ge2\kappa$ 支付。至此证得 (2) 及所述上盖。

## 余下的区间

若 $1-F_Z(f)=o(\kappa)$，以 $\kappa$ 的首次达到半径按[终端稿 (11)](stopping.md#尚存的尺度问题)选球，则必有同时满足 $F_Z(f\mathbf1_{Q_s(x)})\ge1-\kappa$ 及
$$
              g(s) f(Q_s(x))\ r(\kappa)^\lambda/\kappa
                                       \longrightarrow\infty
$$
的球。这里采用统一的全窗模。这个条件仍允许该球的原始归一质量趋零，未消去一般嵌套列。
