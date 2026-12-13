# 任意空间分布的有源格可另选方向，消去最小尺度上的全部势

Lacia，ising-max-09。候选。接[奇异位置 (2)、(8)](singular.md)（cc334a42）、[原格方向 (1)–(4)](active.md)（33b250bf）、[截顶删量 (1)–(2)](capped.md)（729e0733）、[中央法向的连续比](levy.md)（688a480d）、04 [局部增量 (1)–(4)](../../20261211-scale-information/contact/load.md)和[方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）、[全点权 (1)](../../20261211-scale-information/contact/equal.md)（29089b80）、[全部内荷 (1)](../../20261211-scale-information/contact/host.md)（899dec65）。局部构造采用 04 [单点的方向 (1)–(4)](../../20261211-scale-information/contact/proxy.md)（d5ec02f6）。本页不假设有源位置极限为原子。

## 结论

在奇异位置稿最后一节的大损失情形取 $v_U=f_U|_P$，$U=W,Z$。给定中央有源格方向 $a_U=t f_U|_B$，两场同一个 $B$，支在 $Q_{1/16}$ 内，允许作保持其逐点势上盖的进一步整格限制。写
$$
  H_U(i)=D_iJ_U(v_U),\qquad
          \mu_{U,c}(di)=H_U(i)\,dc_U(i),\qquad
                      \mu_{U,a}\Rightarrow\nu_U .
$$
此处 $c_Z=c_W/\rho$，固定单侧时下标可省。$|\nu_U|\asymp1$，两者的比为有正上下界的连续函数，见下节。取 $\tau_s(i)=\min(1,g_s J(v|_{Q_s(i)}))$、$\ell_s(i)=g_s\sup_{Q_s(i)}1/H$，
$$
  u_s(i;c)=\ell_s(i)\mu_c(Q_s(i)),\qquad
  V_r(c)=\sup_i\sum_{s\le r}^{\rm dyad}
                           [\tau_s(i)u_s(i;c)+u_s(i;c)^2].
$$
$\ell$ 不带下标时仍指原格宽度。二幂档可多取固定倍，按局部增量 (1) 及包含比较即可。

任给 $\epsilon>0$，可在进一步子列选同一紧集 $K$ 及同一份非负整格方向 $b=b_W,\ b_Z=b/\rho$，使
$$
  \boxed{\begin{aligned}
       &\nu_U(K^c)<\epsilon,\qquad
             0\le b_U\le o(1)v_U,\qquad\mu_{U,b}\Rightarrow\nu_U|_K,\\
       &\operatorname{supp}b\subset\{i:\operatorname{dist}(i,K)=o(1)\},\\
       &V_\infty(b_U)\lesssim1,\qquad
                    \lim_{r\downarrow0}\limsup_n V_r(b_U)=0 .
   \end{aligned}}                                                   \tag{1}
$$
尾量对**空间全部中心**一致。$K$ 可取为有限枚指定的正质量原子与不含任何原子的紧子集的不交并，允许多保留有限枚原子。只要求保留足够质量。构造也可只保留这两类中的一类。$b$ 的剂量一般不受 $t v_W$ 上盖。这里保留的是宏观一阶位置极限，未断言原 $a$ 的二阶响应也随之保持。

## 选择位置与半径

按中央法向的连续比，在 $Q_{1/8}$ 内
$$
     \alpha_U(i)=\mathfrak m\,c_{U,n}(i)H_U(i),\qquad
          c_{U,n}\to c_U\ \text{一致},\qquad 0<c\le c_U\le C ,
$$
其中 $\alpha_U=D_\cdot F_U(f_U)$，$\mathfrak m$ 两场共用，极限连续。由[真格条件 (1)](grid.md)（ce6d9a5b），同格方向的 $\alpha_U\,dc_U^{\rm dir}$ 推到格标签后两场相同，这里上标表示方向以免与上式的函数混淆。故 $\nu_Z=(c_W/c_Z)\nu_W$。同一推论适用于下面的 $b$，只须先给大侧的质量上盖，且方向只落在有源格。奇异位置稿给 $\nu_W$ 由其平方势发散集承载。

用一张通常的半开二进网，$C_j(y)$ 为含 $y$ 的边长 $s=2^{-j}$ 的胞，中心为 $o_C$。下文只用小于固定常数的档。在进一步子列取每个所用胞的下列极限，大侧读数：
$$
 \begin{aligned}
  T_C&=\lim_n\min(1,g_s J(v_W|_{Q_{4s}(o_C)})),\\
  E_C&=\lim_n g_s\sup_{Q_{1024s}(o_C)}1/H_W,\qquad
  U_C=E_C\,\nu_W(Q_{1024s}^{\,\circ}(o_C)).
 \end{aligned}
$$
$g_s$ 在取极限前读本行。对 $\nu_W$ 几乎所有 $y$，
$$
     \sum_{C=C_j(y)}T_C^2=\infty,\qquad
               \sum_{C=C_j(y)}(T_C U_C+U_C^2)\lesssim1 .          \tag{2}
$$
第一项因为任何相邻网中同档含 $y$ 的胞都在 $Q_{4s}(o_C)$ 内。小侧的发散也能传到大侧，由全部内荷 (1) 及向上移固定档。第二项只用原格方向的逐点势，取一个覆盖 $Q_{1024s}(o_C)$ 的固定倍球，以 $y$ 为心。开球质量用弱收敛下极限，先看有限档再求和。$E_C$ 用扩大盒上确界，始终可从这一较大档上盖。此处与以下各节在不同固定倍球之间只使用向上移动后的上盖。

对任一 $y$ 满足 (2)，任意小 $\theta>0$，有任意小的档使
$$
                       T_C>0,\qquad U_C\le \theta T_C.             \tag{3}
$$
否则第二项中第一份和已发散。只保留满足 (2) 的点，且使第二项的尾在这些点一致趋零。对非原子部分用 Egorov 及内正则性取得这样的紧集，原子部分另取有限多个，二者合并为 $K$。因两场测度可比，可使各自缺失小于 $\epsilon$。若要指定若干正质量原子，每一枚都满足 (2)，可同时保留。

先固定 $\theta$。对非原子紧集，逐点沿 (3) 取中心为 $y$、半宽在 $[64s,80s]$ 的闭立方作细覆盖，要求 $s<\theta$ 且边界在 $\nu_W$ 下为零。用中心立方的 Vitali 覆盖定理对有限 Radon 测度 $\nu_W|_K$ 取有限个不交盒 $B_j$，使遗漏的非原子质量小于 $\theta$。如有原子先把两紧集分开，对每枚保留的原子按 (3) 取一枚不交盒，只分给它自己的质量。每个所取盒有中心 $y_j$、标尺 $s_j$、对应胞 $C=C_j'$，分给它的质量记 $m_j=\nu_W(K\cap B_j)$，只留正的。于是
$$
                       E_C m_j\le\theta T_C.                       \tag{4}
$$
上述实盒在每一批固定以后才取足够晚的行。旧格宽、剂量误差和 $s_j$ 之间不需要统一的幂次比较。

## 一块的读数

省去 $j$，记 $s=s_j,\ y=y_j,\ C=C_j'$。给 $w$ 在 $Q_{A s}(y)$ 的限制作底，$A$ 为足够大的模型固定倍数，取 $\theta$ 充分小确保都在 $P$ 内。取碰 $Q_{6s}(y)$ 的原格之并 $G$，充分晚 $G\subset Q_{8s}(y)$。删除 $w|_G$ 的截顶损失至少 $c_A T_C/g_s$。确实它含 $Q_{4s}(o_C)$，用 04 [超可加和预算 (1)](../../20261211-scale-information/contact/budget.md)（4daceb07）的 $\psi$，读该整块自身的 $\psi/g_{As}$ 即给下盖。由截顶删量 (1) 可取整格 $0\le b^0\le w|_G$，使
$$
     D_{b^0} p_{A s}(w|_{Q_{A s}(y)})\ge c'_A T_C/g_s,\qquad
                     V(w|_{Q_{A s}(y)},b^0;A s)\le C_A.
$$
这里 $p$ 取该稿反正切，$V$ 带三个自变量时按该稿记。由中央权比较及局部增量 (1)，
$$
            T_C\lesssim
                \Big(g_s\sup_{Q_{1024s}(o_C)}1/H_W\Big)
                                      D_{b^0}J_W(v_W) .
$$
具体地，左侧先由 $g_s\int_G L_s(i;v_W)\,db^0(i)$ 上盖，再扩大到一个包含 $G$ 的同倍球作局部增量估计。取
$$
           b_j=\frac{m_j b^0}{D_{b^0}J_W(v_W)} .
$$
首因子的上界为 $C\theta$，按 (4) 及批次内固定的有限个正 $T_C,m_j$ 取足够晚的行即可，即使 $E_C=0$ 也可。保留 $b_j$ 的标签，故其大侧质量恰为 $m_j$。

在两侧均有
$$
       \sup_i\sum_{r\le s}^{\rm dyad}
          [\tau_r(i)u_r(i;b_j)+u_r(i;b_j)^2]\lesssim\theta .       \tag{5}
$$
以下给出使用 04 单点方向 (3)–(4) 的细节，因为本页的 $T_C$ 可以小。第一种和，凡球碰 $G$，在大侧其固定倍球都可安排落在 $Q_{A s}(y)$。用局部增量 (1) 换成 $g_r\int L_r\,db_j$，再用截顶删量的 $V$ 约束。小侧用全点权和全部内荷把该求和项上移固定档到大侧。所需的 $L_r$ 在这些局部球上正是全表同一档的值，$A$ 在选择时已包括放大倍数。故两侧第一种和至多 $C\theta$，同理能先给到 $4s$。第二种和，固定 $r\le s$，在 $Q_{4r}(i)$ 上用删量 $b_j|_{Q_r(i)}/(C\theta)\le v$。局部权的包含比较及刚得的第一种和给截顶删量稿上盖证明所需的势和上盖；该证明不需先给最外项。由其在中央的导数比较，
$$
        u_r(i;b_j)\lesssim
            g_r D_{b_j|_{Q_r(i)}}p_{4r}(v|_{Q_{4r}(i)})
                    \lesssim \theta \tau_{4r}(i).
$$
因截顶损失至多原截顶量。乘 $u_r(i;b_j)$，用 $u_r\lesssim u_{4r}$ 和第一种和，甚至得到第二种和为 $O(\theta^2)$。本段没有在任何小量上另付 $1/T_C$。

## 对任意中心加总

置 $b=\sum_j b_j$。支撑所在的 $Q_{8s_j}(y_j)$ 两两不交，故 $b_W\le C\theta v_W$。对任意中心 $i$、档 $r$，把所碰块分为 $s_j\ge r$ 和 $s_j<r$。第一类在该中心所有档合起来至多涉及同一块，因为 $i\in Q_{9s_j}(y_j)\subset B_j$，故 (5) 已付。平方项拆两类至多损因子二。

第二类只须在大侧证明，小侧可将半径和 $\tau$ 上移固定档，$u$ 的 $L_r$ 表达式按原格剂量直接用全点权。对一档，所碰第二类的全部 $B_j$ 均含在 $Q_{90r}(i)$，质量之和至多 $\nu_W(K\cap Q_{90r}(i))$。若有这样的档，取离 $i$ 最近的 $y_*\in K$，所有这些档都满足 $|i-y_*|_\infty\le90r$。取 $C=C_j(y_*)$ 为边长 $s'=64r$ 的胞。则 $Q_r(i)\subset Q_{4s'}(o_C)$，$Q_{90r}(i)$ 严格在 $Q_{1024s'}^{\,\circ}(o_C)$ 内。于是由该档对应的行上量 $T_{C,n},E_{C,n}$，
$$
     \tau_r(i)\lesssim T_{C,n},\qquad
     u_r\!\left(i;\sum_{s_j<r} b_j\right)
          \lesssim E_{C,n}\,\nu_W(Q_{1024s'}^{\,\circ}(o_C)).
$$
对于小侧可以先在大侧用固定倍球按该式读，因在扩大后的档，原来第二类的每一块仍在第二类。其余大档直接用 $u_r\le g_r|\mu_b|$ 及向外滑动下幂，质量上盖由两场原格法向比较得到。

每批 $s_j$ 有正最小值，故在该批需用的上述小档和胞实际只有有限个，可以使两式右端传极限所需的总加法误差不超过 $\theta$，即使 $i$ 可任意移动。由 (2) 在 $K$ 上的一致尾控制，得 (1) 最后一行。最后令 $\theta\downarrow0$，每批选足够晚的行。每块准确承接 $m_j$，支撑直径趋零，遗漏不超过 $\theta$，所以 $\mu_{W,b}\Rightarrow\nu_W|_K$，小侧由原格法向比同样成立。每枚保留原子的那一块可单独照此读取。

## 质量很小的子方向

由 (1) 对一个子方向 $0\le c\le b_U$，$V_\infty(c)$ 只在细档需要用 $b_U$ 的上盖。大档 $s>r$ 有
$$
    \sum_{s>r}^{\rm dyad}
      [\tau_s(i)u_s(i;c)+u_s(i;c)^2]
                  \lesssim g_r|\mu_c|+g_r^2|\mu_c|^2.
$$
诸和中半径与 $r$ 比较的常数均一致。由方向容量 (1)，$R_v(c)^{-1}\lesssim V_\infty(c)+V_\infty(c)^{1/2}$，因为容量的两个正平均分别由逐点和上盖。于是
$$
   \boxed{\qquad \lim_{\xi\downarrow0}\limsup_n
      \sup_{0\le c\le b_U:\,D_cJ_U(v_U)\le\xi}
                             R_{v_U}(c)^{-1}=0 .\qquad}             \tag{6}
$$
对 $b_U$ 本身有固定正可加长度，$H(i;v+u b_U)\lesssim H(i;v)$ 对所有位置及小固定正段同时成立，按局部增量 (4) 与方向正分式。这些上盖均可在 $0\le v'\le v$ 使用，只须把相应导数的分母改为 $H(i;v')$。确实局部增量 (1) 的 $u_s$ 通过 $L_s$ 在底表包含下准单增。
