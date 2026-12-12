# 两端可有强内源的原格协方差下盖

本页只用题定最近邻原格。取零场无限体积自由态，在有限支撑正场 $H$ 下记 $m_H(x)$ 为磁化，$\Gamma_H(x,y)$ 为截断二点，$G(x,y)=\Gamma_0(x,y)$，$g_s^2=G(0,\lfloor s\rfloor e_1)$，$s\ge1$。$Q$ 是一腿定标的远端磁荷，$b_H(x)=\partial_x Q(H)$。场限制到 $E$ 记 $H_E$。距离用最大范数。沿用 09 端[双向相对传递 (1)][rel]和[同根交叉压差 (2)][pair]、本端[重叠压差 (5)][ser]及[滑动幂][pow]的候选输入。

若 $x,y$ 附近有两枚给定的强源，又有第三组场一直贴到这两组源的边界，则不能直接用相对传递。这里给出一个允许接触的下盖，误差与**另两枚内盒的梯度乘积**成比例。将该误差积分后可用于[交互压强的下盖](interaction.md)。

## 两项缓冲估计

对非负实场记
$$
      P(h)=\log E_0 e^{\sigma(h)},\qquad
      I(h,k)=P(h+k)-P(h)-P(k).
$$
所有场先取有限剂量。若 $u$ 在球 $B_s(o)$ 内、$v$ 在 $B_R(o)$ 外，$R/s$ 足够大，则
$$
        0\le I(u,v)\lesssim g_R Q(u)\lesssim (s/R)^\alpha ,
      \qquad \alpha>1/2 .                                         \tag{1}
$$
确实在 $\Gamma_{a u+b v}(\sigma(u),\sigma(v))$ 中对内端逐站用[相对传递 (1)][rel]，得上盖 $C DQ(a u)[u]\Gamma_{b v}(\sigma_o,\sigma(v))$。在 $a,b\in[0,1]$ 上积分，得 $C Q(u)m_v(o)$。由[环带上盖 (1)][ann]、单球磁荷上界和滑动幂，$m_v(o)\lesssim g_R$。同理，若 $v$ 还在以 $o'$ 为心、半径 $s$ 的另一球且 $|o-o'|=R$，则
$$
           I(u,v)\lesssim g_R^2 Q(u)Q(v).
                                                                    \tag{2}
$$
此时只需用远场单球上界 $m_v(o)\lesssim g_R^2Q(v)$。

在任意有限自由子图及再删去若干站的图上，仍有 (1) 的最右上盖，统一于删去的站。可直接用[相隔多环的双鬼上盖][pair]。还可用 (1) 自行核实。给 $u,v$ 各添自由鬼点，相应二点 $d$ 由 GKS 受完整无限格的 $d_*$ 上盖。删图上 $I(u,v)\le 2\operatorname{arctanh}d$，因为 $I(u,-v)\le0$ 且 $P(u+v)-P(u-v)=2\operatorname{arctanh}d$。完整格上
$$
          1+d_*
           =\frac{E_0 e^{\sigma(u+v)}}
                  {E_0[\cosh\sigma(u)\cosh\sigma(v)]}
           \le \exp I(u,v)
$$
由 GKS 和正项展开即得。因此大倍率下 $d_*\lesssim(s/R)^\alpha$。这个推导没有使用交互压强自身的增键单调性。

## 双流根上的重叠不等式

取 $x,y$ 两个不同站。令 $U_0\le U_1\le U\le H$，$W=H-U_1$。假设对每个从有限自由宿主删根得到的图 $\mathcal D$，
$$
                  I_{\mathcal D}(U_0,W)\le d .
$$
则在无限自由态下有
$$
  \boxed{\quad
    \Gamma_H(x,y)\ge e^{-2I(U_1,H-U)}
       \left[\Gamma_U(x,y)-\Gamma_{U_0}(x,y)
                        +e^{-2d}\Gamma_{U_0+W}(x,y)\right].
  \quad}                                                           \tag{3}
$$
场可以在同一站重叠，$x,y$ 也可以带场。

在有限图按[双流根删除 (2)][del]，以同一份 $xy,\varnothing$ 根分量作删图。令 $A(a)=P(a)-P_{\mathcal D}(a)$、$Y(a)=\exp(-2A(a))$。$A$ 非负并随非负场逐站非减，由 GKS。$E_*Y(a)$ 恰为对应背景截断二点除以该图零场二点。由[重叠式 (5)][ser]，将 $U-U_1$ 作为两组共用的场，有
$$
          A(H)\le A(U)+A(W)+ I(U_1,H-U).
$$
具体地，$U_1,H-U$ 在背景 $U-U_1$ 上的混合压差，由 GHS 至多是无背景值，删图上的同类量非负，剩余的 $-A(U-U_1)$ 可丢。另一方面
$$
          A(U_0+W)\ge A(U_0)+A(W)-d .
$$
逐根用 $0\le Y(U)\le Y(U_0)\le1$，得
$$
 \begin{aligned}
      e^{2I(U_1,H-U)}Y(H)
        &\ge Y(U)-Y(U)(1-Y(W))\\
        &\ge Y(U)-Y(U_0)+e^{-2d}Y(U_0+W).
 \end{aligned}
$$
先平均，再乘回该图零场二点并自由耗尽，得到 (3)。重要的是 (3) 中两笔真实或删图的交互压强，都可以把两组源留出空隙。

## 两枚大盒与两枚内盒

对边长 $r\ge1$ 的立方 $C,D$，$T C$ 表以几何中心为心的 $T$ 倍放大，场取落入其内的格站。立方彼此平行于坐标，边界可用半开约定。给定 $A\ge2$，定义
$$
 \begin{aligned}
   C_0&=2A C,\qquad C_1=J C_0,\qquad C_2=J C_1,\\
   D_0&=2A D,\qquad D_1=J D_0,\qquad D_2=J D_1,\\
   U_i&= H_{C_i}+H_{D_i}\quad(0\le i\le2).
 \end{aligned}
$$
给任意 $\delta>0$，可依次取充分大的 $J$、充分大的 $M$、充分大的 $B$ 和充分小的 $\epsilon>0$，使得若两胞心相距在 $[Mr,4Mr]$ 且
$$
                        g_r Q(H_{B C})\le\epsilon ,
$$
则对每对 $x\in A C,\ y\in A D$ 有
$$
 \boxed{\quad
     \Gamma_H(x,y)\ge
        G(x,y)\left[c\, b_{H_{C_2}}(x)b_{H_{D_2}}(y)
             -\delta\, b_{H_{C_0}}(x)b_{H_{D_0}}(y)\right].
 \quad}                                                            \tag{4}
$$
$c>0$ 为模型常数，不依赖四个后选参数。$B C$ 同时包含两外盒并在其外留大倍缓冲。条件只限制大盒中的总磁荷，未要求所有小盒有同类约束，也未要求作用站的实际梯度离零。

在 (3) 置 $U=U_2$，故 $W=H-U_1$。对 $U_1$ 的两块分别用 (1)，以 GHS 分开得 $I(U_1,H-U_2)\le C J^{-\alpha}$。对 $U_0$ 和 $W$ 在删图上同做，$d\le C J^{-\alpha}$。用一次[相对传递 (1)][rel]去掉 $x$ 端的近场，再用一次去掉 $y$ 端的近场，参照位置各取观察站本身。由此对 $i=0,2$ 有
$$
       \Gamma_{U_i}(x,y)=
             (1+O((A J^2/M)^\gamma))
                       b_{H_{C_i}}(x)b_{H_{D_i}}(y)G(x,y).
$$
在 $U_0+W$ 上则有
$$
       \Gamma_{U_0+W}(x,y)=
             (1+O(J^{-\gamma}))
                       b_{H_{C_0}}(x)b_{H_{D_0}}(y)\Gamma_W(x,y).
$$
两个内端到 $W$ 的距离至少为 $c_1 A Jr$。内端某因子为零时相对传递仍适用。

由 GKS，$\Gamma_W(x,y)\ge G(x,y)-m_W(x)m_W(y)$。把 $W$ 分为 $B C$ 内外两份。内份和两观察站至少相隔 $r$，在每个以观察站为心的二幂环带上，磁荷都不超过 $Q(H_{B C})$。外份按无源球上盖估计。由 GHS 和[环带上盖][ann]，
$$
       m_W(x)+m_W(y)\le C g_r^2 Q(H_{B C})+C g_{B r}
                             \le C(\epsilon g_r+g_{B r}) .
$$
这里 $B$ 至少为 $M$ 的充分大倍。因 $G(x,y)\asymp g_{Mr}^2$，先定 $J,M$，再放大 $B$、缩小 $\epsilon$，末式可为 $g_{Mr}$ 的任意小倍。故在 (3) 的括号内，后两项之和至少为 $-\delta G(x,y)b_{H_{C_0}}(x)b_{H_{D_0}}(y)$。前项按 $\Gamma_{U_2}$ 的相对下盖，乘子 $e^{-2I}$ 在固定正数与一之间，得 (4)。

**边界**　(4) 是带减项的不等式。它允许源支撑内部出现很小的梯度，不能把减项两枚内盒擅自改成两枚外盒。后续按两份独立强度积分并按固定倍率邻胞求和来支付该项。

[rel]: ../../20261211-ising-c4-09/cosine/relative.md
[pair]: ../../20261211-ising-c4-09/cosine/pairloss.md
[ser]: ../series.md
[pow]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[ann]: ../../20261211-ising-c4-09/annulus.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
