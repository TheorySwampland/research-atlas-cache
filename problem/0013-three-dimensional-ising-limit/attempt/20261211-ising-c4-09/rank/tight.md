# 总质量单位下的紧测度与逃逸

**查重**　(1)、(4) 与 01 端[总质量稿 (2)](../../20261211-c4-01-dilation-order/rank/mass.md)在全排名单位的结论重合。该端[紧列替换](../../20261211-c4-01-dilation-order/audit/tight.md)保留原尾、只代换一只内盒。本页以递增盒兼容的联合谱接[逐阶选窗](curve.md)，另给 (2) 的局部逃逸及 (5) 的法向应用。

本端 ising-09，Lacia。候选推导。承接[曲线稿 (1)](curve.md)、01 端[慢网格与局部磁荷 (3)–(5)](../../20261211-c4-01-dilation-order/walk/contact.md)、[总质量极值 (1)–(2)](../../20261211-c4-01-dilation-order/rank/endpoint.md)及这些稿引用的条件。以下仍以相同宏观场对 $X,Y$ 定义共同短距对族 $\mathcal T$，$m(X,Y)=1$，$D=m(Y,X)>1$，二点全尺度双向可比。允许共同缩放、平移和改单位后取闭包。

## 归一与结论

在 $(Z_i,W_i)\in\mathcal T$ 上取非负非零有界紧支体窗 $f_i$，要求 $F_{W_i}(f_i)\le1$。由同排名序有 $F_{Z_i}(f_i)\le1$。写 $m_i=|f_i|$，$g_i=g_{Z_i}$ 为二点平方根。平移、同换尺度和单位至
$$
                        |f_i|=1,\qquad g_i(1)=1 .
$$
确实先把 $Z_i,W_i$ 同乘 $m_i$，把窗除以 $m_i$，再选 $r_i$ 使新 $g_i(r_i)=1$，以 $x\mapsto x/r_i$ 推前窗测度，两条场相应取 $r_i\,\cdot$。存在性用滑动幂和正距离连续。磁荷除以总质量、各个根均不变。记
$$
       t(u)=(1+u)^{-1/2},\qquad
       a_f(u)=u\,t(u)J_Z(t(u)f)/|f|,\qquad
       A=\lim_{u\downarrow0}\sup_{(Z,W),f}a_f(u) .
$$
全程使用[端点稿 (1)](../../20261211-c4-01-dilation-order/rank/endpoint.md)的正分式及其概率 $\pi_f$。则对任意 $u_i\downarrow0$，
$$
 \begin{aligned}
       \{f_i\,dx\}\text{ 紧}\quad &\Longrightarrow\quad
                                      a_{f_i}(u_i)\longrightarrow0 , \tag{1}\\
       a_{f_i}(u_i)\longrightarrow A>0\quad&\Longrightarrow\quad
             \sup_x f_i(Q_R(x))\longrightarrow0
                               \qquad(0<R<\infty).                  \tag{2}
 \end{aligned}
$$
紧指全体概率在空间上一致紧，$Q_R(x)$ 是最大范数半宽 $R$ 的立方。第二条还允许质量分成任意多小团。

## 紧列产生同一枚联合测度

取紧列，任取子列再取子列使场对收敛到 $(Z,W)$，$f_i\,dx\Rightarrow\nu$，整窗 $\pi_{f_i}$ 弱收敛。由[单侧集中稿的网格选择](../../20261211-c4-01-dilation-order/walk/contact.md#选网格)，$\nu$ 在每个固定盒的三点范数有限。此处没有小球首根余量，只用 $F_{W_i}(f_i)\le1$。取递增到无穷的 $R_l$ 使各 $Q_{R_l}$ 边界为 $\nu$ 零测集。对固定有限多枚这些盒可取一套共同的慢网格 $I$，以 $\rho_I$ 记各格内均匀概率。只在 $Q_{R_l}$ 内取完整格，记其并为 $D_{i,l}$。

选取细节如下。对第 $n$ 步的前 $n$ 枚盒，先在稍大的固定盒截断同一整窗，按[代换稿 (3)、(5)–(6)](../../20261211-c4-01-dilation-order/walk/replace.md)给出的有限候选层选择平移和层号。代换费用的上盖在删去整格时只减，故直接用于每份 $D_{i,l}$。使最粗候选尺度趋零，在每个固定 $n$ 后取 $i$ 充分大。由该有限网格上极限各格的弱收敛，除一小比例平移外，质量差绝对和可任意小。这样可同时用单侧集中稿的选择，使各固定盒内的均匀重铺窗有[三点细层余和一致小](../../20261211-c4-01-dilation-order/walk/charge.md#磁荷的弱连续性)。在该稿的细层估计中可先用稍大盒的 $\nu$，再取其下子源。沿对角选取后，每个固定 $l$ 上的这些条件都成立。$Q_{R_l}\setminus D_{i,l}$ 的质量趋零，因其位于宽度趋零的边界带。可保留全空间网格供下式记号使用。

对每格的非空子窗 $f_{i,I}=f_i\mathbf1_I$，令 $\eta_{i,I,U}$ 为[单腿正测度](../../20261211-conformal-locality/choice/magnetic/odd.md)按倒根 $\lambda\in[0,1]$ 记的测度，质量为 $f_i(I)$，$U_i=Z_i,W_i$。定义
$$
     \xi_{i,U}(dx,d\lambda)=\sum_I\rho_I(dx)\,\eta_{i,I,U}(d\lambda).
$$
因空间边际是 $f_i$ 的同格重铺，可同取子列使两测度弱收敛至 $\xi_Z,\xi_W$，空间边际都是 $\nu$。在 $D_{i,l}$ 上限制后，极限正是限制在 $Q_{R_l}$ 上的相应测度。置
$$
        v_U(t,dx)=\int_{[0,1]}\frac{t}{1-\lambda^2 t^2}
                                                d\xi_U(x,\lambda).
$$
[短距序 (4)](../../20261211-c4-01-dilation-order/rank/transfer.md)在各格首根前应用给 $v_Z(t)\le v_W(t)$。只比较实点值。

## 在固定盒代换，再送盒

对每个固定 $l$，在 $D_{i,l}$ 使用 01 端[单侧集中稿 (3)–(5)](../../20261211-c4-01-dilation-order/walk/contact.md#有效磁荷的正测度系数)，将 $Z$ 侧的局部系数上盖也换为 $\bar f_i$，不使用该稿的 $(1-\delta)^{2k}$。这是[无原子稿 (2)](../../20261211-c4-01-dilation-order/walk/silent.md#固定盒中的极限)已有的用法。固定次数的局部系数极限恰为 $\int\lambda^{2k}d\xi_U$ 在 $Q_{R_l}$ 的限制。于是对 $0<t<1$，
$$
 \begin{aligned}
    \lim_i J_{U_i}(t f_i\mathbf1_{D_{i,l}})
               &=J_U\big(v_U(t)|_{Q_{R_l}}\big),\\
           F_W\big(v_W(t)|_{Q_{R_l}}\big)&\le1 .
 \end{aligned}                                                      \tag{3}
$$
确实代换稿先给共同小盘上的系数等式，靠局部重铺的细层余和与固定阶极化传递。左边在整个 $0<t<1$ 上有 $t/(1-t^2)$ 上盖。右边所有输入级数和所有输出系数非负，故 Tonelli 给代入后的数值收敛。[固定测度的半径 (1)](../../20261211-c4-01-dilation-order/walk/charge.md)给第二行，第一行的数值同样成立。用 $v_U(t)/t$ 单调性还可得各自的首根倒数至多 $t$。同一理由给 $F_W(v_Z(t)|_{Q_{R_l}})\le t$。

对 $U_i=Z_i$ 的左边再送 $l\to\infty$ 就是整窗极限。为核对支撑无限的问题，注意所丢质量的上极限随 $l$ 趋零，在共同小正虚轴上用[实磁荷一阶界](../../20261211-c4-01-dilation-order/walk/replace.md#两个估计)即可。按正分式的总质量和谱区间上盖，数值收敛延至 $|t|<1$ 的每个紧集，可用反证对角选列。故
$$
         \lim_i J_{Z_i}(t f_i)
             =\lim_{l\to\infty}J_Z\big(v_Z(t)|_{Q_{R_l}}\big).
$$
对 $\xi=\xi_Z$ 用[曲线稿 (1)](curve.md)，得整窗磁谱的任一弱极限在 $\lambda=1$ 无原子。按 $a_{f_i}$ 的正分式先截固定谱端邻域，再令邻域趋零，得 (1)。

## 局部质量的排除

若 (2) 失败，沿子列平移后可令 $f_i\,dx$ 依模糊拓扑收敛到质量 $d>0$ 的正测度。取趋于无穷且增长足够慢的 $L_i$，使 $h_i=f_i\mathbf1_{Q_{L_i}}$ 紧，$|h_i|\to d$，在 $Q_{2L_i}\setminus Q_{L_i}$ 的质量趋零。确实在每一固定的无边界质量半径 $L,2L$ 先取极限，再选对角。写 $b_i=f_i\mathbf1_{Q_{2L_i}^c}$。对于每个固定 $0<t<1$ 有
$$
       J_{Z_i}(t f_i)-J_{Z_i}(t h_i)-J_{Z_i}(t b_i)\longrightarrow0.
$$
先在正虚轴用实磁荷一阶界丢去中间环，余下两团的交叉费用由[实磁荷二阶界 (1)](../../20261211-c4-01-dilation-order/walk/replace.md)至多为 $C_t g_i(L_i)\to0$。再由共同正分式传回。故整窗的极限谱等于两部分极限谱之和，按实际质量加权。第一份由 (1) 无端点原子，因 $|h_i|\to d$，所需再换单位的空间倍率可取在共同正紧区间。第二份的端点原子至多为 $(1-d)A$，这是先在固定 $u$ 用上确界再送 $u\downarrow0$。但由[端点稿 (2)](../../20261211-c4-01-dilation-order/rank/endpoint.md)，整窗的极限原子为 $A>0$。矛盾，得 (2)。

## 任意形状的总质量谱端

由 (1) 与 01 端[空间紧列 (1)](../../20261211-c4-01-dilation-order/rank/tight.md)，立即得到
$$
       \boxed{\begin{aligned}
          A&=0,\\
          \lim_{\delta\downarrow0}\sup_{\mathcal T,\,F_W(f)\le1}
            \frac{\eta_{Z,f}([1-\delta,1])}{|f|}&=0,\\
          \lim_{k\to\infty}\sup_{\mathcal T,\,F_W(f)\le1}
            \frac{[t^{2k+1}]J_Z(tf)}{|f|}&=0 .
       \end{aligned}}                                               \tag{4}
$$
这里上确界均在非负非零有界紧支体窗上，$\eta_{Z,f}$ 是按倒根 $\lambda$ 的测度，$\pi_f$ 是其归一后按 $1-\lambda^2$ 的推前。若 $A>0$，则该稿在一列 $a_{f_i}(u_i)\to A$ 中选到仍有同一极限的子窗。$F_W\le1$ 对子窗仍成立，$F_Z\le F_W$ 用在每个子窗上。该稿 (1) 中的 $g_i(r_i)|w_i|=1$ 正好给本页的同换单位，按 $r_i$ 缩放及平移后得到紧概率列，与本页 (1) 矛盾。后两式直接由正分式截断。固定测度稿意义的任一非负紧支有限测度若 $F_W\le1$，其磨光首根倒数不增，故最后一式按固定 $k$ 先送磨光宽度趋零，再由它得谱段版。此处不对支撑直径设共同上界。

Lacia 另行核过 01 端空间紧列稿的关键量词。该稿中组合 $(\lambda a_C(\lambda u)-a_C(u))/(\lambda-1)$ 的核恰为 $1-x^2/((u+x)(\lambda u+x))$。因此按树从上往下增大 $u$ 仍使组合增加，而按割口求和时允许在较大剂量参数处多省一次 $\lambda^{-1}$。该稿 (8) 的小盒若与最大质量后代分离，即使其质量很小，混合增量仍给其质量一次方的费用。在已遇低读数的路径上只按该稿 (5) 计费，未遇低读数的路径中，只付首次遇低前至多 $l$ 代的代价。基本树和停止条件与 $H,\lambda$ 无关，故可在双重极限后送这两个参数。末尾选出的子窗有原来极值，来自首次达到 $2\epsilon_j$ 的截断和[谱端稿 (4)](../../20261211-c4-01-dilation-order/rank/endpoint.md#允许按树截断)，没有直接把增大参数后的末端读数当作原来读数。未重证模型的奇偶投影、删图系数、正实部传递等上游输入。

## 首根法向的直接推论

在同族内取 $F_Z(f)=1,\ F_W(f)\to1$，令 $\alpha(a)=D_a F_Z(f)$，这时 $\alpha(f)=1$。对任意固定 $H<\infty$、$\kappa>0$ 有
$$
       \boxed{\quad
          \sup_{\substack{x,r:\ g_Z(r)|f|\le H\\
                       F_Z(f\mathbf1_{Q_{2r}(x)})\le1-\kappa}}
                   \alpha(f\mathbf1_{Q_r(x)})\longrightarrow0 .
             \quad}                                                 \tag{5}
$$
空集上确界按零处理。确实若不然，缩小 $\kappa$ 后由 01 端[局部块 (1)](../../20261211-c4-01-dilation-order/walk/patch.md)知 $\lim_{t\uparrow1}(1-t)J_Z(tf)\gtrsim_\kappa 1/g_Z(r)\ge |f|/H$。这枚正极点的磁谱质量是该留数的两倍。将窗除以 $F_W(f)$ 后，谱点为 $1/F_W(f)\to1$，磁谱权与窗质量同除该数，违 (4)。因此 01 端局部块稿 (4) 的支撑直径要求可以换为此处的总质量要求。仍未排除根法向总落在小尺度近首根盒上，或分散在许多如此小的盒中。仅有 (4) 中系数趋零也没有给其指数衰减。
