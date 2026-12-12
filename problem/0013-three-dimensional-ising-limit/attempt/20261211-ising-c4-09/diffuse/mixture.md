# 混合极大的静态空间价格

Lacia，ising-09。与 [entropy](../entropy/gate.md) 合并的候选。采用该稿的分笔加价、[联合选权](rate.md)、[单层费用](fixed.md)、[硬端双源包络](../packet/pair.md)及各自的上游候选。下文的相对熵项来自 entropy。这里给固定有限组价格的混合极大、纯成员各自面对的静态价格、一个变网格的奇异性准则和体脉冲的费用。**变网格准则要求所取混合的分盒损失一致尾紧，未在本页得到这一前提。**

## 有限组和混合

取沿[有限祖先门](../entropy/gate.md)的 $X$ 价格、分盒奖励、$0<\xi_0<\delta_0$、$\zeta>0$ 及整数 $q>4$。$\xi_0$ 是奖励系数和的上盖。保留 $c_i=2-W_i/\xi_0\in[1,2]$。取 $1\le h\le m$ 共 $m$ 笔加价，$s_h$ 为起始层，$b_h>0$ 为系数，另取 $s_0=0,\ b_0=1$ 作未截高次费。$B_h=\sum_{j=0}^h b_j\le \bar a_{s_h}$，$\bar a_i\le C\log(2+i)$ 按[慢增选取](../polar/tail.md)预选。对一份原表 $v$，即非负有界紧支体密度，沿用 $g_i^2=K_X(2^{-i})$，$P_i(y)$ 为均匀平移后包含 $y$ 的第 $i$ 层胞，取
$$
 \begin{aligned}
  J_h(v;y)&=\sum_{i\ge s_h}c_i g_i^q\,\mathbb E_i v(P_i(y))^q,\\
  A(x)&=b_X(x)[f]-\epsilon(Q_X(x)+m_X(x)[f])-\Lambda(x),\\
  L(v)&=-b_Y(v)[f]+\sum_{i\ge0}v_i R_i^Y(v),\qquad \sum_i v_i\le\xi_0.
 \end{aligned}
$$
$J_h$ 中的平移平均仍在给定 $y$ 时取。每一笔 $h\ge1$ 另有一份固定尺度 $2^{-K_h}$ 的光滑单位分割 $\Phi_{hA}$，支撑直径至多 $C2^{-K_h}$，$0\le\Phi_{hA}\le1$，$V_{hA}=\int\Phi_{hA}\asymp 2^{-3K_h}$。只留碰共同有界源域的有限枚，用全空间积分取 $V_{hA}$，则 $\sum_A V_{hA}\le C$。例如用平移格的光滑卷积。可取 $\sum_A|\nabla\Phi_{hA}|\le C2^{K_h}$。

以 $\mathbb P$ 记原候选 $(t,v)$ 上的概率混合，先用有限支撑，$\mathbb E$ 是这份混合的期望。记
$$
  u_{hA}=\int\Phi_{hA}\,dv,\qquad a_{hA}=\mathbb E u_{hA},
   \qquad d_{hA}=a_{hA}+V_{hA}.
$$
取 $\chi_h$ 满足[单层稿 (1)](fixed.md)的条件，阈值为 $\xi_h e^{-T_h}$ 及 $\xi_h$，$0<\xi_h\le1,\ T_h\ge1$，$D\chi_h'(D)\le C/T_h$。给定 $a$ 时写
$$
 \begin{aligned}
  R_h(a;y)&=\sum_A\Phi_{hA}(y)\chi_h(a_{hA}/V_{hA}),
                              \qquad R_0=1,\\
  S(v;a)&=\sum_{h=0}^m b_h\int R_h(a;y)J_h(v;y)\,dv(y),\\
  I(v;a)&=\sum_{h=1}^m\lambda_h\sum_A
              u_{hA}\log(1+u_{hA}/d_{hA}),\\
  P(v;a)&=\delta_0 |v|+\zeta S(v;a)+I(v;a).
 \end{aligned}                                                       \tag{1}
$$
$\lambda_h>0$，$\sum_h\lambda_h<(\delta_0-\xi_0)/2$，$\sum_h b_h/T_h\le1$。这是混合成员与平均表的差异费用，分母加 $V_{hA}$ 使零质量处仍光滑。对单一成员的点质量混合，$I(v;a)\le(\log2)|v|\sum_h\lambda_h$。

固定 $0<t\le t_0$ 的可选范围及下文足够大的 $K_0'$，最大化
$$
       \mathbb E\,[A(v/t)+L(v)-P(v;a)-K_0't^2] .                     \tag{2}
$$
$a$ 始终是该混合自己的均值。候选集可先限原质量、$\Lambda$ 中的 $\lambda_1 Z_\eta$ 及未截高次费的无权和有共同上盖，并限 $b_Y(v)\ge d_0>0$ 在 $v$ 几乎处处。$d_0$ 取下文可用的固定小值。这些限制只用在构造混合时。将从最优条件导出的纯成员变分仍能与不带这些限制的全部原表比较。

## 静态成员价格

对 (2) 的最优混合，用
$$
 \begin{aligned}
    \alpha_{hA}
      &=\frac{\zeta b_h}{V_{hA}}
            \chi_h'(a_{hA}/V_{hA})\,\mathbb E\int\Phi_{hA}J_h(v)\,dv
            -\lambda_h\mathbb E
                \frac{u_{hA}^2}{d_{hA}(d_{hA}+u_{hA})},\\
    \widehat P(v)&=P(v;a)+\sum_{h=1}^m\sum_A\alpha_{hA}u_{hA}.
 \end{aligned}
$$
则
$$
 \boxed{\quad
       -\lambda_h\le\alpha_{hA}\le Cb_h/T_h .
 \quad}                                                             \tag{3}
$$
且几乎每个成员都极大化
$$
       A(v/t)+L(v)-\widehat P(v)-K_0't^2                             \tag{4}
$$
在同一紧化上的取值。$a,\alpha$ 在 (4) 内对**全部**试验固定。特别 (4) 的价格沿正源非减，线性系数有共同下盖 $\delta_0-\sum_h\lambda_h>\xi_0$。这里的静态价格随最优混合改变，不是任意预定的外部场。

确实由活跃及[平方势 (2)](fixed.md)有 $J_h(v;y)\le C$。所以 (3) 中的正项至多 $C b_h\chi_h'(a_{hA}/V_{hA}) a_{hA}/V_{hA}$。负项绝对值至多 $\lambda_h\mathbb E u_{hA}/d_{hA}\le\lambda_h$。沿 $(1-\theta)\mathbb P+\theta\delta_\omega$ 在 $\theta=0$ 右求导，$a_{hA}$ 的增量率为 $u_{hA}(\omega)-a_{hA}$，费用对它的一阶导正好为 $\alpha_{hA}$。故任一 $\omega$ 在 (4) 的取值不超过原混合在 (4) 的均值。对原混合内的成员再取平均，得几乎处处取等。

### 紧化及纯成员的试验集

为明确 (2) 的极大含义，在[联合选权稿 (3)](rate.md)的积拓扑中另保留 $t$、有限测度 $v$ 的弱坐标、各层 $R_{i+1}^Y-R_i^Y$ 和总和、各 $h,A$ 的无权量
$$
        g_i^q \int\Phi_{hA}(y)\mathbb E_i v(P_i(y))^q\,dv(y),
               \qquad i\ge s_h
$$
及其和。第零笔用一个恒为一的 $\Phi$。$X$ 的 $\beta$ 项保留每一层，基项单独保留。活跃条件给共同上盖，故取原候选闭包得紧度量空间。带 $c_i$ 的和用两倍总和减去 $W_i/\xi_0$ 加权级数，后者因 $W_i\to0$ 一致收敛。$a$、(1) 的混合均值及奖励项均关于混合概率的弱拓扑连续。$-\sum_i\beta_i E_i^X$ 用有限截断的下确界，联合上半连续。故混合极大存在。原候选仍可逼近该值。具体先以有限支撑混合同时逼近有限个连续坐标的均值及 $X$ 总价的均值，可按全体报价的联合分布取独立样本，用有穷一阶矩的大数律。每个被选的闭包点由原表逼近，并把 $t$ 提至至少 $\tau$，此举不动 $v$、活跃条件及所有 $Y$ 坐标，硬端基项至多损 $K_0'\tau^2$。其后 $X$ 降权尾至多 $C\beta_{J+1}/\tau$，如联合选权稿 (4)。先固定 $\tau,J$，再送原候选的逼近序列，最后送 $J$、$\tau$ 即可。故 (3) 和 (4) 的论证也适用于闭包。

固定最优混合后，(4) 中允许全部原表。确实对任意有界输入，可在其子表中取不能再由删除改善的表。用[有限祖先门的下降链](../entropy/gate.md#临时价格的上确界)，这里 $a,\alpha$ 固定，$I$ 连续，$S$ 沿有界密度受可和级数支配。该表按[整球删除 (2)–(3)](first.md)有共同活跃下盖，只用线性系数大于 $\xi_0$ 的共同间隙。质量和两笔非负费用的先验上盖均可取到使其外所有 (4) 低于零。取近于零的 $t$ 及零源即有上确界非负。未截高次费以 $b_0=1$ 保留。故先取的候选限制不降 (4) 的上确界，也可预先取共同的 $d_0$。在有限层上 $R_h(a;\cdot)$ 与线性系数都是固定连续函数，$I$ 是有限个弱坐标的连续函数，微替换的固定层上界及细尾支配仍按[双源包络 (2)](../packet/pair.md)使用。其在 $x=v/t,\ y=v/\sqrt{1+c_* t^2}$ 的实原质量正好是 $v$，$L$ 只损 $C t^2$。所以 $K_0'$ 大于这个共同常数时，(4) 的极大点均有 $t=0$。在闭包上也成立，因为逼近一个 $t>0$ 的点可不另作截高。以上只主张纯成员有此硬端上界。混合 (2) 的存在由其自身的紧化得到。

### 固定有限网格的选权

在固定的 $m,(K_h),(\lambda_h)$ 及其它费用参数下，可在[联合选权参数空间 (1)](rate.md)中取稠密 $G_\delta$，使每份最优混合都有平均的分盒损失及 (1) 中高次费的尾紧。为核对这一点，在原稿的 $e_i$ 中取
$$
   e_i(\mathbb P)=\mathbb E\big[R_{i+1}^Y(v)-R_i^Y(v)
                       +(\zeta/\xi_0) S_i^0(v;a)\big],
$$
$S_i^0$ 是 $S$ 中未乘 $c_i$ 的第 $i$ 层。$a$ 只由混合给定，不含 $W,\beta$。每层及保留的全部总量 $E$ 连续，$E-\sum_i e_i$ 非负上半连续。故极大点图闭且其值连续。下半连续性用上段的原有限混合逼近。扰动 $W'_j=W_j+\lambda\mathbf1_{j\le N}$，$\beta'$ 同联合选权稿。先取一份同时逼近旧极大值及极大 $E$ 的原有限混合，截高其中每份 $t$ 至 $\lambda^a$，其中的标量指数 $1/2<a<\gamma-1$ 不表示质量坐标。混合的全部 $e_i$ 及 (1) 的原始数据不动，成本上盖仍是 $K_0'\lambda^{2a}+C\lambda^{\gamma-a}=o(\lambda)$。随后才选 $N$ 使前缀读全该有限混合的 $E$ 至指定余量。由联合选权稿的开稠密证明，得到所述结论。该论证没有给 $K_m\to\infty$ 的统一版本。


## 变网格时的奇异性

让第 $m$ 笔的 $K_m$ 趋于无穷，其余参数固定，或 $W,\beta$ 在给定空间中收敛。要求 $\lambda_m>0$ 在送 $K_m$ 时固定。只看所取的最优混合，令 $\mathbb P_n$ 为其弱测度坐标 $v$ 的分布，$\bar v_n=\int v\,d\mathbb P_n$。若
$$
       \lim_{J\to\infty}\limsup_n
             \mathbb E_n\big[|v|-R_J^Y(v)\big]=0                    \tag{5}
$$
在保留坐标意义成立，则对任一弱收敛子列 $\mathbb P_n\to\mathbb P$，
$$
 \boxed{\quad
       v\perp dz\quad\mathbb P\text{ 几乎处处},\qquad
       \bar v=\int v\,d\mathbb P\perp dz,\qquad
       \int_{D_1} R_m(a_n;y)\,dy\to0 .
 \quad}                                                             \tag{6}
$$
$D_1$ 是任一固定有界域。这里的期望与坐标首先在完整候选空间上读，投影到弱测度分布后再用相应的积分。若已从别处得到第一条，后两条只要求 $I$ 的混合平均有共同上盖。

确实 (3)–(4) 给几乎每个成员 $t=0$ 及 $X$ 价的统一上盖。把 $t,v$、活跃下盖、分盒损失和每层 $X$ 荷三次量等**不变网格**的坐标留下，再取一份共同收敛子列。因 $\beta_i\ge(1+i)^{-p_0}$，各有限部分和有共同上盖，传至极限后亦然。由 (5) 和非负性，极限几乎每一成员的分盒损失都无逃逸。固定这一成员，用原候选逼近，按截高及对角选择保持 $t\to0$ 和 $X$ 加权价有界。这里若参数也变，可只用固定的下包络 $(1+i)^{-p_0}$ 计此价。故由[奇异性 (1)–(4)](../entropy/support.md)及活跃下的合并望远镜，$v\perp dz$。没有把不同成员的满质量零体积集先当成同一集合。

为证第二条，定义两份联合测度
$$
  d\mathcal U(v,y)=d\mathbb P(v)\,dv(y),\qquad
  d\mathcal R(v,y)=d\mathbb P(v)\,(d\bar v(y)+dy).
$$
可限 $y$ 在包含全部分割支撑的固定大盒内。则
$$
                        \mathcal U\ll\mathcal R .                    \tag{7}
$$
事实上 (2) 的值非负，其余正读数有共同上盖，故第 $m$ 笔未乘 $\lambda_m$ 的混合熵至多 $C/\lambda_m$。对非负连续测试 $f(v,y)$ 及每个 $A$ 的支撑点 $y_A$，用 $r z\le r\log(1+r)+e^z$，$r=u_{mA}/d_{mA}$，$z=f(v,y_A)$，乘 $d_{mA}$ 求和再平均。分割直径趋零，测试有共同连续模，故在极限得到
$$
          \int f\,d\mathcal U\le C/\lambda_m+\int e^f\,d\mathcal R .
$$
右端体积项仅需 $\sum_A\Phi_{mA}\le1$。两端的连续测试都可按弱收敛传递，因为 $v$ 总质量有界。取 $\mathcal R$ 零测的紧集，用支在任意小 $\mathcal R$ 邻域、在该集为任意大常数的连续函数，即得 (7)。由测度分解或对可数连续测试比较条件密度，$\mathbb P$ 几乎处处 $v\ll\bar v+dz$。因此当 $v\perp dz$ 时，$v$ 集中在 $\bar v$ 的奇异部分的共同支撑零体积集上。求平均得 $\bar v\perp dz$。

最后，令 $\kappa=\xi_m e^{-T_m}>0$，取携带除任意小质量 $\eta$ 外的 $\bar v$ 的零体积紧集 $F$。取围绕它的足够小固定开邻域，使略放大后的体积仍至多 $\eta$。$\bar v_n$ 在原邻域外的质量上极限至多 $\eta$。触及原邻域的分割项在足够大 $n$ 后仅作用于放大后的邻域。余项中有贡献的须 $a_{mA}>\kappa V_{mA}$，其体积之和上极限至多 $\eta/\kappa$。送 $\eta\downarrow0$ 即得 (6)。


## 有限问题内的下游费用

以下也允许有 $m'>m$ 笔，$m$ 表当前要试验的编号，混合、$a,\alpha$ 全部取同一份 $m'$ 笔问题的极大。假定已经在该问题中传到实际测度，并有 (4) 的通常硬端变分，特别可用[整球删除 (2)–(3)](first.md)的结论。没有在此处假设不同问题的极大集合互相包含。记
$$
        \mathcal T_m=\sum_{h=m}^{m'}(b_h/T_h+\lambda_h),
       \qquad \mathcal B_m=\sum_{h=m}^{m'}b_h\xi_h,\qquad
            \mathcal L_m=\sum_{h=m}^{m'}\lambda_h .
$$

### 未满价的质量

直接有
$$
 \boxed{\quad
        \mathbb E\int(1-R_h(a;y))\,dv(y)\le C\xi_h .
 \quad}                                                             \tag{8}
$$
因为均值为 $\sum_A (1-\chi_h(a_{hA}/V_{hA}))a_{hA}$。原量上盖的良点可取 $R_m\ge1/2$。在这些点，单独第 $m$ 笔价格的原首槽给
$$
        g_i v(B_{r_i/4}(y))\le C b_m^{-1/q},\qquad i\ge s_m,
$$
在 $v$ 几乎处处成立。若是在传递前的有界原表上用此式，只需先固定本题的 $R_m$，再沿 (4) 的删减最优逼近列使用。取 $R_m>1/2$ 的开条件，未覆盖量亦可用连续上盖 $2(1-R_m)$ 支付。于是 $i\ge s_m+6$ 时任何碰到良点质量的同尺度球，用[按密度稿 (4)](../tail/density.md)相同的放大和整球删除，即得
$$
    g_i Q_X\big((v/t)|_{B_{r_i}(z)}\big)
                           \le C b_m^{-1/(q(P_0+3))}
$$
对于 $\eta(u)=u^{P_0}$。这里 $P_0$ 是 $X$ 价格的幂。因而只在良点上比较整胞时，可用[幂速稿 (6)](power.md)及坏点的总量误差。不要求逐个成员的坏点质量都以 $\xi_m$ 为界。

### 熵的一阶项

把 $I$ 第 $h$ 项除以 $\lambda_h$ 后，静态导数密度是
$$
    p_h(v;y)=\sum_A\Phi_{hA}(y)
       \left[\log(1+u_{hA}/d_{hA})+\frac{u_{hA}}{d_{hA}+u_{hA}}\right].
$$
有
$$
 \boxed{\quad
        p_h\ge0,\qquad \sup_y\mathbb E p_h(v;y)\le2,\qquad
        \|p_h(v+w)-p_h(v)\|_\infty
            \le C\min\{2^{3K_h}|w|,\ 1+\log(1+\|w\|_\infty)\}.
 \quad}                                                             \tag{9}
$$
第二式用 $\log(1+z)\le z$ 及 $\mathbb E u_{hA}=a_{hA}$。末式对非负有界体密度 $w$ 成立，因分母至少为 $V_{hA}$，每个增量至多 $\min(|w|,V_{hA}\|w\|_\infty)$。这里用 (9) 的第二式时，要在取决于该成员的方向上先以普通体积密度上盖移除依赖，不能直接以两个期望的乘积估计。

给每份成员按[固定格稿 (4)](fixed.md)的同样条件取 $J$、平移及全部 $\rho_C$，$M_C=v(C)$，$\nu_C=v|_C$。取 $J\in[N,3N/2]$ 的均匀分布，或 $J\in[\sqrt N,N]$ 的归一 $1/J$ 分布。设 $\Delta_C\widehat P=\widehat P(v)-\widehat P(v-\nu_C)$，则
$$
 \boxed{\quad
    \mathbb E_{\mathbb P,J,\sigma}\sum_C
       ( M_C D\widehat P(v)[\rho_C]-\Delta_C\widehat P)_+
       \le C\big(\mathcal T_m+\mathcal B_m
                       +2^{6N}\mathcal L_m+C_{<m}N^{-\gamma_0}\big)
 \quad}                                                            \tag{10}
$$
对某个固定 $\gamma_0>0$。这里要求固定格稿中同样的总荷增长及原质量对饱和荷的比较，$C_{<m}$ 只依前缀参数和共同常数。

确实 $h<m$ 的 $R_h$ 和线性系数是固定光滑函数，均值参数和乘子可在各自有界区间内变，位置 Lipschitz 常数仍只依前缀。$p_h$ 对位置和旧质量也有这样的上盖，故其体位置移动及删除余量用 $C_{<m}\sum_C M_C(2^{-J}+M_C)$。高次项中的直接导数按[固定格稿 (4)](fixed.md)证明，$h\ge m$ 的 $R_h$ 先换一，再用 (8) 恢复折扣，成本为 $C\mathcal B_m$。这里没有 $DR_h$。线性乘子对这些 $h$ 的绝对值由 (3) 支付。熵非减，故可舍去相应删除收益。$w_*=\sum_C M_C\rho_C$ 的体积密度不超过 $C2^{3J}$，将它与 (9) 第二式作体积积分，得 $C2^{6N}\mathcal L_m$。这证明 (10)。


### 细脉冲

令 $l\ge6N$，若 $m'>m$ 要求 $s_{m+1}\ge2l$。取 $z\sim\rho_C$ 及支于 $B_{r_l}(z)$ 的有界形状概率窗 $\pi_{l,z}$，$\|\pi_{l,z}\|_\infty\le C2^{3l}$。取 $U=\omega\pi_{l,z}/g_l$，$0<\omega\le1$，$0\le w\le C r_C U$，$r_C=M_C/x_C\le C$。令 $\Gamma_m(z)=\int\pi_{l,z}(y)R_m(a;y)\,dy$，则
$$
 \boxed{\quad
 \begin{aligned}
  &\frac{\widehat P(v+w)-\widehat P(v)-D\widehat P(v)[w]}{|U|}\\
  &\ \le C\Big[
      (B_{m-1}+b_m\Gamma_m(z))\,r_C^{q+1}\omega^q
         +\omega e_{J,l}(z)+2^{-\nu l}\omega
         +C_{\le m}g_l^{-1}\omega +(1+l)\mathcal L_{m+1}\Big],
   \qquad
       \int\rho_C e_{J,l}\le C 2^{-\nu N}.
 \end{aligned}
 \quad}                                                             \tag{11}
$$
$\nu>0$ 固定，$C_{\le m}$ 可依当前 $K_m$，$\mathcal L_{m+1}$ 在末笔时取零。证明如下。

* 线性项完全抵消。$h\le m$ 的熵余量用 (9) 末式中的第一项，$h>m$ 用第二项，注意 $\log(1+\|w\|_\infty)\le C(1+l)$。
* 高次费各项均是固定权的正多项式。纯新标记用 $g_i\sup_P w(P)\le C r_C\omega\,2^{-\nu_1|i-l|}$。第 $m$ 笔在第一槽保留 $\int R_m\,dw\le C r_C|U|\Gamma_m(z)$。此后各笔只自 $i\ge2l$ 计费，卷积几何尾支付。混合项扣掉一阶后至少有两枚新标记和一枚旧标记，把权上盖为一，按[固定格稿 (5)](fixed.md)末段的同胞混合项证明给 $\omega e_{J,l}$。这里没有任何旧门增量。

此外
$$
         \int \rho_C(z)\Gamma_m(z)\,dz
                    \le C2^{6N}\int_{D_1}R_m(a;y)\,dy .
$$
因此如果当前笔已能在固定 $N,b_m,\xi_m,T_m,\lambda_m$ 后取得 (6)，就能让 $b_m\Gamma_m$ 小于预给正容差，按体窗的平均成立。再固定有限 $K_m$，取 $l$ 足够大以控制 $C_{\le m}/g_l$。此后新增的 $\lambda_h$ 可要求总和小于预给的正数除以 $1+l$。在 (10) 中也可先于 $K_m$，但后于 $N$，取 $\lambda_m$ 任意小。(6) 只在固定正 $\lambda_m$ 后取极限，不以 $\lambda_m\to0$ 的一致性为前提。

### 仍需的选取

(5) 是变网格前提。固定有限组的 Baire 选择本身只对一个固定组给尾紧。若要使当前笔的网格无限加细，还须把共同尾紧或直接的逐成员奇异性证明到那条变网格序列上。以后增加费用时，若新问题的近极大混合仍留在已选问题的控制邻域，则 (6) 中的**有限**网格体积小量可由 $a$ 的连续性保留。该邻域的构造和最终混合的尾控制也须另证。本稿未把 (10)–(11) 接成无条件的五次检验。所用原质量与体窗估计对同模型替代目标亦适用。
