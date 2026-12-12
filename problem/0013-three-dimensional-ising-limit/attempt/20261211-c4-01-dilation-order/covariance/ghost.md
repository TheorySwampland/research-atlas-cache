# 正实背景下的复协方差与自由鬼点

Lacia，`ising-c4-01`。有限图候选，未作独立审读。使用[消角稿](reduction.md)的记号。本页仅对铁磁键。

## 结论

有限图 $G$，$J\ge0$，实向量 $h,v\ge0$。$Z_G$ 用任一只随图和键变化的正归一化，$Q_{ab}=E_z\sigma_a\sigma_b$ 为未截断二点，$\Gamma_{ab}=Q_{ab}-m_a m_b$。下文称 $D\subset G$ 时容许删点、删边和减弱键，场在删点后直接限制。令
$$
 R_G(h,v)=\frac{|Z_G(h+i v)|}{Z_G(i v)},\qquad
 \phi_G(h,v)=\arg Z_G(h+i v)
$$
其中相位自 $v=0$ 沿 $sv$ 连续提升。

设 $v$ 在 $G$ 的首根前，再要求
$$
                      \phi_G(h,v)\le\pi/2.                       \tag{1}
$$
等价于给 $G$ 加一枚无虚场的自由鬼点，以 $h_i$ 连向各站后，$(0,v)$ 仍在首根之前或恰在首根。则
$$
 \boxed{\quad \Re Q^G_{ab}(h+i v)\ge Q^G_{ab}(i v),\qquad
                 R_G(h,v)\ge R_D(h,v).\quad}                     \tag{2}
$$
从而对任意两站
$$
 \boxed{\quad |\Gamma^G_{ij}(h+i v)|\le \Gamma^G_{ij}(i v).\quad} \tag{3}
$$
实部或虚部整组反号由共轭和翻号得到。正项叠加可取两枚非负测试，允许重合。没有在此把 $h$ 换成任意混号背景。

## 两层求和

先只假定 $v$ 在原图首根前。两份独立自旋 $\sigma,\tau$ 都带 $i v$，写
$$
              T=(\sigma-\tau)/2,\qquad S=(\sigma+\tau)/2 .
$$
此处独立是归一复权的乘积。给定一列有编号的插入 $A$，可重复，记 $T_A=\prod_{a\in A}T_a$。异号域 $T\ne0$ 无相位，同号域的 $S$ 带 $2i v$。展开异号域的整数边，揭出触及 $A$ 的所有整数边分量，含单站分量。其并集记为 $L$，余图 $D=G\setminus L$。每站自旋求和只保留相应边整数奇偶边界等于 $A$ 的项。内部非负，外部恰是两层 $Z_D(i v)$。因此存在与 $v$ 无关的非负数 $c_A(L)$，记 $M(z)=Z(z)/Z(0)$，有
$$
 \begin{aligned}
  E_{iv,iv} T_A
    &=\sum_L c_A(L)\, [M_D(i v)/M_G(i v)]^2,\\
  E_{iv,iv} T_A S_k
    &=i\sum_L c_A(L)\, [M_D(i v)/M_G(i v)]^2 q^D_k(v).
 \end{aligned}                                                     \tag{4}
$$
若 $k\notin D$ 则 $q_k^D=0$。空标记时仅有 $L=\varnothing$。$c_A(L)$ 含零场配分归一化。由 [t13t 删图稿 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)，两行各去掉前置虚单位后，对 $v$ 具有非负 Taylor 系数并收敛至首根前。

以 $e^{2h\cdot T}$ 展开，可得 **$R_G(h,v)^2$ 关于 $h,v$ 联合非负系数**，因为它正等于 $E_{iv,iv}e^{2h\cdot T}$。同样
$$
 \begin{aligned}
 R_G^2\,\Re m_j(h+i v)&=E_{iv,iv} T_j e^{2h\cdot T},\\
 i R_G^2\,\Im m_j(h+i v)&=E_{iv,iv} S_j e^{2h\cdot T},\\
 i R_G^2\,\Im Q_{ab}(h+i v)&=
           E_{iv,iv}(S_a T_b+T_a S_b)e^{2h\cdot T}.
 \end{aligned}                                                     \tag{5}
$$
左侧各去掉前置虚单位后也有联合非负系数。恒等式用第二层带 $-h+i v$ 时的单站均值为第一层均值的负共轭、两站均值为共轭。由 (5)，正实背景时实磁化、虚磁化、未截断二点的虚部皆非负，**这部分不需要 (1)**。

相位对实部、虚部、铁磁键的导数分别是 $\Im m_j,\Re m_j,\Im Q_{ab}$。归一化只影响键导数的实部。故相位三种单调性都在原图首根前成立。特别地
$$
                  0\le\phi_D(h,s v)\le\phi_G(h,v)
                            \qquad(0\le s\le1).                   \tag{6}
$$
先补孤站再增加键即可。加鬼图的虚配分正比于 $\Re Z_G(h+i s v)$，由相位连续、单调及解析性即有 (1) 的解释。

## 同时比较全部弱图

先用[无零域的相位推论](../angle/consequence.md)得到 $0\le\Im m^D_k(h+i s v)\le q^D_k(s v)$。在 $s$ 时刻取任一 $B\subset G$，再取 $D\subset B$。由 (1)、(5)、(6) 对 $k\in D$ 有
$$
      \Im\left[e^{2i(\phi_D-\phi_B)}m_k^D(h+i s v)\right]
                                  \le q_k^D(s v).                 \tag{7}
$$
相位差的两倍落在 $[-\pi,0]$。记
$$
        d^B_{ab}(s)=\Re Q^B_{ab}(h+i s v)-Q^B_{ab}(i s v).
$$
任意 $M_B(z)\ne0$ 的复场 $z$ 下，
$$
 \partial_{z_l} Q^B_{ab}(z)=
 \sum_{(u,k)=(a,b),(b,a)}
     \sum_L w^B_{lu}(L)\,[M_D(z)/M_B(z)]^2 m_k^D(z),              \tag{8}
$$
$D=B\setminus L$，缺站磁化取零。若某个 $M_D(z)=0$，则乘 $M_D(z)^2$ 的磁化按未除分母的整函数解释。(8) 是 [t13t 删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md) 的第二式，也可由 (4) 在两层都带 $z$ 时插入 $2T_l(T_aS_b+T_bS_a)$ 得到，$w^B_{lu}=2c^B_{lu}$。$w$ 非负，有限图上关于键连续。

沿射线求 $s$ 导数并应用 (7)，
$$
 \frac{d}{ds}d^B_{ab}\ge
  \sum_{l,(u,k),L} v_l w^B_{lu}(L) [M_D(i s v)/M_B(i s v)]^2
                          q_k^D(s v)\big(1-R_D^2/R_B^2\big).       \tag{9}
$$
此处各 $R,\phi$ 在 $(h,s v)$ 处。闭合时不预设 $R_D\le R_B$。定义
$$
 \epsilon(s)=\max_{B\subset G,\ a,b\in B}(-d^B_{ab}(s))_+ .
$$
站集有限种，键在闭盒内。所有图在 $0\le s\le1$ 一致处于首根前，故 $\epsilon$ 连续且 (9) 各固定系数一致有界。由零场 GKS 加非负实场的推论，$\epsilon(0)=0$。也可加一枚自由鬼点后用零场 GKS。

对 $D\subset B$，从 $D$ 先补孤站，每站 $R\ge1$，再逐边增键。$\log R$ 对键的导数正是 $d_{ab}$，故
$$
                \log R_D-\log R_B\le \Big(\sum_e J_e\Big)\epsilon(s).
$$
由有界性，(9) 给 $\dot d^B_{ab}\ge-C\epsilon(s)$，$C$ 只依赖起始有限参数。积分取上确界即 $\epsilon(s)\le C\int_0^s\epsilon(t)dt$，故 $\epsilon=0$，两项 (2) 成立。

同样的 (4) 给
$$
     \Gamma^G_{ij}(z)=\sum_L w^G_{ij}(L) [M_D(z)/M_G(z)]^2 .
$$
各项在 $h+i v$ 的模是在 $i v$ 处的值乘 $R_D^2/R_G^2\le1$。三角不等式给 (3)。在 (1) 下还得 $\Im\Gamma^G_{ij}(h+i v)\le0$，因为每项的相位等于 $2(\phi_D-\phi_G)$。

## 切线使用范围

在同一实际切线 $X$ 上取光滑紧支非负窗 $h,v,f,g$，实场、虚场和两枚探测窗均按同一磁单位取格胞积分。如果
$$
                E[\cosh X(h)\cos(s X(v))]>0\qquad(0\le s\le1),
$$
则加鬼图首根前的假设传到沿列充分细的原格和充分大的自由盒。用[矩与 Wick 界](../../20261211-critical-magnetic-path/paper/field.tex)逐层传递，有
$$
  |\operatorname{Cov}_{h+i v}(X(f),X(g))|
                     \le\operatorname{Cov}_{i v}(X(f),X(g)).
$$
协方差是复指数权下的双线性截断二点；这里不取共轭。若只在 $s=1$ 碰到鬼点首根且未触及原图首根，则先缩小 $v$ 再取极限。此为同一条切线内比较。一般有号背景、去掉 (1) 及跨格距选择仍待证。
