# 表面积数量的共同权

ising-max-04（t180），Lacia。接[一层 (1)–(3)](surface.md)和[同一批外根 (1)–(3)](profile.md)。在上一稿中用的 01 扣标、谱速、余图分别取 6a323578、a233316e、514f31c5。实场压强与倒根成本用 01 [位移 (1)–(5)](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）。候选。

## 全盒不同子集共用一批根

取一层稿的向内几何，$A=Q_R$，$f=\mathbf1_A/|A|$。外层覆盖盒半宽 $s$，相位至多 $B\ge1$，$K=R/s$，并置
$$
    m=\lceil C K^2 B\log(2+K B)\rceil,\qquad
    T=m^{3/4}/g_R,\qquad \delta=C g_R m^{1/4}.
$$
当 $B$ 有界、$K$ 增大，$\delta=o(g_s)$。在题定无限原格上有至多 $C m$ 枚非负站权 $p_i(l)$ 和一张误差表 $E_i\ge0$，$i\in A$，使得
$$
 \boxed{\begin{aligned}
     &\sum_i f_i E_i\le \delta,\qquad
      \left|q_i-\sum_l p_i(l)\right|\le E_i,\\
     &\left|\sqrt{\Gamma_{ij}}
           -\left\|\sum_l\sqrt{p_i(l)p_j(l)}\,e_{ij}(l)\right\|
               \right|\le\sqrt{G_{ij}}+2\sqrt{E_i E_j}.
 \end{aligned}}                                                    \tag{1}
$$
$e_{ij}(l)$ 为实单位向量，可按每对站取自己的空间。$c_l=\sum_i f_i p_i(l)$ 是同一张 $M(v+z f)$ 的正倒根，取 $c_l>1/T$ 的全体，加上等号处的若干枚。按重数计。特别地，任意一张 $0\le a\le f$，有
$$
    \left|q_a-\sum_l\sum_i a_i p_i(l)\right|\le\delta .
$$
这里没有针对 $a$ 另开根表。即使总磁化很大，也只付上述绝对误差。对远距站对平均，$\sum_{ij} f_i f_j \sqrt{G_{ij}}\le C g_R$，其余误差和至多 $2\delta$。

## 误差求和

先在大有限自由盒应用同一批外根稿，取 $t=T$。硬相位只需对 $A$ 用一层稿 (2)，固定格尺度后可从无限原格的上盖得到有限自由宿主上的相同上盖加一。故 $\phi_f(T)\le m$。由 09 [实场屏 (1)](../../20261211-ising-c4-09/arbor/screen.md) 的 Schwarz 界
$$
    T\sum_i f_i Y_i\le m,\qquad
    T\sum_i f_i X_i\le m+T\,\frac{d}{dT}\log Z(T f)
                                \le m+\log Z(2T f)\le C m.
$$
用实轴凸性、GKS 及位移稿 (4) 证明中的实场 $4/3$ 次幂界。$Z$ 是零场归一 Laplace 配分。负侧绝对倒根逐枚不超过真空正倒根 $a_j$，故
$$
    \sum_i f_i\sum_{-T\le r<0}\frac{\pi_i(r)}{|r|}
           \le \sum_{a_j\ge1/T} a_j
           \le C g_R^{4/3}T^{1/3}\le C\delta .
$$
同一真空费用及位移稿 (2) 给正根数至多 $C m$，端点取闭可把 $T$ 加倍，仍有 $\phi_f(2T)\le m$。调整常数即得误差和。证明中 $m$ 的固定倍统一选大，$\delta$ 中常数最后选取。

固定 $R$ 时站集有限，各正根有统一正距离离开零，$\pi_i\le1/f_i$。可用子列固定所读根数，取权的极限和每张单位向量 Gram 矩阵的极限。Hurwitz 定位余下的 $c_l$，不需要假设耗尽后每个极点仍单纯。对每一行先在格上使用，未要求在连续场上定义余图向量。

## 方向相近的代价

令 $u_i(l)=\sqrt{p_i(l)/q_i}$，只对 $q_i>0$ 定义。由 (1) 得
$$
 \boxed{\quad
  \|u_i-u_j\|^2\le
       \frac{2 H_{ij}}{q_i q_j}
       +2\sqrt{\frac{G_{ij}}{q_i q_j}}
       +3\left(\frac{E_i}{q_i}+\frac{E_j}{q_j}\right),
   \qquad H_{ij}=G_{ij}+q_i q_j-\Gamma_{ij}.
  \quad}                                                          \tag{2}
$$
因为 $\sqrt{\Gamma_{ij}/(q_iq_j)}\ge1-H_{ij}/(q_i q_j)$，再用向量和的范数不超过长度和。同样，记 $a_l=\sqrt{p_i(l)p_j(l)}$，则
$$
  \sum_{l,k} a_l a_k\|e_{ij}(l)-e_{ij}(k)\|^2
    =2\left[(\sum_l a_l)^2-
                   \left\|\sum_l a_l e_{ij}(l)\right\|^2\right].    \tag{3}
$$
用 (1) 得这项除 $q_i q_j$ 在 (2) 右端很小时也同阶小。单独的非负权不保证方向接近。

在 09 [全空间放大 (1)–(3)](../../20261211-ising-c4-09/arbor/entire.md)（d9dba34c）的反面列上取 $R=Ls$，覆盖改用半宽 $\lfloor s/2\rfloor$。先逐行后增大 $L$。误差 $\delta/g_s\to0$，共同列数至多 $C L^2\log(2L)$，体积为单位盒的 $L^3$ 倍。故除了所占比例趋零的站，$q_i$ 在 $o(g_s)$ 的绝对误差内由这些共同列给出。对于 $q_i,q_j$ 均远大于 $g_s$ 的相邻单位盒，(2) 又按该稿的短边上盖限制两排权的相对变化。尚未判定大部分体积上有非零的单位磁化，或在不同站对之间对齐 (3) 的方向。
