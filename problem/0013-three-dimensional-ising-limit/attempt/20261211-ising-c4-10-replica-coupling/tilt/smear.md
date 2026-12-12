# 真实磁荷整层摊开的几何衰减

ising-10 内部 tilt，Lacia。用[空球位置模及单胞 (1)、(4)、(6)](probe-loss.md)、09 端[确定的局部上盖与随机切口 (1)–(4)](../../20261211-ising-c4-09/exchange/cut.md)和[有背景混合损失 (1)](../../20261211-ising-c4-09/cosine/conditional.md)的候选输入。本页从 09 端[外场费用 (1)、(6)](../../20261211-ising-c4-09/exchange/response.md)的宽层族改为对切口两侧均有几何权，**只处理 $Q$ 和与源分离的固定差商**，要求细层的各归一荷小。未重审上游。

固定任一实际磁切线任一正单位，$h\ge0$ 为固定有界域内有界体密度，允许不同表的上确界及总质量无共同上盖。用 $r_j=2^{-j}$，$g_j^2=K_j=K_X(r_j)$，$m(P)=Q(h\mathbf1_P)$。以任一固定二进格 $\mathcal D_j$ 记
$$
        E_j=K_j\sum_{P\in\mathcal D_j}m(P)^3,\qquad
        T_j=\sum_{P\in\mathcal D_j}m(P),\qquad
        H_J=\sum_{j\ge0} 2^{-\delta|j-J|}E_j .
$$
$\delta>0$ 为固定小模型常数。固定 $J\ge1$，取一套在基本立方均匀平移的网格 $\mathcal P_j$。对于 $C\in\mathcal P_J$，可取任何非负体概率密度 $\rho_C$ 支于 $C$，上盖 $A r_J^{-3}$，$A$ 固定。记
$$
                 v=\sum_{C\in\mathcal P_J} m(C)\rho_C .
$$
假设 $\sup_{x,s\le C_0r_J}g(s)m(B_s(x))\le e_*$，$C_0$ 充分大固定，$e_*$ 充分小固定。此处不要求原表所有尺度皆弱。设 $f$ 是固定有界紧支非负源，与所用区域有固定正距。可取 $f=0$。则
$$
 \boxed{\quad
   \mathbb E\sup_{\mathcal A}\sum_{P\in\mathcal A}
       |Q(f+h\mathbf1_P)-Q(f+v\mathbf1_P)|
                   \ \le C(H_J+2^{-\delta J}T_J).
 \quad}                                                            \tag{1}
$$
$\mathcal A$ 是不交区域的有限族，每区为整枚 $J$ 层胞的并。常数容许依赖 $A$、固定区域与探针。$J$ 先充分大使 $f$ 留在所有替换的固定倍邻域外。由 09 端切口 (4)，减小 $\delta$ 后右侧还至多 $C'(H_J+2^{-\delta J})$。同式适用于 $[Q(a f+h)-Q(h)]/a$，常数容许依赖任何固定 $a>0$。

## 逐胞比较

写 $r=r_J$，按固定次序替换各胞。对一枚 $C$，$U$ 是原 $h|_C$ 或新 $m(C)\rho_C$。取足够大的固定倍邻胞组 $C^*$，使 $C^*$ 以外距 $C$ 中心至少 $M r$，$M$ 为[单胞稿](probe-loss.md)中的常数。$N$ 是邻胞组内除 $C$ 的当前场，$W$ 是同一区域中余下的场加 $f$。有
$$
  \Delta_U Q(W+N)=\Delta_U Q(W)-D_W(U,N),\qquad
   0\le D_W(U,N)\le D_0(U,N)+2\mathcal I(U,W)Q(N)
$$
由 09 端有背景混合损失 (1) 取 $w_0=0$。零背景 $D_0$ 的和由 09 端[随机切口 (2)](../../20261211-ising-c4-09/exchange/cut.md#随机切口)取 $a=b=J$ 的 $P^*$ 版支付，因为 $U,N$ 分处不同胞，均由 $h+v$ 上盖。总期望至多 $C H_J$。每枚 $C$ 至多作为当前被替换者一次，不因 $\mathcal A$ 的选择增加。

对外层 $j\le J$，令 $P_j(C)$ 为含 $C$ 的平移格祖先，$M_j(C)=m(P_j(C)^*)$，其中 $*$ 表固定充分大倍放大，倍数可大于先前 $C^*$。写
$$
    A_j(C)=g_j M_j(C),\qquad
    J_C=\sum_{0\le j\le J}2^{-\gamma(J-j)} A_j(C)
                                        + C_f 2^{-\gamma J}.
$$
$\gamma$ 可随时减小。由[同稿确定的局部荷 (1)](../../20261211-ising-c4-09/exchange/cut.md#分层量)的同色胞比较，在相应球内的 $h+v$ 荷均至多 $C M_j(C)$，不要求各微胞荷之和与此可比。超出单位尺度的粗端和固定探针由 $C_f$ 支付。于是单胞稿的 $J$ 至多为 $C J_C$，$Q(N)\le C M_J(C)$，并且
$$
                  \mathcal I(U,W)\le C Q(U)g_J J_C
$$
由交叉压强逐环及滑动幂。可用有限个略大尺度的权代替非二幂环端的权。$C_f$ 也可吸收固定区域大小。

旧胞满足单胞稿的弱源条件，因 $g(s)$ 在更大尺度受控。新胞的局部荷有更强上盖 $C_A g_J m(C)\min\{1,(d/r)^{3-\beta}\}$ 于半径 $d\le r$，由质量和密度直接得到。对 $d>r$ 同样满足弱条件。新胞自身荷与 $m(C)$ 之差至多 $C K_Jm(C)^3$，由固定剂量的弱损失或二点卷积行和。先将 $e_*$ 按 $A$ 选小。对新旧的 $\Delta_U Q(W)$ 使用[单胞公式 (6)](probe-loss.md#整个小胞替换)，主项同为 $m(C)b_{o_C}(W)$，新胞有刚才的荷误差。由 $2ab\le a^2+b^2$，连同上面的交叉压强及除零背景损失外的总费用，至多
$$
     C E_J+C\sum_C m(C)J_C^2+
                 C\sum_C \int_C L_i(h|_C)^2\,d\mu_{h|_C}(i).
                                                                    \tag{2}
$$
这里用 $A_J(C)^2m(C)$ 的和至多 $C E_J$，以及新胞的 $L_i\le C_Ag_Jm(C)$。这些上盖不取决于其它胞已替换的数目、次序或 $\mathcal A$。

## 费率的两端

对细端，$L_i^2$ 直接按定义和加权 Cauchy。对任何 $j\ge J$，在 $r_j$ 的固定倍半径上，
$$
        \sum_C\int_C K_j m(B_{B r_j}(i)\cap C)^2\,d\mu_{h|_C}(i)
                 \le C_B E_j .
$$
确实每个固定格的 $r_j$ 盒只碰有界枚平移格 $J$ 胞，其中每份分配质量至多该小盒的独算磁荷，另两份用邻盒磁荷的和。三枚质量乘积以三枚立方支付。有限个略粗层可统一由 $C E_J$ 控制。故 (2) 最后一项至多 $C H_J$。

对粗端，同样由 Cauchy，
$$
        J_C^2\le C\sum_{j\le J}2^{-\gamma(J-j)}A_j(C)^2
                              + C_f 2^{-2\gamma J}.
$$
在一枚平移格 $j$ 层祖先 $P$ 内，$A_j(C)$ 相同，且有模型常数上盖。把 $\sum_{C\subset P}m(C)$ 写成 $m(P)$ 和切分损失之和，套用[随机切口 (2)](../../20261211-ising-c4-09/exchange/cut.md#随机切口)于 $h$，得
$$
 \mathbb E\sum_C m(C) A_j(C)^2
       \le C\left(\sum_{j\le l\le J}E_l+
               \sum_{l>J}2^{-\gamma_0(l-J)} E_l\right).
$$
首份 $m(P)A_j(C)^2$ 在 $P$ 上求和只需 $C E_j$，理由仍为固定邻胞数和立方和。按 $2^{-\gamma(J-j)}$ 求和，取 $\delta$ 充分小，即得 (1)。这一步不在 $J$ 附近留下随 $J$ 加宽的层。

## 限制

公式对 $Q$ 以及任一固定正步的探针差商成立。若将 09 端[硬钉变分](../../20261211-ising-c4-09/polar/variation.md)的 $b[f]$ 换成这样的差商，硬钉序失败仍可取正见证，由[统一割线误差 (6)](../../20261211-ising-c4-09/polar/order.md#从硬钉梯度传到软剂量)。$Q$ 有关代价的逐点一阶条件相应使用 $0\le(b_i(h)-b_i(h+a f))/a\le C_f b_i(h)$，来自[局部接触 (1)](../../20261211-ising-c4-09/polar/contact.md)。没有在 (1) 送 $a\downarrow0$。多层代价同时变化时仍须处理祖先权总和。此外，Y 端分盒紧化中的奖励在反复微替换后会改变，不得遗漏。
