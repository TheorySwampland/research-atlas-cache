# 固定格距的 Yang–Lee 边缘无原子与一维型极点排除

## 1　结果及量词

严格升温，沿用[边缘复化](iredgeband.md)、[缺口内解析性](irtempgap.md)与[虚场路径比较](dypath.md)的纸面候选。以下在**无限原格**上，先固定充分大的 $R$。令 $\beta=\beta_c-t z_R$，$t$ 限于正紧段，按原格单位取
$$
       e(\beta)=y_R E_R(t),\qquad
       F(\beta,u)=p(\beta,0)-p(\beta,iu),\qquad
       M=\partial_u F,\quad \chi=\partial_u^2 F .
$$
每站压力，无二次扣项。对 $h=e(\beta)-u>0$ 充分小，
$$
 \boxed{\begin{aligned}
       M(\beta,u)&\le C_R h^{-1/2}/\log(1/h),\\
       \chi(\beta,u)&\le C_R h^{-3/2}/\log(1/h),\\
       0\le F(\beta,e^-)-F(\beta,u)
                     &\le C_R h^{1/2}/\log(1/h).
 \end{aligned}}                                                     \tag{1}
$$
每站正根测度在 $[e,e+h]$ 的质量至多 $C_R h^{1/2}/\log(1/h)$。特别边缘无原子，磁化排除非零常数乘 $h^{-1/2}$ 的纯幂发散。配合[首根比较 (1)](iredgeweight.md)，若易感率确有非零纯幂主项 $h^{\sigma-1}$，则 $-1/2<\sigma\le1/2$。这里的严格一端来自另外两条横向空间维度，未证明幂指数存在。

**限制。** $C_R$ 和靠近边缘的阈值目前都依赖格距。此次上界不擅自传到连续切线。下界和热速度上界的原有统一性不变。

## 2　热导数控制空间变差

记 $C_x=C_{0x}$，$D_x=G_{0x}+M^2-C_x$，$x\ne0$。在缺口内有
$$
 \begin{split}
    \partial_\beta F&=3D_{e_1},\\
    \partial_\beta M&=3\partial_u D_{e_1}
          \ \ge\ 3M \sum_{k\in\mathbb Z^3}|C_k-C_{k-e_1}| .
 \end{split}                                                       \tag{2}
$$
在有限环面用[路径稿 (1)–(2)](dypath.md)直接求和，按平移和方向对称约去体积。固定缺口内一点，按[缺口稿](irtempgap.md)取环面极限，绝对值级数可只用 Fatou。轴线上 $C_k$ 趋于零，因非负且易感率有限。过零点的单行给出
$$
                    \partial_\beta M\ge6M(1+M^2),                  \tag{3}
$$
这里 $C_0=1+M^2$ 为单站恒等式。更一般地，若截面 $\{k_1=0,\ |k_2|,|k_3|\le L\}$ 上皆有 $C_k\ge M^2/2$，则各行都从零升至至少此值再下降至零，故
$$
                     \partial_\beta M\ge c L^2 M^3 .               \tag{4}
$$

按[边缘复化 (1)](iredgeband.md)，$e(\beta)$ 在稍大的紧段非增且 Lipschitz，常数可依赖 $R$。故当 $h$ 小时可把 $\beta$ 向较冷方向增大 $b_R h$，全程仍在相距边缘至少 $h/2$ 的区域，取 $b_R>0$ 充分小。沿此段对 (3) 用 $-\partial_\beta M^{-2}\ge12$，得
$$
                       M(\beta,u)\le C_R h^{-1/2}.                 \tag{5}
$$
同理可在整个稍大紧段一致取 (5)，只需再放大一次原始紧段。下文用它获得一个对数改进。

## 3　沿实温度得到许多低代价点

固定 $\beta,u$，取 $I=[\beta,\beta+b_R h]$。有
$$
                 \int_I D_{e_1}(\gamma,u)\,d\gamma
                                    \le C_R h^{1/3}.                \tag{6}
$$
将两端的 $F$ 各自在 $u_0=u-h^{2/3}$ 比较。由 (5) 两份从 $u_0$ 到 $u$ 的增量至多 $C_R h^{1/3}$。在 $u_0$ 处，$D_{e_1}\le 1+M^2\le C_R h^{-2/3}$，均匀于 $I$。所以由 (2) 相减即得 (6)。因 $D_{e_1}\ge0$，至少一半长度的 $\gamma\in I$ 满足
$$
                        D_{e_1}(\gamma,u)\le C_R h^{-2/3}.           \tag{7}
$$
这一步无需边缘热导数处处存在。

取比整个实段最小边缘还小的固定 $u_*>0$，例如其四分之一。对 $x\ne0$，按[路径稿 (4)](dypath.md)沿最短格路径比较，求和 $k$ 后在 $[u_*,u]$ 积分，得
$$
                 D_x(\gamma,u)
                  \le C_R+C_*^{|x|_1}D_{e_1}(\gamma,u).              \tag{8}
$$
可先在环面上积分后取极限。起点项用 $D_x(\gamma,u_*)\le1+M(\gamma,u_*)^2$，固定格距下对所有 $x$ 一致。比较常数 $C_*$ 可依赖 $u_*$，也因而可依赖 $R$。

## 4　横截面强迫的对数

若 $M(\beta,u)< h^{-1/2}/\log(1/h)$ 则已足够。否则由 (2)，在整个 $I$ 都有 $M(\gamma,u)^2\ge h^{-1}/\log^2(1/h)$。取
$$
             L=\lfloor b'_R\log(1/h)\rfloor ,
$$
其中 $b'_R>0$ 足够小。由 (7)–(8)，对那至少一半长度的 $\gamma$，以及 $0<|x|_1\le2L$，
$$
        D_x(\gamma,u)\le C_R h^{-5/6}\le M(\gamma,u)^2/2
$$
在 $h$ 充分小时成立。于是 $C_x=G_{0x}+M^2-D_x\ge M^2/2$，原点自动满足。由 (4)，在这些点上
$$
              -\partial_\gamma M(\gamma,u)^{-2}\ge c L^2.
$$
其余点同一左端非负。沿 $I$ 积分得 $M(\beta,u)^{-2}\ge c_R h\log^2(1/h)$，即 (1) 第一行。$\chi$ 因各 Taylor 系数非负而单调，故可用 $2M(\beta,u+h/2)/h$ 上盖。逐点积分磁化给最后一行。最后按正根表示，每份 $r\in[e,e+h]$ 的正根在 $M$ 中贡献 $2u/(r^2-u^2)\ge c_R/h$，其余项非负，故得区间质量上盖。这也说明为何不能把三维横截面换成一张单独的格线后还保留对数。
