# 整面减键后，原单位磁迹消失的精确窗口

令 $-\beta_c\le u\le0$，所有跨面键同改为 $\beta_c+u$，记二点为 $G_u$。[稀疏环](ring.md)与[热窗](sheet.md)的尺度为 $\mathcal D_s=s^2p_s$。有正数 $\delta,\xi$，使 $x,y$ 在接缝的同一格面或两张相邻格面，$s=1+|x-y|_\infty$ 时，
$$
     0\le 1-\frac{G_u(x,y)}{G(x,y)}
             \le C\min(1,(|u|\mathcal D_s)^\delta).                 \tag{1}
$$
同一结论允许两点在体内。反向对于接缝的同一格面上的两点或相邻面的两点，在 $s$ 充分大时有
$$
    1-\frac{G_u(x,y)}{G(x,y)}
                 \ge c\min(1,|u|\mathcal D_s) .                    \tag{2}
$$

所以对 $R\to\infty$ 的任一列和任一非负非零光滑紧支面窗 $f$，有
$$
 \boxed{\quad
   E_u\left[\left(\frac1{R^2 g_R}
          \sum_{i\in\mathbb Z^2} f(i/R)\sigma_{(i,0)}\right)^2\right]\to0
              \quad\Longleftrightarrow\quad
                         |u|\mathcal D_R\to\infty .
        \quad}                                                       \tag{3}
$$
若 $|u|\mathcal D_R$ 有界，则每个足够小的相对尺度 $s/R$ 上，面二点与全格二点有定量一致性，(1) 的右侧至多 $C (s/R)^\xi$，常数可依幅度上界。若 $|u|\mathcal D_R\to0$，所有原单位磁矩的改动趋零。若其下极限严格正，以同一窗的二阶矩检测，改动也有严格正下限。

## 磁标可以落在被改的键间

在直径 $Cr$ 的一片接缝键上按[单面热窗](sheet.md)改动，允许任意 $|u_e|\le1$。取任意两枚固定格点 $x,y$，可与热标签相碰。若 $1+|x-y|_\infty\le Cr$，在 $|z|$ 为充分小常数时，写 $G_z^{\rm patch}$ 表改量 $zu_e/\mathcal D_r$ 后的二点，则
$$
   \big|G_z^{\rm patch}(x,y)-G(x,y)
          -\tfrac z{\mathcal D_r}\sum_e u_e
                       \operatorname{Cov}(\varepsilon_e,\sigma_x\sigma_y)\big|
                     \le C |z|^2 G(x,y).                            \tag{4}
$$
一次项的绝对值至多 $C |z| G(x,y)$。这里固定 $x,y$ 后只需其距离上盖，两个磁标相对于扰动片的位置任意。

给出[二维森林积分](sheet.md)中额外两标的处理。使用[热级数 (5)–(9)](../../../20261211-tangent-uniqueness/scale/thermal-series.md)的带标记森林，每棵树大小上界由五换为固定的 $m$，第六近改为第 $m+1$ 近，固定组的归纳不变。选择 $m$ 充分大，令 $d(1+1/m)<2$ 且 $2b\le (m-1)d/m$，其中 $b<3/4$ 为磁滑动幂，$1<d<2$ 如单面热窗稿。若 $s\le Cr$，各磁根所费 $g_{\min(R_i,s)}$ 至多 $C g_s\max(1,r/R_i)^b$。余下顺序令两枚磁标在所有热标之前，设 $a=r n^{-1/2}$，前标的最小距离记作 $D_i$。

对于 $1\le t<a$，$R_i\le t$ 且 $D_i>3t$ 的各热根有互不重叠的 $m$ 枚后标可付 $d/m$，并且这些后标离所有磁标都超过 $t$。每一枚 $R_i\le t$ 的磁标有至少 $m-1$ 枚热标在 $t$ 内，它们的 $D_i$ 至多为 $t$。即使两枚磁标需用同一批热标，$(m-1)d/m\ge2b$ 足够同时支付。因此两磁标的顺序费用全部转给了热标，二维积分所需两指数仍为 $d+d/m$ 和 $d/m$。$k$ 枚热根的森林数至多 $C^n(n+2)!/k!$，且 $n\le m(k+2)$。根项给出的 $n^{(dk+2b)/2}$ 保留热窗稿所需的阶乘界。故扣除低阶纯热项后，分子在固定圆盘的上界是 $C G(x,y)$，分母在更小圆盘离开零。Cauchy 展开得到 (4)。

## 近处与远处的改动

取 $r=\lceil Ls\rceil$，$L$ 充分大。只在以 $x$ 为心的半宽 $r$ 盒内按整面方案改键，其他键保留原值。若 $|u|\mathcal D_r$ 充分小，(4) 给该图的二点改动至多 $C |u|\mathcal D_r G(x,y)$。整面继续减键时，因两图仍有共同近区规格，二点改动至多 $Cq_r$。确切地，用自由近盒作两者的共同下界，用给外壁全正作共同上界，二者相差由 GHS 至多是两正臂的积。近盒所有键不超过临界，所以每臂均至多 $C g_r$。

由 $p_r\le C p_s$，$\mathcal D_r\le CL^2\mathcal D_s$。令 $v=|u|\mathcal D_s$ 很小，取 $L=v^{-1/(2+2\alpha)}$，其中 $g_r/g_s\le C L^{-\alpha}$。此时 $|u|\mathcal D_r$ 充分小，得到相对误差 $C(vL^2+L^{-2\alpha})\le C v^{\alpha/(1+\alpha)}$。较大 $v$ 用 GKS 即得 (1)。

取两点在指定接缝面的情形。只在距两标均为 $s$ 的固定倍范围内选 $c s^2$ 枚跨面键。按[热分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)，每枚键与磁对的协方差至少为 $c p_s q_s$。在这片上用 (4) 将键减弱 $\min(|u|,c_0/\mathcal D_s)$，$c_0$ 取小使一次项支配余项。继续补成整面只使二点更小，即得 (2)。

## 线性磁迹与高阶

(3) 的充分性见[稀疏环稿末节](ring.md)。若 $|u|\mathcal D_R$ 不趋无穷，取有界子列。由[单面热窗 (2)](sheet.md)，沿此子列在 $s\le\epsilon R$ 上有 $|u|\mathcal D_s\le C\epsilon^\eta$。选 $\epsilon$ 足够小，(1) 给此处二点至少为全格一半，$f$ 正的一对小窗即给方差的正下界。相反，若 $|u|\mathcal D_R$ 的下极限严格正，则用 (2) 在两枚固定分离且窗权有正下界的小窗上积分，给出方差相对原值的严格下降。

当 $|u|\mathcal D_R\to0$，任取固定紧支体窗和面窗的有限组。把各窗连同自身的规范收入同一枚非负包络 $w$，可直接将各窗绝对值相加。包络的全格方差由平面、体内二点行和及 Cauchy 一致上盖。对支撑内每对标记，(1) 和 $\mathcal D_s\le C\mathcal D_R$ 给相对误差 $o(1)$，故包络方差的下降是 $o(1)$。按[有序图的磁化耦合](order.md)可同时使各个窗读数的均方差趋零。Wick 上盖与 Schwartz 尾部逼近给所有混合矩的结论。整个论证不需要先选一条切线。
