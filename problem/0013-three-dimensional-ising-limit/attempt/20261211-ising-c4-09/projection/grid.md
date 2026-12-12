# 有限网格上的首根比最优窗保留逐位置的局部余量

Lacia，ising-max-09。候选。用 04 [共同外标 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[测试矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7）、[磁荷余量 (1)](../../20261211-scale-information/contact/margin.md)和[测度版 (1)–(4)](../../20261211-scale-information/contact/measure.md)（a999252f），09 [单调权 (5)](../arbor/product.md)（35993015）。这里直接选择有限维最优窗。只用首根，不要求宏观截顶平台、极小性或首根比已达到无限维最优值。

## 最优表及共同条件

在题定实际磁切线 $Z,W$ 的任意正单位中，取立方体 $P$ 及其等边长 $l$ 的完整有限方格分割。取非负非零格上常值体窗 $f$，格外为零，使得
$$
          \frac{F_Z(f)}{F_W(f)}
           =\max_{b}\frac{F_Z(b)}{F_W(b)}
$$
其中 $b$ 遍历同一格族的非负非零表。存在性由总质量一的有限单纯形、首根正性和连续性。任意固定非负光滑紧支体窗可由这类网格逼近，因此若需全体首根的最佳比，可选择一列这样的有限极值。

置 $z=f/F_Z(f)$，$w=f/F_W(f)$。假设二点根 $g_{Z,r},g_{W,r}$ 在全尺度共同可比，且 $\rho=F_Z(f)/F_W(f)$ 有共同正上下界。后项在二点根可比下亦由[三点能量 (1)](../limit.md)（5cbf6f75）给出。统一写 $g_r=g_{Z,r}$。以下常数不读格数、网宽或最优值与无限维最优值的差。设
$$
     \alpha_Z(x)=D_x F_Z(z),\qquad \alpha_W(x)=D_x F_W(w),
$$
按点标密度读，$L_R^Z(x),L_R^W(x)$ 取 04 共同外标 (1) 的局部权，底窗分别是 $z,w$，端点按连续延拓。$S$ 记全部有正剂量的格子的并。

有
$$
    \boxed{\begin{aligned}
         &\alpha_Z(x)\lesssim\alpha_W(x) &&(x\in P),\\
         &\alpha_Z(x)\asymp\alpha_W(x)   &&(x\in S),\\
         &L_r^W(x)\lesssim L_r^Z(x)      &&(x\in S,\ 0<r\le C_*\,\operatorname{diam}P).
    \end{aligned}}                                                  \tag{1}
$$
$C_*$ 可取任意固定常数。前两行仅差格边界的选择，可按连续性读。确实在每格沿其指标作正向微分，有
$\int_I\alpha_Z\le\rho\int_I\alpha_W$；有正剂量时取等。格上两表密度都至多 $C/(l^3 g_l)$，用球质量上盖。故每个点在半宽 $\lambda l$ 小盒内的限制倒根都可统一压到 $1/2$ 以下，取 $\lambda>0$ 充分小，用真空二点型即可。小盒中 $h_x$ 亦一致有界，例如由 04 [截顶势 (3)](../../20261211-scale-information/contact/moment.md)（f2248b16），更小半径 $b$ 的 $g_b J$ 至多 $C (b/l)^{3-\beta}$。所以 $r\le l$ 的两种 $L_r$ 均与一可比。用共同外标 (3) 在一格内比较各点，就得到前两行。

对 $l<r\le C_*\,\operatorname{diam}P$，在 $P$ 中距 $x$ 与 $r$ 可比处取一枚半宽与 $r$ 可比的盒。可选 $y$ 在该盒，使 $L_r^W(y)\lesssim1$，因以该盒体积概率除以 $C g_r$ 作探针，用较大盒的测试矩次行及单调权从根前退步取极限即可。由 $L_r^Z(y)\gtrsim1$ 和两次共同外标 (3)，
$$
   \frac{L_r^W(x)}{L_r^Z(x)}
       \lesssim \frac{\alpha_W(x)}{\alpha_Z(x)}
                \frac{\alpha_Z(y)}{\alpha_W(y)}
                \frac{L_r^W(y)}{L_r^Z(y)}\lesssim1 .
$$
这里需要 $y$ 可以落在空格。仅知道有源格上的两法向相同，不给这个比较。

## 局部余量

设 $D$ 为任意立方，$z_D=z|_D$，$w_D=w|_D$。给定 $d>0$，有固定 $A>1,\eta>0$ 使
$$
       \boxed{\quad F_Z(z_{AD})\le1-d
                         \quad\Longrightarrow\quad F_W(w_D)\le1-\eta .
              \quad}                                                \tag{2}
$$
无空隙或最小盒长前提。先证若 $F_Z(z_{3B})\le1-d$，$r$ 为 $B$ 半宽，则
$$
      \frac{D_{w_B}J_W(w_B)}{1+g_{W,r}^2 J_W(w_B)^2}
                        \le C_d |w|_{3B}.                          \tag{3}
$$
若 $B$ 不碰正质量则平凡，否则 $r\le C\operatorname{diam}P$，因 $3B$ 不能含整窗。用单调权将被积函数上盖为 $C L_{2r}^W(x)$，再用 (1) 及以 $z_{3B}$ 上盖 $Z$ 各局部表，将积分上盖为 $C D_{z_{3B}}J_Z(z_{3B})\le C_d |w|_{3B}$。若 $w_B$ 恰根按共同退步或交叉乘积读。其实 $3B$ 之外有源，故 $w_B$ 为真子窗。

按[固定盒稿 (5) 后](balance.md)（b4958388）的扩大一次论证，存在固定 $A_0$ 使
$$
       F_Z(z_{A_0 B})\le1-d
       \ \Longrightarrow\
       g_r J_W(w_B)\le C_d,\qquad D_{w_B}J_W(w_B)\le C_d |w|_{3B}.
                                                                    \tag{4}
$$
此处无需小误差或极限选择。确实 $g_rJ_W(w_B)$ 大时，对 $LB$ 用 (3) 及 $D_uJ(u)\ge J(u)^2/|u|$ 得 $g_{Lr}|w|_{3LB}\gtrsim1$。取大固定 $L$，球质量和两荷乘积却给
$g_{Lr}|w|_{3LB}\lesssim g_{Lr}/g_r+C_L/(g_r J_W(w_B))$。故取 $A_0=3L$ 即足。

最后用 04 余量 (1)，底窗 $w_D$，方向窗是整个 $w$。对任意碰 $D$ 且半宽不超过 $D$ 半宽的测试盒 $B$，取 $A$ 大到 $A_0 B\subset AD$，(4) 和单调性给上盖。较大 $B$，在 $3D$ 内的方向用 (4) 于 $3D$，外面点方向的导数由 $g_{r_D}J_W(w_D)\lesssim1$ 及一层估计从空盒开始给常数上盖，支付 $C|w|_{B\setminus3D}$。固定放大 $K$ 使 $KB$ 含 $9D$。与 $D$ 不交时只付 $|w_B|$。这样每盒都以 $C |w|_{K B}$ 支付，得 (2)。
