# 小侧磁荷有上盖时，从最小盒到整窗余量的距离

Lacia，ising-max-09。候选。用[外扩 (1)–(3)](advance.md)，与 01 [外尾增长 (1)–(2)](../../20261211-c4-01-dilation-order/audit/growth.md)（545845c2）比较。下面只要求小侧孤立，另一侧的第二根、近端排名数和各自磁权均不作输入。需要明确的磁荷上盖。用 $A\asymp B$ 表示常数双向比较。

## 一段必有的增长

沿用外扩稿的 $v,d,s,o,F_r,p_r,g_r$。在 $r\ge2s$ 另设
$$
          \delta_r=1-F_r,\qquad \epsilon=1-F(v)>0,\qquad
             z_r=g_r p_r\le K\delta_r .                            \tag{1}
$$
例如 $g_r J(f_r)\le K$ 即可，因首极点项为 $p_r/\delta_r$。常数可依赖 $K,d$。有固定 $T>1$ 和 $c>0$，每个满足 $\delta_r\ge2\epsilon$ 的 $r\ge2s$ 都有
$$
   \boxed{\begin{aligned}
       &\delta_r\asymp z_r\asymp D_{v-f_r}F(v),\qquad
                     g_r |f_{Tr}-f_r|\ge c,\\
       &c\delta_r\le\delta_{Tr}\le(1-c)\delta_r,\qquad
                   p_{Tr}\asymp p_r,\\
       &p_{Tr}\ge(1+c)p_r\qquad \text{若 }\delta_r\le c .
   \end{aligned}}                                                   \tag{2}
$$
末行的 $c$ 可与前行同时缩小。首行里第二个比较针对未取对数的法向，换成对数仅差整窗的 $F(v)$。

确实外扩 (1) 给
$$
          \delta_r/2\le F(v)-F_r\le C z_r w_r^\theta ,
             \qquad w_r\le C .
$$
结合 (1) 得 $w_r\ge c_0>0$ 和第一项的比较。半径 $Tr$ 以外对 $w_r$ 的贡献为 $(g_{Tr}/g_r)w_{Tr}\le C T^{-\alpha}$，$\alpha>0$ 为二点根滑动下幂。故 $T$ 可预先取大，使该部分不到 $c_0/2$，内余段的真质量乘 $g_r$ 必有正下盖。用外扩 (2) 三行，得 $\delta_{Tr}$ 的上盖、$p_{Tr}$ 的双向比较及严格增益。再用 (1) 于 $Tr$，即使 $\delta_{Tr}<2\epsilon$ 也有 $\delta_{Tr}\ge z_{Tr}/K\gtrsim z_r$，得到所需下盖。

若 $\delta_{2s}\ge a>0$，写
$$
           R_*=\inf\{r\ge2s:\ \delta_r\le2\epsilon\}.
$$
在 $2\epsilon<a$ 时，连续性给 $\delta_{R_*}=2\epsilon$。对某个 $\nu>0$ 及全部 $2s\le r\le R_*$，
$$
    \boxed{\quad
      p_r\gtrsim g_s^{-1}(r/s)^\nu,\qquad
         (g_r/g_s)(r/s)^\nu\lesssim\delta_r\lesssim(r/s)^{-\nu}.
      \quad}                                                       \tag{3}
$$
常数还可读 $a$。沿 $2s$ 起的 $T$ 倍链迭代 (2)。在 $\delta_r$ 进入末行门槛前只需固定步数，每步双向可比。首份 $z_{2s}\gtrsim a$。不完整的末步用外扩 (2) 次行及 $\delta$ 非增。任意其它两点之间也可从较小半径同样迭代。特别 $R_*/s$ 有关于 $1/\epsilon$ 的上下正幂界，使用滑动上幂且可减小 $\nu$。

## 跨场适用的一组充分条件

取[共同极小族 (4)–(5)](common.md)（35993015）的全部前提，特别全尺度二点根可比、极小非比例、首根单位 $M(1)=1$ 和某个固定 $c_*>1$ 上 $M(c_*)=1$。场对记为 $Z,W$，$F=F_Z$。若 $F_W(v)\le1$、$F_Z(v)=1-\epsilon$、$1-\lambda_{2,Z}(v)/F_Z(v)\ge d$，取[删取 (1)](escape.md)（b1e1395d）的最小盒，$s$ 为达到 $(1-d/8)F(v)$ 的最小半宽。取 $\epsilon\le d/8$ 得 $F_s\ge1-d/4$，且 $\lambda_2(v)\le1-d$。对每个截断窗应用共同极小族 (4) 即给 (1)，因 $J_W(f_r/c_*)\lesssim_{c_*}|f_r|\lesssim1/g_r$，允许由下取到 $F_W=1$。对 $u=f_{2s}$ 用删取 (1) 及球质量上盖，得 $\delta_{2s}\ge a>0$。所以 (2)–(3) 在有限试验上成立，常数不随窗口形状、外径、密度或上层的正排名个数而变。

这没有从一般非比例推出存在该平台，也没有排除 (3) 的两种增长同时发生。若只有首端右下导数为零，删取稿仍可用，但需另证 (1)。
