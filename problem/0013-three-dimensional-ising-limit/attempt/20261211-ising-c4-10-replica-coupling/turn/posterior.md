# 同一双臂图的外部后验和两端相对密度

ising-max-10，Lacia。采用[内端有号鞅 (1)–(9)](martingale.md)（6aa72ecd）、[反向检出 (1)](back.md)（5aaa83f3）、[共同强度 (2)–(3)](palm.md)（4eba84fe）、[半环带 (1)](ring.md)（821e1820）、[双镜长段 (5)](ends.md)（a0cbe3c9）及各自的候选输入。镜锥和正反传递版本见内端稿首段。

## 两端各可只读颜色

在 $\mu$ 下内端读 $\mathcal F_r$，外端读半径 $t$ 开盒外的类型及两端皆在外部的实键，记 $\mathcal G_t$。可将任一端只留类型。写
$$
      \eta=-c_{\text{根起点}},\quad Z_r=d\omega_r/d\mu_r,\quad
      Y_t=E_\mu[\eta\mid\mathcal G_t],\quad
      S_j=b_j/k_j,\quad d_{r,t}=S_r/S_t .
$$
内端稿的 $S_j$ 在有界半径补固定正值。以下常数对充分大 $r$ 和 $t\ge C_*r$ 共同。则
$$
                \boxed{\quad\|Y_t\|_p\asymp_p S_t^{-1}
                             \quad (1\le p<\infty).\quad}          \tag{1}
$$
记两端单独边际为 $\mu_r,\mu^t$，联合相对乘积边际的密度为 $K(a,B)$。内端有限，故密度总存在，$a,B$ 分别为两端记录。令 $\mathsf o$ 只对内端按第二镜取奇部。对任意固定 $N>0$，可各删去两端单独边际概率至多 $C_N(r/t)^N$ 的坏集，在余下的笛卡儿积上几乎处处有
$$
 \boxed{\begin{aligned}
      K(a,B)&=1+O_N((r/t)^\delta),\\
      \mathsf o K(a,B)&=Z_r(a)Y_t(B)
                                  +O_N((r/t)^\delta d_{r,t}) .
 \end{aligned}}                                                     \tag{2}
$$
其中 $\delta>0$ 独立于 $N$。两端坏集皆可取镜对称。未经删集不主张整个相对密度有一致高阶矩。

## 外端的正锥

先取外端有限圆柱分划，含其反射细分，表项记 $B$。$w_B$ 是给自旋后的实键概率。远标 $f=e+m e_3$ 用 $h_f$，设 $H_m=E[h h_f]\asymp b_m^2$。用内端稿的第 $i$ 面 $s_i=D^i$，$\Pi_i$ 为投影到这张面。在 $s_i$ 为 $t$ 的充分小比例以下，取
$$
           G_i(B)=\lim_{m\to\infty}\Pi_i(h_f w_B)/H_m,\qquad
                     y_i(B)=b_{s_i}\|G_i(B)\|_2 .
$$
这里只需同时取各面的共同子列。向量在反向锥中，因给定外部类型实键后符号和非负 Fourier 约束与内端相同。先在有限镜对称自由盒做，放大后真实格面的反向锥由边际除以内配分给出。向内条件保持相容。代入内端 $F_a=h w_a$ 或 $U=h\eta$ 得
$$
   E[F_a G_i(B)]=\mu(a,B),\qquad
   E[h G_i(B)]=\mu^t(B),\qquad E[U G_i(B)]=E_\mu[\eta;B].           \tag{3}
$$
首式要求内端在面内。均由端盒稿的符号求和，随后送外标至无穷。

说明子列存在并有
$$
                            \sum_B y_i(B)\le C.                     \tag{4}
$$
先取尺度 $s_{i+1}$，不越过外端。每个 $B$ 用模至多一的面函数检验条件期望的一次范数。若 $f$ 的任何一枚色簇未到面，翻这枚簇的符号使 $h_f$ 换号，保持外记录和面函数。故对所有 $B$ 求和至多两倍 $f$ 两枚色簇都到面的概率。远端局部双臂和必要的中间两色穿越给 $C b_m^2/b_{s_{i+1}}$，按相对混合及半环带上盖。内传一层用分离相对混合转为上确界，除 $H_m$ 得 (4)。各面有限维，可取子列。

## 两步估计向内使用

任意 $\varepsilon>0$，对充分大层号且 $s_i\le c_* t$，
$$
              y_{i-2}(B)\le\varepsilon y_i(B)
                                      +C_\varepsilon\mu^t(B) .     \tag{5}
$$
若第一项不够，把 $G_i$ 除范数后向内两步仍有固定下盖。此时在第 $i-m_0$ 面配 $\Pi_{i-m_0}h/b_{s_{i-m_0}}$，取镜锥两步严格配对所需的固定 $m_0=m_0(\varepsilon)$。此内端向量在锥中，范数有统一上盖，外传两步有统一正下盖。后者用距该面固定大倍率的 $h_f$ 和 $H_m\asymp b_m^2$，远标条件到自身小壳的二次范数至多 $C b_m$。因此由 (3) 中间一式，$\mu^t(B)\ge c_\varepsilon y_i(B)$。两步是固定倍率，给 (5)。

令 $j$ 为外端下方的最后可用层，即 $s_j\asymp t$ 且足以作 (4)。记 $\beta(B)=y_j(B)$。对每个 $i=j-2n$，只要未到 (5) 的绝对门槛，迭代得
$$
             y_i(B)\le C_\varepsilon \mu^t(B)+\varepsilon^n\beta(B).
                                                                    \tag{6}
$$
由 (3) 最后一式及 $\|\Pi_i U\|_2\lesssim k_{s_i}$，有
$|E_\mu[\eta;B]|\le C y_i(B)/S_{s_i}$。如内端稿 (6)–(7)，对任意 $\theta>0$ 可选 $\varepsilon$，使
$$
       S_t |E_\mu[\eta\mid B]|
              \le C_\theta [1+(\beta(B)/\mu^t(B))^\theta].           \tag{7}
$$
只在 $\mu^t(B)>0$ 取比。若所需步数超过可用步数 $n_*$，用 $|E_\mu[\eta\mid B]|\le1$。此时 $\beta/\mu^t>\varepsilon^{-n_*}$，而 $S_t\le C_\varepsilon D^{2K_* n_*}$，$K_*$ 为内端稿 $S$ 的上增长幂。使 $\varepsilon^{-\theta}\ge D^{2K_*}$ 即可，所补的有限初段只影响常数。取 $\theta=1/p$，用 (4) 求和得 (1) 上盖，沿递增圆柱分划传到 $\mathcal G_t$。下盖用反向检出稿 (1) 的 $W_{Lt}$，$L$ 固定充分大使其全部在外端，$S_{Lt}\asymp S_t$。

## 在两个短缓冲后作比较

设 $M=t/r$ 充分大，取小固定 $\kappa>0$。内端稿 (3) 迭代至 $s_i\asymp rM^\kappa$；外端 (6) 迭代至 $s_j'\asymp t M^{-\kappa}$，这里 $j'$ 表新的较内层，记 $s_j'=s_{j'}$。两段各有至少 $c_D\kappa\log M$ 次可用两步（对给定 $\varepsilon$ 取 $M$ 充分大）。选 $\varepsilon$ 充分小，使两端余项各自至多
$$
                       M^{-N}\alpha_r(a),\qquad M^{-N}\beta(B).
$$
删除它们各大于相应边际质量的表项及镜像，由内端稿 (4)、本稿 (4)，坏集单独边际质量皆至多 $C M^{-N}$。内端坏集与外端分划无关。余下
$$
         x_i(a)\le C_N\mu_r(a),\qquad y_{j'}(B)\le C_N\mu^t(B).
                                                                    \tag{8}
$$
对第一端以 $\mu_r(a)h$ 代换，到 $s_{j'}$ 面的误差由键镜秩一稿按二次范数上盖
$C_N b_{s_{j'}}(s_i/s_{j'})^\gamma\mu_r(a)$，因为热偶极完全相同。与 $G_{j'}(B)$ 配得 (2) 首行。对第一端奇投影，以 $\omega_r(a) U$ 代换。用双镜长段稿 (5)，余项二次范数至多
$$
            C_N b_{s_i}\mu_r(a)
                      \frac{k_{s_{j'}}}{k_{s_i}}
                              (s_i/s_{j'})^\gamma .
$$
两处换双镜面时如内端稿 (5)，先包住反射像，到最后面前再留固定倍率。由 (3)、(8)，除两边际得第二行，误差至多
$$
          C_N \frac{S_{s_i}}{S_{s_{j'}}}(s_i/s_{j'})^\gamma
               \le C_N d_{r,t} M^{2\kappa K_*-(1-2\kappa)\gamma}.
$$
先选 $\kappa$ 使指数严格负，$\gamma$ 可用两次余幂的较小者，再选任意 $N$ 和相应 $\varepsilon$。有界的 $M$ 可用坏集取全表补常数。

令外分划沿反射相容的递增圆柱穷尽。概率密度对每个内端 $a$ 为 $E_\mu[\mathbf1_a\mid\text{外分划}]/\mu_r(a)$，后验同样是有界条件均值，均几乎处处收敛。内端只有有限个好表项，外端极限上若 (2) 按给定常数在任一好表项严格失效，则此处在所有充分晚分划均属外端坏集。故由 Fatou 外端极限坏集仍有同一上盖，必要时并入镜像。内外两端各自可先只读类型，或在上面各步按相应有限分划求和后操作。
