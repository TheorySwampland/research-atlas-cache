# 任意子表的全部低质量尺度合计只占趋零的三点能量

Lacia，ising-max-04（t180）。候选。强化 3145c255 [弥散子表 (1)–(7)](diffuse.md)。本页用同一前提，不要求整份子表弥散。用本批[反复开始 (1)–(6)](restart.md)、[小胞命中 (1)–(5)](capture.md)。

## 陈述

取上述弥散子表稿中 $Z_n,W_n$，题定三维临界 Ising 实际磁切线的正倍数，二点根全尺度统一可比，$g=g_W$。对任意共同比例换长并同除 $g$ 的极限对，要求首根最优比至少一，且同窗三次磁荷有统一严格差。取立方宿主内等距网格的真最优表 $w_n$，按 $F_{W_n}(w_n)=1$ 归一，$F_{Z_n}(w_n)=\rho_n\to1$。任意半开二进立方网格 $\mathscr D$ 可随行变化，未必与宿主网格相同。对 $0<\nu\le w_n$、$D\in\mathscr D$ 写
$$
             b_D=g_{r_D}\nu(D),\qquad
                   \mathcal B_D=b_D^2\nu(D)
$$
用边长 $r_D$。则
$$
       \boxed{\qquad
          \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
          \ \sup_{\nu,\mathscr D}
               \frac1{|\nu|}\sum_{D:\ b_D\le\epsilon}
                            \mathcal B_D=0 .
       \qquad}                                                     \tag{1}
$$
不要求有固定首根余量的扩大盒。$b_D$ 在其它尺度可以有固定正下盖。特别若 $a\le w_n$，$\mathcal S$ 是任意一批 $g_{r_D}a(D)\le\epsilon$ 的胞，则 (1) 给
$$
        \sup_{0<\nu\le a}
               |\nu|^{-1}\sum_{D\in\mathcal S}
                          g_{r_D}^2\nu(D)^3=o(1)                   \tag{2}
$$
于 $\epsilon\to0,n\to\infty$。分母是试验 $\nu$ 自己的质量。由正核能量和 (1)，任意近根子表中三点能量不能由大量各自都弱的尺度产生。

## 保留一批指定胞

反设沿一列 $\epsilon_n\to0$ 有有限子批 $\mathscr B\subset\{D:b_D\le\epsilon_n\}$，$\sum_{\mathscr B}\mathcal B_D\ge c|\nu|$。按小胞命中稿先定绝对 $A,K_0$。用弥散子表稿 (4)–(6) 的选盒过程，只从这一批中剔除坏胞，把固定的 $64$ 换成 $K_0$。其论证中对比值 $\nu(D)/p(LD)$ 小的胞仍按各自二幂档处理。对固定 $L,\delta$，若 $g_{r_D}p(LD)\ge\delta$，本批比值就至多 $\epsilon_n/\delta$。网宽以下用各格密度上盖和 $\epsilon_n$ 的较小者。宿主边长以上用 $b_D\le\min(\epsilon_n,C(H/r_D)^\alpha)$，由 $g_H|w|\lesssim1$，沿二幂尺度平方可和并逐项趋零。其余按原稿，不用 $b_*(\nu)\to0$。因此还余至少 $c|\nu|/2$，且每个保留胞一致有
$$
      l/r_D\to0,\qquad (r_D/H)^3=o(g_H\nu(D)),\qquad
        q(K_0D)\le K\nu(D),\qquad
                       g_{r_D}q(L_n D)\to0                       \tag{3}
$$
于固定 $K$ 和某列 $L_n\to\infty$。$q$ 为相应原表在两侧的磁荷之和。

在余下胞中取不交极大者。存在一个极大胞 $D_0$，满足
$$
             \sum_{D\subseteq D_0,\ D\text{ 保留}} \mathcal B_D
                                     \ge c\,\nu(D_0)/2 .
$$
取顶盒 $P$ 以 $D_0$ 中心附近最近网格顶点为心，半宽 $3r_{D_0}$ 取最近整格。$D_0\subset P\subset K_0D_0$，$q(P)\le K\nu(D_0)$，且 $g_{r_P}q(P)\to0$。去掉 $r_D\ge r_{D_0}/(4A)$ 的胞，只去掉固定多层，费用不超过 $C_A\epsilon_n^2\nu(D_0)$。余批 $\mathscr B_0$ 满足
$$
             \sum_{\mathscr B_0}\mathcal B_D\ge c'\,q(P),\qquad
                           d(D,P^c)\ge2A r_D .                     \tag{4}
$$

## 一棵树同时读整批胞的期望

对 $\mathscr B_0$ 取小胞命中 (2) 的 $\xi_n$，给定任意充分小固定 $\epsilon_0>0$，再取反复开始 (2) 的树。顺序可如此，因为 $\xi_n$ 对全部满足密度上盖的树共同。每枚 $D$ 在成功时指定一枚 $C\in\mathcal G$，有 $D\subset C$，$A r_D/4\le r_C\le A r_D$。于是
$$
                    \mathcal B_D\le C_A g_{r_C}^2 q(C)^3=C_A B_C.
$$
固定 $C$ 只可能为 $C_A$ 枚原二进胞所指定。将每项乘其成功指示再求期望，有
$$
              \tfrac12 c' q(P)\le C_A' E\sum_{C\in\mathcal G} B_C
                                       \le C_A'\epsilon_0 q(P).
$$
这与 $\epsilon_0$ 可任意小矛盾。故 (1) 成立。

若按 01 三点核 (3) 与 09 首根能量将全部尺度求和，(1) 蕴涵弥散子表稿 (2)。本证明只复用该稿的截顶荷选盒步骤。尚未从 (1) 排除一长列各自都达到固定质量的盒链。
