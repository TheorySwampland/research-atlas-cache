# 一格平移迫使位移扇区的幂恰为二

使用[双奇传递 (1)–(3)](displacement-sector.md)、[相邻段 (1)–(2)](rod-linear.md)及[无穷长变化 (1)](rod-infinite.md)的全部输入。模型是精确临界等幅直线，未假设任何磁切线的存在、伸缩性或共形性。则
$$
    \boxed{\quad
       p(r,l)\asymp(r/l)^2,\qquad
       c n^{-4}\le E_\eta[V(0)V(n)]\le C n^{-4}
                                \quad(n\ge1).
         \quad}                                                             \tag{1}
$$
$V$ 为贴线两横键之差的一半。对数尺度上的两个不等式具有相同幂，尚未从这一步取得数值振幅。

## 换一张折叠面

取 $R$ 大，$r_1$ 为最近的横向半整数，$u=(r_1,h,0),v=(-r_1,h,0)$，$h$ 为正半整数。沿[向量稿](displacement-sector.md)取
$$
        F_h=(\sigma_u\sigma_v-\sigma_{\bar u}\sigma_{\bar v})/(2q_R),
                     \quad C(h)=E_\eta\sigma_u\sigma_v .
$$
未动时 $E_\eta F_h=0$，$C(-h)=C(h)$。在所选高度 $z$，把 $A_-(z)$ 的键由 $+\beta_c$ 改成 $\beta_c-\lambda_z$，$0\le\lambda_z\le2\beta_c$。下标 $-$ 表贴线下方的横键，$\lambda_z$ 是本页改动幅度。$E_{\boldsymbol\lambda} F_h$ 随各 $\lambda_z$ 非减。

确实，先将 $x<0,y<0$ 里的自旋翻转，使负半面化为 $x=0,y<0$ 的跨面键。**改按 $x$ 反射折叠。** 变化的键变为 $-\beta_c+\lambda_z$，只给分区增加一致域单站偏置。$F_h$ 的两项变为两个镜像积之和除以 $2q_R$，均随一致域递增。由[折叠单调性](line-fold.md#两域的偏置)即证。与旧仓[边界平移 (4)–(9)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/boundary-step-response.md)同用分区顺序，这里还需**原来 $y$ 折叠的双奇下盖和二阶误差**。

若在所有高度全翻，回到最初标架再把 $x<0,y=-1/2$ 的一行自旋反号，图恰为整线沿 $y$ 移动 $-1$。$h>1$ 时此行不碰所读点。故
$$
               E_{\rm full}F_h=\frac{C(h+1)-C(h-1)}{2q_R}\ge0.             \tag{2}
$$
无限体积的规范变换由唯一性保证。横向位置作和，任一 $[aR,bR]$ 上
$$
                  \sum_h E_{\rm full} F_h\le C_{a,b}.
                                                                             \tag{3}
$$
因为右侧望远镜只剩各端两个二点，均受 $Cq_R$ 上盖。

## 有限段给上界

固定小常数 $\delta>0$，仅在 $|z|\le\delta R$ 取同一小 $\lambda>0$。对 $R\le h\le2R$，
$$
                  E_{\boldsymbol\lambda} F_h
                         \ge (c\lambda-C\lambda^2)\,R p(R).                 \tag{4}
$$
对单站的归一翻号因子，
$$
       \left(\frac{\exp(-\lambda A_-)}
                           {E_\eta\exp(-\lambda A_-)}\right)^o
                      = \frac{\sinh\lambda}{E_\eta\exp(-\lambda A_-)}V ,
$$
上标为原 $y$ 镜奇部。由[向量配对 (3)](displacement-sector.md)每项给 $c\lambda p(R)$。将 $F_h$ 先换成该页末段的有界小盒投影，所有改变与未动图在这些小盒内一致。[相邻段 (1)](rod-linear.md)对剩余项给 $C\lambda^2 R p(R)$，固定倍径损失已吸收。选 $\lambda$ 使 (4) 右边有固定正系数，经单调性和 (3) 得 $R^2p(R)\lesssim1$。

## 全翻给下界

在固定小 $a>0$ 和大 $b$ 时，(3) 左侧还有统一正下界。事实上 $h\asymp bR$ 时给两点一张覆盖它们的半径 $c bR$ 正图表，按[有号偶比较](signed-even.md)或[格点偶投影](input.md)，
$$
                     C(h)=G_0(u,v)+O(q_R b^{-2\alpha}).
$$
先在两点各自的小盒投影付 $Cq_R$ 即可，故取 $b$ 充分大有 $C(h)\ge c q_R$。在 $h\asymp aR$ 时用 $x$ 折叠之前的换标架，此时 $y$ 为正负的两个镜像积之差为 $2C(h)$。两个点各自邻近有半径 $cR$ 的完整正盒，沿 $y$ 方向移动 $2h$ 的磁点投影误差至多 $C g_R a^\zeta$，见[有号首项 (2)](../20261211-tangent-uniqueness/higher/signed.md)。将两端同时投影并逐个移动，得 $|C(h)|\le Cq_R a^\zeta$。故可固定 $a,b$ 使望远镜差有正下盖。对这整段 $h$，用[无限改动 (1)](rod-infinite.md)及同一有界投影给 $E_{\rm full} F_h\le C_{a,b} R p(R)$，从而 $R^2 p(R)\gtrsim1$。由准乘得 (1) 第一项。

## 两个微观凸起

间隔 $n$ 时各在半径 $n/4$ 投影，给 $C p(n)^2$ 上盖。下盖用关于时间 $n/2$ 的反射正性。将 $F_h$ 取在高度 $n$，横尺度和 $h$ 均与 $n$ 可比，在四枚点周围作半径 $c n$ 的固定小比例条件投影，得上侧有界函数 $G$。由[向量配对 (3)](displacement-sector.md)有 $E_\eta[V(0)G]\ge c p(n)$。时间反射在原格可过键或过站，所有跨时间键为正。故
$$
            |E_\eta[V(0)G]|^2
                      \le E_\eta[V(0)V(n)]\, E_\eta[G\,\theta G]
                      \le C E_\eta[V(0)V(n)] .
$$
有限小 $n$ 也有严格正性，沿线各色各强制一条有限直路即可。这证毕 (1)。例如在真实时间传递的正收缩谱上，$V$ 所见的 $(1-\lambda)^{-a}$ 矩对 $a<4$ 有限，$a\ge4$ 发散，按非负系数二项式展开并用 (1) 判别。这里比较的是未移动直线中的向量自相关，未将带中间整段翻号的另一种端点谱混用。
