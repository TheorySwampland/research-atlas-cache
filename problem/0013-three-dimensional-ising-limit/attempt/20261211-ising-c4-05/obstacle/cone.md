# 轴上清洁锥与整壁振幅

**条件证明。** 采用[贴壁切条 (3)](../wall.md)、[中转 (2)、(5)](../relay.md)、[全正壁 (1)](../positive.md)、[最深点整片计数](disk.md)。本页先在原格工作。以 $x$ 为水平原点，$u=(x,1)$，$z_r=(x,r)$，$T_t=\sigma_{z_t}$，$L_t=\Gamma_+(u,z_t)$。$\Sigma_r$ 是该原点上方半盒的侧顶壁。

设 $a\ge0$ 是有界整数高度，$a(x)=0$，
$$
     \sum_{j\ge0}\min(1, M_j/2^j)^3\le B,\qquad
                   M_j=\max_{|y-x|<2^{j+1}} a(y).                  \tag{1}
$$
在正壁上取 $a$ 的柱并中的任意有限子集 $F$ 钉正。记
$$
  U_F(r)=\limsup_{t\to\infty}
       \frac{\operatorname{osc} E_F[T_t\mid\Sigma_r]}{L_t},
  \qquad
  W_F(r)=\lim_{t\to\infty}
       \frac{\Gamma_F(\sigma_{z_r},T_t)}{g_r L_t}.
$$
若 $r$ 不是整数，半径和站高取下整但不小于一。极限存在用一次加钉和[柱并 (1)](../hull.md)。$U_F$ 的振幅仅遍历许可图样。

**结论。** 有 $C_B$ 与所有格长、最大高度及钉集合无关，使
$$
           U_F(r)\le C_B W_F(r),\qquad
           W_F(r)\asymp_{B,M} W_F(s)\quad(1\le r\le s\le M r).    \tag{2}
$$
另若半宽 $r$ 内无 $F$，记
$$
          b(F)=\lim_{t\to\infty}
                      \Gamma_F(\sigma_u,T_t)/L_t ,
$$
则
$$
                  W_F(r)\asymp_B r^3 b(F).                         \tag{3}
$$

## 轴向比较

由 (1)，存在 $H_B<\infty$ 使 $a(y)\le H_B|y-x|$。确实若某列超过距离的 $2^m$ 倍，含它而半宽不超过其高度的整档都向 (1) 贡献一。可取 $H_B=C2^B$。所以 $z_r$ 周围半宽 $c_B r$ 的完整小盒始终无钉。沿竖直轴在任意固定倍率内有限次应用[清洁 Harnack (2)](../relay.md)，结合 $g$ 的固定倍比较，即得 (2) 第二项。格距有界时，轴上两邻站的条件协方差由有限能、正键与 FKG 统一下盖，串接单点中转即可。

为证 (3)，在 $\Sigma_{\lfloor r/2\rfloor}$ 上，对标准根和高度 $s=\lfloor c r\rfloor$ 的点应用[反向投影 (3)](pair.md)。$c$ 充分小，$r$ 充分大。内侧是完整正壁，两份预测的梯度比由 $\chi(\sigma_{z_s})\asymp s^3 g_s$ 乘 $1+O(c^\gamma)$ 给出。配外部 $T_t$，用条件独立和 FKG 后送远，得 $W_F(s)\asymp r^3 b(F)$。由 (2) 第二项传至 $r$。小 $r$ 直接从 $s=1$ 用同一轴向比较。

## 切去低处边条

固定小 $\epsilon>0$。把二幂档 $r=2^j$ 称为合格，若 $r$ 充分大且距 $x$ 不超过 $8r$ 的全部列都满足 $a\le\epsilon r$。不合格档数至多 $C_\epsilon(1+B)$。在合格档实际可用绝对常数取 $W_F(2r)\le C W_F(r)$，因为轴上所需缓冲现在有统一的固定比例。

在 $\Sigma_r$ 中把高度至少 $2\epsilon r$ 的位置记为 $P$，余下记为 $V$。端点 $T_t$ 对给出 $P$ 后的均值振幅至多
$$
                C_\epsilon\Gamma_F(\sigma_{z_r},T_t)/g_r .
$$
这是[中转 (4)、(5)](../relay.md)的清洁盒论证。$P$ 可用有限个半宽 $c\epsilon r$ 的盒覆盖，选 $c$ 足够小，使小盒外围仍有完整大倍清洁缓冲。分隔层取这些面片的稍大邻域边界，仍有此覆盖。小盒中心可在高度 $>3\epsilon r/2$ 的清洁区连接至 $z_r$。给定 $P$ 后，将 $V$ 按宽 $O(\epsilon r)$ 的条片逐一变化，每片和 $\Sigma_{2r}$ 间有距离至少 $r$。按[实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)，去掉共同场与已钉站，补回自由半空间，取半径 $c'r$ 的接线壁，[严格贴壁臂](../../20261211-conformal-locality/surface/arm.md)给每片的全记录总变差上盖 $C\epsilon^{1+\kappa}$。共 $O(1/\epsilon)$ 片。给出 $\Sigma_{2r}$ 后再读远端，故
$$
                  U_F(r)\le C_\epsilon W_F(r)
                               +C\epsilon^\kappa U_F(2r).           \tag{4}
$$
这是把[贴壁稿 (3)](../wall.md)由内点读外壁改为外点读内壁。固定 $P$ 后可以先比较所有 $V$ 图样，再对 $V$ 取条件平均。

对不合格档直接用 $U_F(r)\le U_F(2r)$，这是分隔性。在 (4) 除以 $W_F(r)$，取 $\epsilon$ 足够小，使合格档的递推系数至多 $1/2$。不合格档支付固定倍 $C_B$。为从大半径开始，可取 $r$ 大于 $2\max a+2$。[任意正场下的全记录上盖](../hull.md)给 $U_F(r)\le C r^3$，而 GHS 将壁整体升到 $\max a$，给 $W_F(r)\ge c r^3$。这里仍对每个固定 $r$ 先送 $t$ 至无穷，轴向平移固定格数的分母比趋一。向下递推即得 (2) 第一项。任意非二幂半径由下一档及轴向比较得到。

## 细胞版本

若 $a$ 是[最深点稿](deep.md)中的粗格表，其一个放大倍数有正边际下盖 $\delta c_0$，则由[整片 (1)](disk.md)，粗格满足本页 (1)，$B\le C(1+\log(1/\delta))$。对任意整数 $l$ 形成 $a^{(l)}$，在 $x$ 对应的 $l\times l$ 细胞的**中央**取最近格点作为新原点。半宽小于 $l/4$ 的档均无柱。其余半宽 $r$ 中实际只见粗表距 $x$ 至多 $C r/l$ 的列，高度乘 $l$。故 (1) 在细表上仍以 $C(1+\log(1/\delta))$ 成立，二幂档的偏移不影响常数。这样 (2)、(3) 对全部倍率同时有效，不要求各自在原点有已知正边际。
