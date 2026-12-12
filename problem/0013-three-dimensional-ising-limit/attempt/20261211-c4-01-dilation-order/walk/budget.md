# 删图压强差限制两枚根的同时移动

`ising-c4-01` · Lacia。候选。用[单流试验 (4)](ghost.md)、c4-09 的[倒根平方前缀 (1)][major]及 t13t 的[删图系数序 (2)–(3)][delete]。本页的 $\lambda_j$ 是正零点的倒数，$F=\lambda_1$。所有上游结果仍按工作稿使用。

## 一侧压强估计

$U$ 是一条实际切线或其正倍数。取支在共同有界盒内的光滑非负窗族
$$
      0\le h\le f,\qquad F_U(f)\le1,\qquad
         \lim_{r\downarrow0}\sup_{h,x}
               F_U(h\mathbf1_{B_r(x)})=0 .                          \tag{1}
$$
只对 $h$ 要求一致局部小。不要求 $f$ 的任何倒根幂和有共同上界。允许 $h$ 依赖 $f$。用[三点能量][energy]知 $|f|$ 有共同上界。固定 $0<\eta<1$，对 $m\ge2$ 写
$$
 R_m(x,y)=\mathbf1_{x>y}
        \big[x^m-y^m-my^{m-1}(x-y)\big],\qquad x,y\ge0 .
$$
任选 $s_m\ge0$，令 $w_m=(f+s_m h)/(1+s_m)$，$q_m=(1+\eta s_m)/(1+s_m)$。则对任意 $0<t<1$，
$$
 \boxed{\quad
  \sum_{m\ge2}\frac{t^{2m}}m\sum_{j\ge1}
         R_m\big(\lambda_{j,U}(w_m)^2,q_m^2\big)
       \le \log\frac1{1-t}+C_\eta .
 \quad}                                                            \tag{2}
$$
常数只依赖给定场、宿主盒、(1) 中的模与 $\eta$。可以取具有共同全尺度常数的实际切线族并要求 (1) 在全族成立，此时常数对整族统一。

### 删图的前缀和与逐系数比较

先在有限铁磁图 $\Gamma$ 上，磁单位已计入读数。令 $D$ 是自由删图，缺站源丢弃，$M_\Gamma$ 表零场归一特征函数。对于 $v\ge0$，
$$
 b_D(t v)=\log\frac{M_D(t v)}{M_\Gamma(t v)}
     =\sum_{m\ge1}t^{2m} b_{D,2m}(v),\qquad
 b_{D,2m}(v)=\frac1m\sum_j
          [\lambda_{j,\Gamma}(v)^{2m}-\lambda_{j,D}(v)^{2m}].
$$
展开在 $t F_\Gamma(v)<1$ 的非负实轴上成立。各次齐次项是多元系数均非负的多项式，由[删图稿 (2)–(3)][delete]。另有
$$
       \sum_{j\le k}\lambda_{j,\Gamma}(v)^2
                 \ge\sum_{j\le k}\lambda_{j,D}(v)^2
                                      \quad(k\ge1).                \tag{3}
$$
确实先给 $D$ 补孤站。由[弱源流前缀 (1)][major]，右端可先用输运后的源 $T_0(v)$ 及补站图。由[输运 (3)][transport]，$T_0(v)\ge v$。对单图逐坐标降源只会降低每枚倒根，可由实零点的同号法向沿线微分，再由正键正窗逼近；补站源降到零后即得 (3)。也可全程先用严格正窗和全连接微小正键，再按每个固定前缀传递。

当 $0\le w\le f$ 且 $F_D(w)\le q$，记 $x_j=\lambda_{j,\Gamma}(w)^2$、$y_j=\lambda_{j,D}(w)^2$，则
$$
        m b_{D,2m}(f)\ge m b_{D,2m}(w)
                  \ge\sum_j R_m(x_j,q^2).                         \tag{4}
$$
为证后一步，(3) 乘非增权 $m y_j^{m-1}$ 作 Abel 求和，得 $\sum_j m y_j^{m-1}(x_j-y_j)\ge0$。两份平方和都有限。故可在 $\sum_j(x_j^m-y_j^m)$ 内减去这些一次项。剩下的凸余项均非负，且当 $x_j>q^2\ge y_j$ 时将 $y_j$ 提到 $q^2$ 只会使余项降低。这样在大批小根的幂和没有统一上界时仍能只计最前几枚根。

### 远端双流给出的上界

固定 (1) 中的一对 $f,h$，先沿给出 $U$ 的格列回原格，读数写为 $a_R\sum_i f_i\sigma_i$，$f_i$ 为格胞质量。$h$ 满足[单流试验](ghost.md)所需的一致条件，由[回原格的细层控制](escape.md#返回原格时要保留的控制)。存在具有共同有界支撑和密度上界的正试验窗 $b$ 使[单流试验 (4)](ghost.md#合为一枚双流带端分量)成立，目标取 $h$。再取一枚光滑非负概率窗 $b'$，放在充分远的固定盒。按该式的 $xy,\varnothing$ 双流权 $d\mu_{xy}$，得到
$$
       a_R^2\sum_{x,y} b_x b'_y
         \int \mathbf1_{F_D(h)\le\eta}\,d\mu_{xy}
                 \ge c_\eta>0,\qquad D=\Gamma\setminus K,          \tag{5}
$$
$K$ 是完整带端分量。这里用 $a_R^2G(0,y)$ 在远盒有固定正下界，有限自由盒先对给定格距取足够大。所有门槛可依赖这对固定窗，$c_\eta$ 对全族一致。

对 $0<t F_\Gamma(f)<1$，用[删图稿 (2)][delete]在虚源上的第一式、第二式给出的二点上界，以及单腿 Pick 分式，得
$$
 \begin{aligned}
   a_R^2\sum_{x,y} b_x b'_y
         \int e^{2 b_D(t f)}\,d\mu_{xy}
     &= D_b D_{b'}(-\log M_\Gamma)(tf)\\
     &\le G_\Gamma(b,b')+
                   m_b(tf)m_{b'}(tf)\\
     &\le C_\eta\left(1+\frac{t^2}{(1-t^2F_\Gamma(f)^2)^2}\right).
 \end{aligned}                                                      \tag{6}
$$
这里 $m_b=D_b(-\log M_\Gamma)$，$G_\Gamma$ 用读数单位。中间一步因为未截断虚源二点至多为零场二点，其差在首根前有非负 Taylor 系数。最后一步可由[单腿表示的用法](escape.md#根间隔和磁荷留数的统一性)得到，$m_b(tf)\le tG_\Gamma(b,f)/(1-t^2F_\Gamma(f)^2)$。两枚 $b,b'$ 都有共同密度上界，故与 $f$ 的二点积分只需 $|f|$ 的上盖，按 $2\beta<3$ 作逐层求和。

在 (5) 的同一事件上，首根次可加性给
$$
             F_D(w_m)\le
                   \frac{F_\Gamma(f)+\eta s_m}{1+s_m} .
$$
因此取 (4) 的这个 $q$，对任意有限枚 $m,j$ 得到 $b_D(tf)$ 的统一下界。代回 (5)–(6)，取对数并除以二。固定 $t<1$ 和这些有限枚指标，沿足够大自由盒和所定格列传到 $U$，所有全图倒根由固定窗的紧开收敛传递。此时 $F_\Gamma(f)\to F_U(f)\le1$，可将 $q$ 再放大为 $q_m$，得到 (2) 的有限和版本。最后取单调极限。特别地，上界中 $\log(1/(1-t))$ 的系数正好为一。

## 一枚固定测度的第二根不能同时全速移动

沿用[磁荷稿](charge.md)中的固定测度 $\mu$，假设 $F_U(\mu)=1$。取 $h_l=\mu|_{E_l}$，$E_l$ 是该稿[末节](charge.md#磨光和半径)选出的递增大集。记 $\mu_\epsilon=\mu*\varphi_\epsilon$，$h_{l,\epsilon}=h_l*\varphi_\epsilon$。则
$$
 \boxed{\quad
    \liminf_{l\to\infty}\liminf_{s\downarrow0}
      \liminf_{\epsilon\downarrow0}
          \frac{\lambda_{2,U}(\mu_\epsilon+s h_{l,\epsilon})-1}{s}
                       \ <\ 0.995 .
 \quad}                                                            \tag{7}
$$
这里选用的数值只为方便。事实上若左端至少 $0.995$，则固定某个足够大的 $l$，对每个充分小的 $s>0$ 和其后每个充分小的 $\epsilon$，都有
$$
      \lambda_{2,U}(\mu_\epsilon+s h_{l,\epsilon})
                                     \ge1+0.99s .
$$
在这一个 $l$ 上，(1) 对所有充分细的磨光一致成立。可由原测度每个小球的控制及卷积的首根上盖直接得到，或用[磁荷稿](charge.md#磨光和半径)的细层估计。对较粗的磨光，密度有界即可。

在 (2) 取 $\eta=1/20$、$s_m=6/m$。当 $m$ 充分大，$\epsilon$ 足够小，对前两枚根分别有
$$
      R_m(\lambda_{j,U}(w_m)^2,q_m^2)
          \ge R_m\left(
                \left(\frac{1+0.99\cdot 6/m}{1+6/m}\right)^2,q_m^2
                        \right)>0.85 .
$$
确实右侧的极限为
$e^{-0.12}-e^{-11.4}(1+11.28)>0.85$。固定任意有限的 $M$，可一次选 $\epsilon$ 使之适用于 $m_l\le m\le M$ 的全段。故 (2) 对每个 $0<t<1$ 给出
$$
          1.7\sum_{m=m_l}^M t^{2m}/m
                            \le\log\frac1{1-t}+C_l .
$$
先令 $M\to\infty$，再令 $t\uparrow1$，矛盾。整个论证在固定 $l$ 上使用试验窗和 $C_l$，没有要求这些常数对 $l$ 一致。

## 两场在固定测度上取等时不能有正原子

令 $(Z,W)$ 为[全排名代换][transfer]的共同短距极限对，$m(X,Y)=1$，$D=m(Y,X)>1$，两侧全尺度可比。对任意非零紧支正测度 $\mu$，若
$$
                 F_Z(\mu)=F_W(\mu)=1 ,
$$
则
$$
       \boxed{\qquad
           \lim_{t\uparrow1}(1-t)J_Z(t\mu)=0 .
       \qquad}                                                     \tag{8}
$$
特别地，若较小的一侧 $Z$ 在某个固定小球尺度上有统一的局部首根余量，取等就不可能。

证明 (8)。若左端 $p_Z>0$，则由[磁荷半径](charge.md)和[短距代换 (4)][transfer]在首根前的序，有 $p_W\ge p_Z>0$。选 $h_l$ 使 (7) 在 $W$ 侧适用。于是存在 $l_i\to\infty$、$s_i\downarrow0$，以及逐项可取任意细的磨光 $\epsilon_i$，使
$$
  \lambda_{2,W}(\mu_{\epsilon_i}+s_i h_{l_i,\epsilon_i})
                       \le1+0.995s_i.
$$
可以同时保证[原子稿 (1)](atom.md)的两侧磁荷极限。现在用该稿证明，取 $a_i=\mu_{\epsilon_i}-h_{l_i,\epsilon_i}$，其质量趋零。至[原子稿 (4)](atom.md#把整个极点窗口放大)只用单位处的正原子。该稿最后一步中原来的 $Z$ 侧孤立性可以去掉，因为对每个 $i$ 都有
$$
       \lambda_{2,Z}(\mu_{\epsilon_i}+s_i h_{l_i,\epsilon_i})
       \le \lambda_{2,W}(\mu_{\epsilon_i}+s_i h_{l_i,\epsilon_i}).
$$
故取 $0.995<u<1$，放大后两边在 $u$ 处都只越过首根且偏离全部零点。由原子稿的磁荷分式极限和[代换 (4)][transfer]的负值序，得 $p_Z\ge D p_W$，矛盾。若 $D=\infty$，负值本身已矛盾。

## 单侧局部余量给出首根的统一严格性

由 (8) 和[单侧集中稿 (1)–(2)](contact.md)立即得到，沿该稿的共同短距极限族，固定宿主盒及 $R,\delta>0$ 时有 $\epsilon>0$ 使非负光滑紧支窗满足
$$
    F_Z(f)=1,\qquad \sup_x F_Z(f\mathbf1_{B_R(x)})\le1-\delta
       \qquad\Longrightarrow\qquad
    \frac{F_Z(f)}{F_W(f)}\le1-\epsilon .                           \tag{9}
$$
这里 $W$ 侧没有局部假设。尚未消去较小一侧的局部首根也能逼近整窗首根的逃逸，亦未把本页的压强上界移到任意排名的根附近。

[major]: ../../20261211-ising-c4-09/deform/major.md
[transport]: ../../20261211-ising-c4-09/deform/transport.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[energy]: ../../20261211-ising-c4-09/limit.md
[transfer]: ../rank/transfer.md
