# 有序双层的三维磁化率与计数协方差

ising-04，Lacia。假设 [有序 (1)](order/positive.md)、[有限切边 (1)](order/finite.md)、[块偏差 (2)](giant.md)、[固定尺度比较 (3)–(4)](route.md)、[计数协方差 (1)](structure.md) 及各自列出的原格和连续场前提。只取 [题定模型](../../problem.md) 的同一实际磁切线的两个副本，在同格上用正竖键耦合。$K_X(1)=1$。下文 $G_t$ 用有序稿的未乘剂量单位，$H_t$ 用计数稿的含 $t^2$ 单位。置
$$
 \begin{gathered}
       f_t(r)=G_t(r)-m_t^2,\qquad
       I_t(R)=\int_{|x|\le R} f_t(|x|)\,dx,\\
       B_t=t^{-2}\int_{\mathbb R^3}H_t(|x|)\,dx,\qquad
       M_J=\frac{Y_J}{2|J|},\qquad
       Y_J=X_1(\mathbf1_J)+X_2(\mathbf1_J).
 \end{gathered}
$$
用 [正向态](order/deficit.md) $\pi_{t,+}$，其单层截断二点为 $f_t$。同层与异层截断非负，后者至多为前者。由 [同层质量谱 (1a)](order/finite.md) 和 [计数谱 (1)](structure.md)，$f_t,H_t$ 在正距离均递减。$B_t$ 允许无穷。

## 局部比较

固定正紧段 $[a,b]$。常数对 $t\in[a,b]$ 和上述归一切线一致。每个 $p>0$ 有 $C_p$ 使 $R\ge2$ 时
$$
 \boxed{\qquad f_t(R)
          \le C_p e^{C_p\sqrt{\log R}} H_t(R/2)+ C_p R^{-p} .\qquad} \tag{1}
$$

在 $\pi_t$ 上取边长 $l\in[1,R/100]$ 的两个立方 $J,J'$，中心沿首轴相距 $3R/4$。先证
$$
   0\le\operatorname{Cov}_{\pi_t}(M_J^2,M_{J'}^2)
             \le C e^{C l}\left(e^{-cR}+H_t(R/2)\right).             \tag{2}
$$
令 $n$ 为格宽倒数，$g_n$ 为单层原格单位，$q_n=g_n^2$。设 $\widehat V_x=\sigma_{x,1}\sigma_{x,2}/q_n$。在完整的双层作用区内对 $J,J'$ 的每一对二标 $i,j$ 和 $k,d$ 先作 [固定尺度比较 (3)–(4)](route.md#一个物理单位上的比较)。根为 $i,j$，内标为 $k,d$，距离参数取 $R/10$。把 (4) 的长方体扩大到 $J'$，把指数权上盖也扩大至此。若两内标很近，直接用 (3)，相距略超小盒时允许把求和区扩大固定一。右侧为 $C e^{Cl}$ 乘
$$
    e^{-cR}+\sum_x n^{-3} w_{J'}(x/n)
             \operatorname{Cov}(\sigma_i\sigma_j/q_n,\widehat V_x),
    \quad
    w_U(z)=e^{-c\operatorname{dist}_\infty(z,U)}
                    \mathbf1_{\operatorname{dist}_\infty(z,U)<R/10}.
$$
$R$ 取足够大即可。再对右侧协方差用相同步骤，此次以 $x$ 两层为根，把 $i,j$ 换成 $J$ 邻域的 $\widehat V_y$。两轮都只用原格的零场模型。权的格胞积分至多 $C(1+l)^3$。所得费用为 $C e^{C l}$ 乘
$$
       e^{-cR}+
       \sum_{x,y} n^{-6} w_{J'}(x/n) w_J(y/n)
                      \operatorname{Cov}(\widehat V_x,\widehat V_y).
$$
在左侧对四标依块平均，右侧不再依赖所选标号。先取完整覆盖上述区域的固定有限作用域，按 [点过程 (1)–(3)](particle.md) 及 [局部密度 (1)–(2)](bilayer.md) 取网格与自由耗尽极限。上式可只取两个固定窗的积分，无同点接触项。两支撑间距离至少为 $R/2$，故协方差密度 $t^{-2}H_t$ 至多为 $a^{-2}H_t(R/2)$。块边界或权截断处可从外逼近，保留严格距离余量。吸收固定多项式得 (2)。

在 $\pi_{t,+}$ 上记 $Q=\max(M_J,m_t/2)$，$Q'$ 同理。$Q,Q^2,Q^2-m_t Q$ 都是非减函数。非负磁窗的 FKG 经格上极限对这些函数成立，高次矩用局部偶矩与 Jensen。依次作用两边，
$$
    m_t^2\operatorname{Cov}_+(Q,Q')
          \le m_t\operatorname{Cov}_+(Q^2,Q')
          \le \operatorname{Cov}_+(Q^2,Q'^2).
$$
由 [块偏差 (2)](giant.md) 和块均值八次矩统一上盖，换回 $M_J,M_{J'}$ 及其平方总费用至多 $C e^{-cl^2}$。平方的两项及乘积翻号偶，协方差即 (2) 左侧。另一方面
$$
    \operatorname{Cov}_+(M_J,M_{J'})\ge f_t(R)/2
$$
由同层两项即得。因此
$$
        f_t(R)\le C e^{C l}(e^{-cR}+H_t(R/2))+C e^{-c l^2}.          \tag{3}
$$
$m_t$ 的正下盖见 [正平台的联合连续性](order/finite.md#正平台的联合连续性)。取 $l=A_p\sqrt{\log R}$ 即得 (1)，有界 $R$ 直接放大常数。

## 三维积分和磁源

对 $R\ge2$ 有
$$
 \begin{aligned}
      I_t(R)&\le C e^{C\sqrt{\log R}}
                \left(1+t^{-2}\int_{|x|\le R} H_t(|x|)\,dx\right),\\
      \int_a^b I_t(R)\,dt &\le C e^{C\sqrt{\log R}} .                \tag{4}
 \end{aligned}
$$
用 (1) 的 $p=4$，近零用单层可积上盖，再按 [远尾差额 (1)](order/deficit.md) 的 $\int_a^b B_t\,dt\le P'(b)-P'(a)$。于是每个 $\delta>0$ 有
$$
       \int_a^b dt\int_{\mathbb R^3}
           (1+|x|)^{-\delta} f_t(|x|)\,dx <\infty .
$$
亦可在 (1) 直接用 $H_t(R/2)\le C B_t R^{-3}$，给出几乎每个 $t$ 的点态上盖。

令 $F(t,h)$ 为 [共同磁源压强](order/smooth.md)。对 $0<h\le1/2$ 有
$$
 \boxed{\qquad
    F_{hh}(t,h)\le \frac{F_h(t,h)-2m_t}{h}
            \le C\big(1+ I_t(4h^{-2})\big)
            \le C(1+B_t)e^{C\sqrt{\log(1/h)}} .
    \qquad}                                                        \tag{5}
$$
取边长 $L\ge2$ 的立方 $D$。由 [正源体积式 (3)](order/deficit.md#远距平台) 的分隔证明以及 [有限盒误差](order/smooth.md)，误差可取 $C/L$，对 $h\in[0,1]$ 一致。因此
$$
  \begin{aligned}
   F(t,h)-P(t)
       &\le |D|^{-1}\log E_{\pi_t} e^{hY_D}+C/L\\
       &\le |D|^{-1}\log E_{\pi_{t,+}} e^{hY_D}+C/L\\
       &\le 2hm_t+2h^2 I_t(2L)+C/L .
  \end{aligned}
$$
第二行用正向态的奇矩非负，第三行在固定 $D$ 从正磁源下的 GHS 取右极限，并用 $\operatorname{Var}_+(Y_D)\le4|D|I_t(2L)$。在 $2h$ 用此式，令 $L=h^{-2}$，再用凸性以 $h$ 到 $2h$ 的差商上盖 $F_h(t,h)$。第一不等式是 $F_h$ 关于 $h$ 的凹性。得到 (5)。特别，(5) 对 $t$ 积分也只损失 $\exp(C\sqrt{\log(1/h)})$。

**边界。** (4) 的右侧仍可发散。单靠这一步未得正相磁化率三维一次可积，也未得 [等式 (1)](order/regular.md) 对几乎处处正剂量成立。
