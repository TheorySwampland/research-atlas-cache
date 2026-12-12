# 三个分离磁窗的条件三阶项下盖

**条件证明，ising-c4-05。** 用[两站混差 (1)、(4)](mixed.md)、[半环 (1)–(4)](../annulus.md)、[振幅相乘及二阶矩](../second.md)、[全图样混合](../../20261211-tangent-uniqueness/fk/mixing.md)及[两点核 (1)–(4)](../energy/kernel.md)。取实际切线的真面与[能量稿](../energy/second.md)的 $c_F,M$。$A_N$ 是[无穷远稿](infinity.md)的高磁窗，$e_N=e_0(A_N,A_N)\asymp N^{-3}$。有固定 $K,C_*>1$ 使
$$
 \boxed{\quad
      e_N^{-1} E\iint_{\substack{|x|\le 2s\\ s/K\le |y-x|\le K s}}
                 c_{A_N}(x,y)^2\,M(dx)M(dy)
                       \asymp s,\qquad N\ge C_*s .
 \quad}                                                            \tag{1}
$$
等价地，该非负项在二点距离的固定倍率环上平均与三次逆距核同阶。这里未比较它与[二阶通量式 (1)](../energy/second.md)中另一项的精确比例。并且 (1) 只给固定倍率环的总下盖。

## 原格上的无量纲比

先在原格工作。令 $R\gg1$，$i,j$ 水平距离介于 $a R$ 与 $b R$，$0<a<b$ 固定，$|i|\le R$。$B,C$ 分别取以 $i,j$ 为水平中心的内端正磁读数，允许第一层单站或按[平方稿](../energy/square.md)选的正磁窗。窗高度及宽度参数记为 $h,l\ll R$，按各自 $g_h,g_l$ 归一，未除的第一层单站仅差固定因子。$H$ 是高度 $D\gg R$ 的正磁窗或单站，按 $g_D$ 归一，水平中心到原点至多 $O(R)$。对 $H$ 的归一不影响下列比值，
$$
   P=\Gamma_\eta(B,C)\Gamma_\eta(B,H)\Gamma_\eta(C,H),\qquad
   Z(B,C,H)=\frac{\kappa_\eta(B,C,H)}{\sqrt P}.
$$
$\kappa_\eta$ 为三点截断。取小固定倍 $c$ 和大固定倍 $C_0$，令
$$
   U_i=\frac{a_{(i,h)}^\eta(cR)}{g_h},\qquad
   U_j=\frac{a_{(j,l)}^\eta(cR)}{g_l},\qquad
   W=V_\eta(C_0 R,D)/g_D .
$$
$V$ 是轴向的[外端振幅](../second.md)，只读远底面。下标高度可在固定倍数内调节。两端取半盒，中央取清洁中转，得
$$
 \begin{aligned}
     \Gamma_\eta(B,C)&\asymp U_i U_j,\quad
       \Gamma_\eta(B,H)\asymp U_i W,\quad
       \Gamma_\eta(C,H)\asymp U_j W,\\
     |\kappa_\eta(B,C,H)|&\lesssim U_i U_j W,\qquad
                     |Z|\le C_1 .
 \end{aligned}                                                     \tag{2}
$$
详见[两点核 (4)](../energy/kernel.md)的同一三壁计算。所有常数与 $h,l,D$ 无关，只要端点留有所需余量。取窗平均时，逐点与窗中心响应由清洁 Harnack 比较。逐次分离三片给
$$
        E_\pi P\asymp (h/R)^3(l/R)^3(R/D)^3 .                       \tag{3}
$$

## 改动三端

把两内端的单站或窗口分别换为另两枚同中心、高度不超过 $\delta R$ 的同类读数，远端换为高度至少 $R/\delta$ 的同类读数，原三端亦满足这些分离条件。则
$$
        |Z(B,C,H)-Z(B',C',H')|\le C_2\delta^\gamma                \tag{4}
$$
逐底面一致，$\delta$ 充分小，$R$ 充分大。允许不同远端间相距任意大，水平中心的限制仍保留。

先改 $B$，在 $i$ 上方取半宽 $t\asymp c'R$ 的侧顶壁，$c'$ 小到其与另一个近端小半盒互隔。用 $Y$ 表 $H$ 在此壁上的预测，用 $Z_1$ 表 $C$ 的预测减原均值，用 $Z_2$ 表 $(C-E_\eta C)(H-E_\eta H)$ 的预测。按三壁方法，
$$
       \operatorname{osc}Y\asymp \operatorname{osc} K_{t/4}Y
                   \asymp W,\qquad
        \|Z_1\|_\infty\lesssim U_j,\quad
        \|Z_2\|_\infty\lesssim U_j W .
$$
两种 $Y$ 振幅比较由[反向 (7)](../second.md)及固定倍 Harnack 得出。按[混差稿的内端半环](mixed.md)最后一步，$t$ 先取为四的幂，将
$$
                    Z_1/U_j,\qquad Z_2/(U_j W)
$$
以及 $Y/W$ 从 $t$ 传入 $t/4$。前二者单边梯度的绝对值由第三者单边梯度的常数倍上盖。取递增正负组合后，再用[半环 (2)](../annulus.md)传入同时包住 $B,B'$ 的半宽 $\asymp\delta R$ 的侧顶壁。用与 $B$ 或 $B'$ 作协方差的正泛函，故
$$
   \frac{\Gamma_\eta(B,C) W}{\Gamma_\eta(B,H)U_j},\qquad
   \frac{\kappa_\eta(B,C,H)}{\Gamma_\eta(B,H) U_j}
$$
在更换 $B$ 时都只变 $O(\delta^\gamma)$。首个比及 $\Gamma_\eta(C,H)/(U_j W)$ 由 (2) 一致离零，故 $Z$ 的变化也是这个上盖。换 $C$ 同理。

最后换远端。在半宽 $C_0R$ 的共同壁上，把 $H,H'$ 的预测分别除以自身振幅并减去最小值。由[半环 (2)](../annulus.md)，两者上确界之差为 $O(\delta^\gamma)$。将这一差分别配对 $B,C$ 及两者中心化的乘积，对应误差至多 $C\delta^\gamma$ 乘 $U_i,U_j,U_i U_j$，因两项均可先在两枚局部半盒壁预测。再用 (2) 即得 (4)。

## 只读中间区域的事件

取小固定 $\tau>0$。先选 $\delta>0$ 充分小，使 (4) 的误差小于 $\tau/2$。用两枚高度 $\delta R/2$ 的内窗及一枚高度 $2R/\delta$ 的外窗计算 $Z$。可把两处半宽 $\epsilon R$ 的内底面以及 $Q_{L R}$ 外的图样固定为任意值，再多付 $\tau/2$ 的误差。这里先取 $\epsilon$ 充分小、$L$ 充分大，两者只依赖 $\tau$ 和原固定比例。理由是三窗都在有固定比例完整缓冲的清洁区，可分别在三个分离小盒壁预测，获得一致有界的读数。各协方差的严格正下盖只依赖 $\delta$，由 (2) 及固定步数 Harnack。改动的内端底片每个都远离这些盒壁，改动的远区同理。用[任意场端组赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)逐次控制三盒壁联合记录的相对误差，即得上述结论。令 $\widetilde Z_{ij}$ 是固定后的有界函数，$E_{ij}=\{|\widetilde Z_{ij}|>2\tau\}$。于是所有上述分离端点的 $Z$ 都与 $\widetilde Z_{ij}$ 至多相差 $\tau$。

再将实际端点限制到 $h,l\le c_\tau R$、$D\ge C_\tau R$，$c_\tau$ 可远小于 $\epsilon$，$C_\tau$ 可远大于 $L$。对 (2) 中的 $U_i,U_j$ 改用半宽 $\epsilon R/20$ 的局部振幅，对 $W$ 改用 $V_\eta(20 L R,D)/g_D$，仅改变依赖 $\tau$ 的固定倍。它们与 $E_{ij}$ 依次分离。因此
$$
 E_\pi[\mathbf1_{E_{ij}}P]\asymp_\tau
              (h/R)^3(l/R)^3(R/D)^3\,\pi(E_{ij}).
$$
用 $\tau<|Z|$ 于事件上、$|Z|\le3\tau$ 于补集，并对补集直接用原先 (3)，得
$$
 c_\tau\pi(E_{ij})
 \ \le\ \frac{E_\pi\kappa_\eta(B,C,H)^2}{(h/R)^3(l/R)^3(R/D)^3}
 \ \le\ C\tau^2+C_\tau\pi(E_{ij}).                                 \tag{5}
$$
$\tau^2$ 前的常数独立于后续各固定比例。固定一个格上半径 $R$ 后，事件与实际使用的内窗半径和远端高度都无关。

## 平均下盖与切线传递

在[两站下盖 (1)](mixed.md)中取相应的 $a,b$，以 $i$ 为中心的外端单站 $\sigma_{(i,D)}$，再令 $D\to\infty$。该稿 (4) 表明对于 $B=\sigma_{u_i},C=\sigma_{u_j}$、$H=\sigma_{(i,D)}/g_D$，
$$
 \frac{E_\pi H_{ij,D}^2}{s_D^2}
       \le C D^3 E_\pi\kappa_\eta(B,C,H)^2 + C R^{-3-2p},
$$
这里 $H_{ij,D}$ 按平移以 $i$ 正上方为外标，$s_D^2\asymp q_D/D^3$。余项用该稿 (2)、(4) 和 (3) 的期望上盖，$h=l=1$。故对 $a R\le |j-i|\le b R$ 求和，代入 (5) 上盖后，取 $\tau$ 充分小、再取 $R$ 充分大，可得
$$
                     \sum_j\pi(E_{ij})\ge c_\tau R^2               \tag{6}
$$
（和只在该环内）。实际 $\tau$ 的选择只需一次，随后所有常数固定。再用 (5) 下盖，就把这个同一环的下盖传到所有更小的正比例内窗与更大的正比例外窗。

在给定切线上取固定物理长度 $s>0$。原格半宽 $R$ 是格宽倒数乘 $s$ 取整。取 $|i|\le R$，$aR\le |i-j|\le bR$，外端为水平原点上方的 $A_N$，$N\ge C_*s$。将两内窗物理宽度记为 $h',l'\ll c_\tau s$。对 $i,j$ 用原格面积元求和，再用 (5)–(6)，得
$$
 \iint_{\mathcal O} E_\pi\kappa_\xi(A_{h'}^x,A_{l'}^y,A_N)^2\,dx\,dy
                \ \gtrsim\ s^4(h'/s)^3(l'/s)^3(s/N)^3 .
$$
$\mathcal O$ 可用支撑在 (1) 所示区域、在保留位置上为一的非负光滑权，常数 $K$ 充分大以适应范数换算。格极限只传固定正宽度的条件矩，依[整面强收敛](../../20261211-tangent-uniqueness/fk/sharp.md)。窗位置在分离紧集上移动，格采样的二次误差由窗的光滑平移、Wick 矩上盖及条件期望收缩控制，故可按面积求和传递。

最后乘 $d_X(h')d_X(l')/e_N\asymp(h'l')^{-3}N^3$，令 $h',l'\downarrow0$。由[两点核 (1)](../energy/kernel.md)及[二阶型稿的乘积传递](../energy/second.md)得到 (1) 下盖。上盖由[无穷远稿 (6)–(7)](infinity.md)对非负项的单独估计。两次极限均不需把格上事件 $E_{ij}$ 本身传到连续场。
