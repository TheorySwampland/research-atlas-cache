# 动态障碍之间的分隔壁

ising-05 · Lacia。纯几何候选，引[合并稳定、外部密度和时钟 (1)–(3)](packing.md)。为[任意壁相位](wall.md)同时处理中心靠近大障碍和沿壁有许多小障碍的情形。距离全用最大范数。保留 $H(P)\le\delta^2$，符号与合并稿相同。

## 可用尺度和分隔壁

存在固定 $\gamma,c_0,c_*,C_0>0$、$U_0<\infty$。取 $s\ge1$，$x$ 为格站，令 $t\le t_0$，要求
$$
       d(x,B_i(t_0))\ge\gamma\min(s,R_i(t_0))\qquad\text{对全部盒}.
$$
给定任一 $d\ge1$，写 $\theta_d=g_d(\mu_{t_0}-\mu_t)(Q_{8d}(x))$。则可取实尺度 $u$ 满足
$$
  \boxed{\begin{gathered}
        c_*\min(s,d)\le u\le d/4,\qquad
        u\ge c_*d\,\theta_d,\\
        d\ge D_x\quad\Longrightarrow\quad u\ge c_* d .
  \end{gathered}}                                                   \tag{1}
$$
若 $u\ge U_0$，存在非空有限格站集 $T$，满足
$$
 \boxed{\begin{gathered}
       T\subseteq Q_{u/2}(x)\setminus Q_{c_0 u}(x),\\
       T\text{ 分隔 } Q_{c_0 u}(x)\text{ 与 } Q_{u/2}(x)^c
                         \text{ 间的所有最近邻格路},\\
       d(T,B_i(t))\ge\gamma\min(u,R_i(t))\qquad\text{对全部盒}.
 \end{gathered}}                                                     \tag{2}
$$
并且
$$
                        \boxed{\quad H(T)\le C_0\delta.\quad}        \tag{3}
$$
$T$ 允许有格厚度。无需它是立方体表面。大盒的影响放在选择 $u$ 时处理，此后只在一个固定比例的径向区间平均。

## 两盒间的间距

以下所有盒均取时刻 $t$ 的稳定表，记 $R\ge r$ 为两枚半径，$l$ 为间距。其最小包盒半径至多 $R+r+l/2$。由合并稿 (1) 及 $Rc'(R)\le b c(R)$，$b<1$，
$$
 c(R)(r/R)^b\le c(r)\le c(R+r+l/2)-c(R)
                         \le b\,c(R)(r+l/2)/R .
$$
故
$$
                  l\ge 2(b^{-1}-1)R^{1-b}r^b .                    \tag{4}
$$

取小常数 $\rho>0$，仅依赖 $b$。要使尺度 $u$ 满足
$$
         R_i\ge u/10\quad\Longrightarrow\quad d(x,B_i)\ge\rho u .
                                                                    \tag{5}
$$
先试 $u_0=d/4$。若成功即取 $u=u_0$。此时 $\theta_d\lesssim\delta$，由合并稿 (2) 在 $d\le D_x$ 得到，其余由 $H(P)$ 直接上盖。若失败，取一枚 $R\ge d/40$、距中心 $h<\rho d/4$ 的盒。由于早盒在晚盒内，$h\ge\gamma\min(s,R)>0$。合并稿 (3) 给 $h\gtrsim d\theta_d$。此时必有 $d<D_x$，否则设盒心 $y$，便有
$$
               R\le\varepsilon_0 D_y
                     \le\varepsilon_0 (d+h+R)
$$
与 $R\ge d/40$ 矛盾，预取 $\varepsilon_0$ 足够小即可。

现在改取 $u=h$。原盒满足 (5)。若另有半径 $r\ge h/10$ 的盒距中心不足 $\rho h$，两盒间距至多 $(1+\rho)h$。而 (4) 使间距至少为 $2(b^{-1}-1)R^{1-b}(h/10)^b$，包括 $r>R$ 的情形。由 $h/R<10\rho$，取 $\rho$ 充分小即矛盾。故 (5) 与 (1) 同时成立。只退一次尺度，不必在一串更小的障碍上重复付时钟。

## 一条路径可以免费穿过的距离

将各盒扩大为
$$
          B_i^+=Q_{R_i+2\gamma\min(u,R_i)}(x_i).
$$
定义伪距离 $p$ 为允许在每一 $B_i^+$ 内任意两点间免费跳跃的最大范数路长下确界。等价地，取有限条通常线段的长度和，允许相邻段的接头在同一扩张盒内。它不大于普通距离，沿实线段连续，在每一枚扩张盒上常值。允许扩张盒相交。

考虑从 $x$ 出发的一条费用 $L$ 的路径。只需考虑每个扩张盒至多跳一次的路径，重复时可从首次入口跳到末次出口。若至少有一跳，取所用原盒的一枚最大者，半径 $R$，设其余半径的和为 $A$。这组原盒的最小包盒半径 $m$ 满足
$$
            m\le R+A+2\gamma(u+A)+L/2 .
$$
事实上依跳跃次序，从任一盒中任一点到任一不同盒中任一点，普通距离至多由其间各扩张盒直径之和加 $L$ 支付。同一盒内两点也由此上盖。最大范数下最小包盒半径为直径的一半。由[合并稿 (1)](packing.md)对所用这一组盒的稳定性，有
$$
 \frac{c(R)}R A\ \le\ \sum_{i\ne *}c(R_i)
    \ \le\ c(m)-c(R)
    \ \le\ b\frac{c(R)}R\bigl[A+2\gamma(u+A)+L/2\bigr] .
$$
取 $b(1+2\gamma)<(1+b)/2$，即得
$$
            A\le C_b(\gamma u+L).
                                                                    \tag{6}
$$
除最大盒外，任意多次免费穿越的长度均已在 (6) 内。到最大原盒的距离至多 $L+2(1+2\gamma)A+2\gamma u$。因此可再取 $\gamma$ 和 $\lambda>0$ 足够小，使 $L\le 4\lambda u$ 时该距离严格小于 $\rho u$。由 (5) 最大半径必小于 $u/10$。整条路径的普通端点距离至多 $2R+C'_b(\gamma u+L)$，再取小常数即可使之小于 $u/3$。无跳跃时同样成立。特别有
$$
                  \{y:p(x,y)\le 3\lambda u\}\subset Q_{u/3}(x).
                                                                    \tag{7}
$$
参数次序为先定 $b,\rho$ 和 $\varepsilon_0$，再定 $\gamma,\lambda$，再在合并稿取 $R_0$、本页取 $U_0$ 充分大，最后令 $\delta$ 足够小。

## 随机等高面

在 $[\lambda u,2\lambda u]$ 均匀取 $\xi$，略去每一枚扩张盒上的伪距离常值，所略集合有限。将最近邻格边看成实线段。令 $T_\xi$ 为所有在段上达到 $p(x,\cdot)=\xi$ 的格边的两端点的并。$p$ 对普通距离为一 Lipschitz。由 (7) 及 $p(x,y)\le |x-y|$，$u\ge U_0$ 时 $T_\xi$ 包含于 (2) 的环内，可取 $c_0=\lambda/2$。任一路径由连续性必经过这些格边。每个实际达到等高值的实点都在扩张盒外，因此端点到原盒至少有 $2\gamma\min(u,R_i)-1$ 距离。保证 $\gamma\min(U_0,R_0)\ge2$ 即得 (2)。

对任一 $z$ 和 $1\le r\le u$，若 $z$ 到 $T_\xi$ 的距离至多 $r$，则 $|p(x,z)-\xi|\le r+1$，故概率至多 $C_\lambda r/u$。按 $r$ 的二幂层及滑动上幂 $\beta<1$，
$$
             E_\xi\,g_{1\vee d(z,T_\xi)}\le Cg_u
                         \qquad (|z-x|\le 2u).
$$
这只算被选中格边的端点，不能把整块等高的障碍盒也当成壁。对 $|z-x|>2u$，由壁的位置可直接用 $C g_{|z-x|}$。于是合并稿 (2) 给
$$
       E_\xi H(T_\xi)
             \le Cg_u\mu(Q_{2u}(x))+C H(\{x\})\le C_0\delta .
$$
第一项也可用 $H(\{x\})$。取一份不超过此上盖的壁即得 (3)。
