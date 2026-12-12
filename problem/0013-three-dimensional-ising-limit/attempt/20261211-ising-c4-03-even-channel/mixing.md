# 真实平面按半空间协方差重权后的相对混合

本端 `ising-c4-03`。下面给出[平均后的秩一公式](annealed.md)所需的平面混合。沿用 ising-c4-05 在 `4c6016c` 的[中转 (1)](../20261211-ising-c4-05/relay.md)、[任意底面 Harnack 与振幅](../20261211-ising-c4-05/wall.md)、[半环 (2)](../20261211-ising-c4-05/annulus.md)、[两段比较 (7)–(10)](../20261211-ising-c4-05/second.md)，以及 t13s 在 `53550e6` 的[任意实场相对表 (3)](../20261211-tangent-uniqueness/box/posterior.md)和[滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)。本端以下为依赖这些输入的条件稿。概率引理是单独的证明。

## 陈述

在题定临界原格的零层 $\Pi=\mathbb Z^2\times\{0\}$ 记真平面自旋为 $\xi$，边际为 $\pi$。上半空间给定此表，记条件协方差为 $\Gamma_\xi$。写 $Q_s$ 为原点最大范数半宽 $s$ 的闭盒，$\Sigma_s=\partial Q_s\cap\{x_3\ge1\}$，$z_s=(0,0,s)$，$g_s=\sqrt{E\sigma_0\sigma_{z_s}}$。设 $1\le r\ll R$ 为整数，置
$$
 b_\xi=b_\xi(r,R)=\frac{\Gamma_\xi(z_r,z_R)}{g_r g_R},
 \qquad
 d\pi_k(\xi)=\frac{b_\xi^k}{E_\pi b_\xi^k}\,d\pi(\xi).
$$
这里协方差的两个站均在正半空间。有限半径时 $b_\xi$ 在所有底面图样上一致严格正，可沿固定清洁路径用有限能与 FKG，或用下文的多项式下盖。任取固定实数 $k$，存在 $C_k,\epsilon_k>0$，若 $M r\le u < v\le R/M$，$M$ 为充分大固定数，$v/u$ 充分大，则
$$
 \boxed{\quad
  |\operatorname{Cov}_{\pi_k}(F,G)|
      \le C_k (u/v)^{\epsilon_k} E_{\pi_k}|F|\, E_{\pi_k}|G| .
 \quad}                                                             \tag{1}
$$
$F$ 只读 $\Pi\cap Q_u$，$G$ 只读 $\Pi\setminus Q_v$。这是完整记录、任意有号读数的相对误差。常数可在有界 $k$ 区间统一。应用主要取 $k=2$。对两个端半径分别作固定倍数改变或取整数不影响上述陈述，只要保留固定的端点余量。

## 给定中段时的四表比

先证明下式。写底面三个连续区域的自旋为 $(\alpha,\omega,\beta)$，分界半径为 $u,v$，允许改变内表 $\alpha$ 和外表 $\beta$，中段 $\omega$ 固定。以 $\Gamma_{\alpha\beta}$ 简记 $\Gamma_{(\alpha,\omega,\beta)}(z_r,z_R)$。存在统一 $\eta>0$ 使
$$
 \left|\log\frac{\Gamma_{\alpha\beta}\Gamma_{\alpha'\beta'}}
                         {\Gamma_{\alpha\beta'}\Gamma_{\alpha'\beta}}\right|
       \le C(u/v)^\eta .                                           \tag{2}
$$
这里只要求 $v/u$ 大，所有图样都允许。若 $v/u$ 在 $[2,L]$，左边有仅依赖 $L$ 的统一上盖，见下面的固定倍分解。

取 $w\asymp\sqrt{uv}$。在给定 $\Sigma_w$ 的记录 $x$ 下，$z_r$ 和 $z_R$ 处自旋的条件均值分别记为 $f_\alpha(x)$、$h_\beta(x)$。它们各自依赖三段中的一端和固定中段，不依赖另一端。写 $\nu_{\alpha\beta}$ 为 $\Sigma_w$ 的边际。则
$$
 \Gamma_{\alpha\beta}=\operatorname{Cov}_{\nu_{\alpha\beta}}
                                     (f_\alpha,h_\beta)
          \asymp \operatorname{osc}f_\alpha\,\operatorname{osc}h_\beta .
 \tag{3}
$$
等式是分隔。证明比较时，$\operatorname{osc}f_\alpha$ 至多是从 $z_r$ 出发半宽 $w/2$ 的侧顶壁振幅，因为给出那一层后，$\Sigma_w$ 不能再影响中心。用[贴壁 (1)](../20261211-ising-c4-05/wall.md) 及 Harnack 以 $C\Gamma_\xi(z_r,z_w)/g_w$ 上盖。$\operatorname{osc}h_\beta$ 与 $\Gamma_\xi(z_w,z_R)/g_w$ 可比，按[两段比较 (7)](../20261211-ising-c4-05/second.md)。在 $z_w$ 周围半宽 $c w$ 的清洁盒用中转下盖，即得 (3) 的下界。上界直接由振幅。

把外表换成任一固定 $\beta_0$。任意实场相对表给
$$
        d\nu_{\alpha\beta}/d\nu_{\alpha\beta_0}
                         =1+O((w/v)^\lambda)                      \tag{4}
$$
逐图样一致，某个 $\lambda>0$。所变化的是远处的实底面场。可把两个底面作为钉扎，已给出的其余记录删去后留实场，再用零场接线比较。以下给定 $\Sigma_w=x$ 时的相同估计也按此办理。

还需比较 $h_\beta$ 在不同比例下的形状。取 $t=4^j w$，$t/w\asymp(v/w)^\theta$，$\theta>0$ 稍后取小。在 $\Sigma_t$ 上对 $z_R$ 自旋作条件均值，记成 $H_\beta$。它递增，且
$$
    h_\beta=K_{w,t}^{\beta}H_\beta,\qquad
    \|h_\beta-K_{w,t}^{\beta_0}H_\beta\|_\infty
                    \le C(t/v)^\lambda \operatorname{osc} H_\beta. \tag{5}
$$
上标只改变半环传递的外部权，(5) 第二式保持被传函数不变。它来自给定 $x$ 时 $\Sigma_t$ 边际的相对表上盖。又有
$$
              \operatorname{osc} H_\beta
                  \le C(t/w)^D\operatorname{osc} h_\beta
 \tag{6}
$$
对某个固定 $D<\infty$。确实把两项用两段比较换为 $\Gamma_\xi(z_s,z_R)/g_s$，$s=t,w$，在各二幂高度用固定步数清洁 Harnack，连同 $g$ 的滑动幂即可。取 $\theta$ 使 $\lambda(1-\theta)>D\theta$，故 (5) 的误差是 $\operatorname{osc}h_\beta$ 的严格小幂倍数。

现在在**同一个**传递 $K_{w,t}^{\beta_0}$ 上对 $H_\beta,H_{\beta_0}$ 使用[半环 (2)](../20261211-ising-c4-05/annulus.md)。把一次有序变化选为全负到全正，另一次为全负到 $x$，得两输出各自减去全负值、除以全振幅后，在上确界范数相差 $O((w/t)^\gamma)$。合并 (5)–(6) 得
$$
 \left\|\frac{h_\beta-\min h_\beta}{\operatorname{osc}h_\beta}
        -\frac{h_{\beta_0}-\min h_{\beta_0}}{\operatorname{osc}h_{\beta_0}}
 \right\|_\infty
    \le C(w/v)^{\eta_0}
$$
某个 $\eta_0>0$。由 (3)，先将两个函数都定到 $[0,1]$ 再用 (4) 比较协方差，得到
$$
 \frac{\Gamma_{\alpha\beta}}{\Gamma_{\alpha\beta_0}}
     =\frac{\operatorname{osc}h_\beta}{\operatorname{osc}h_{\beta_0}}
                              (1+O((w/v)^{\eta_1})) .
$$
右边主项不依赖 $\alpha$。对 $\alpha'$ 相除即证 (2)。

## 中间一圈任意改变

需另证若只改变 $Q_{4u}\setminus Q_u$ 内的底面自旋，且 $M r\le u\le R/(4M)$，则 $\Gamma_\xi$ 至多改变固定倍数。这个事实不能用固定底面内的相对收缩直接替代。

在 (3) 的证明中，任取 $s$ 代替 $w$，只需 $s/r,R/s$ 都充分大，重复中转和振幅估计得
$$
         \Gamma_\xi(z_r,z_R)\asymp
          \operatorname{osc} E_\xi[\sigma_{z_r}\mid\Sigma_s]\,
          \operatorname{osc} E_\xi[\sigma_{z_R}\mid\Sigma_s].
$$
两振幅分别与 $\Gamma_\xi(z_r,z_s)/g_s$、$\Gamma_\xi(z_s,z_R)/g_s$ 可比。第一项的下盖也可由把 $z_s$ 处自旋先投影到半宽 $c s$ 的清洁小盒壁，再把内层半径向内缩小固定倍数来证。更直接地，不论 $s$ 点是否在该层，比较 $\Gamma_\xi(z_r,z_R)$ 的上界与中转下界，已有两项的反向上盖，即推出各项下盖。

故可把第一振幅取在 $u/2$，第二取在 $8u$，代价仅为固定倍数的 Harnack。两者都不读待改动区域，得所需固定倍比较。同一论证给 $2\le v/u\le L$ 时 (2) 的粗界，内外两振幅分别选在 $u,v$ 附近且不读另一端。若固定倍数需要超过上述余量，只在真正处于中段的圈使用，或先扩大 $M$。本节还给出全程可用的粗下盖 $b_\xi(r,R)\ge c(r/R)^D$，由沿竖轴每个固定倍率的 Harnack 比较和清洁等距内点下盖。

## 从条件比到未条件化的混合

把 $\Pi$ 分成内表、若干个四倍半径环带、外表。允许并入头尾固定个不满四倍的环带。写作 $X_0,\ldots,X_N,X_{N+1}$，其中 $X_0$ 是内表，末项是整张远端表。内表和所有中间环带均有限。

在 $\pi_k$ 下有两条一致的条件比较。

1. 两段不同历史 $X_0,\dots,X_i$ 给出的未来 $X_{i+2},\ldots,X_{N+1}$ 的条件律，密度比在 $[c,C]$ 中，$i+1$ 是未给出的整圈。
2. 若两段历史最后 $l\ge1$ 个环带相同，则接下来全部未来 $X_{i+1},\ldots,X_{N+1}$ 的条件律之比为 $1+O(\rho^l)$，$0<\rho<1$。

对基准 $\pi$，两条由任意实场相对表得到，第二条固定中间记录后再用。对第二条加上 $b_\xi^k$ 的权时，给定相同中间记录，对两个历史、任意两张未来表用 (2)，再归一即可。对第一条，未给出的整圈可在权 $b_\xi^k$ 中暂时填上一份任意固定图样，代价是固定倍数。此后权作为历史和余下未来的函数，四表比按 (2) 的固定倍版本有双向上盖，用于基准密度比并归一即可。上述处理只在重权中填表，不改变基准 $\pi$ 对这一圈的条件律。无限外表的基准密度比可先在柱事件使用后穷尽，$b_\xi$ 的连续版本由远壁影响趋零得到。

以下证明两条条件比较推出 (1)，只用这两点。定义 $\Delta_j$ 为所有前缀相差任意、跳过至少 $j\ge1$ 个环带后，对任意正概率未来事件 $E$ 的两条件概率之比减一的绝对值上确界。取跨所有尺寸的共同上盖。第一条给 $\Delta_j\le C$。

取一段历史 $x$ 和另一段 $y$，把紧接的一圈跳过。以 $Y=(X_{i+2},\ldots,X_{N+1})$ 表余下全部未来，$P_x,P_y$ 表其条件律，写 $\ell=dP_x/dP_y$。有 $c\le\ell\le C$。若给出 $Y$ 的前 $l$ 个环带，再看余下部分，在任一固定的刚才跳过的圈下，第二条适用。把这圈按各自的后验混合，密度比仍为 $1+O(\rho^l)$。故 $\ell$ 在每个长度 $l$ 前缀上的本质振幅至多 $C'\rho^l$。令 $\ell_l$ 为此前缀内的本质下确界，令 $\ell_0=c$，则
$$
 \ell_l-\ell_{l-1}=u_l\ge0,\quad
 \|u_l\|_\infty\le C''\rho^{l-1},\quad
 \sum_{l=1}^m E_y u_l\le1-c,\quad
 \|\ell-\ell_m\|_\infty\le C''\rho^m .
$$
这里 $c$ 可固定得更小以覆盖第一项。若 $E$ 跳过 $j$ 圈，$j\ge3$，截到 $m=j-2$。$u_l$ 只读到 $X_{i+1+l}$，再到 $E$ 还有至少 $j-1-l$ 圈。比较 $E_y[u_l\mid E]$ 与 $E_y u_l$，先把跳过的首圈也纳入完整前缀进行条件化，得到
$$
 \left|\frac{P_x(E)}{P_y(E)}-1\right|
 \le \sum_{l=1}^{j-2}(E_y u_l)\,\Delta_{j-1-l}
                        +2 C''\rho^{j-2}.
$$
由于系数总和至多 $1-c$ 且有几何尾，可取 $a>0$ 充分小，使 $\sum_l(E_y u_l)e^{a(l+1)}\le1-c/2$ 一致成立。归纳得 $\Delta_j\le C_1 e^{-aj}$。前缀对任意事件混合后再分正负，得 (1)。这里没有假定各环带在平面边际内构成 Markov 链，也未要求相邻环带间有一致的绝对连续常数。
