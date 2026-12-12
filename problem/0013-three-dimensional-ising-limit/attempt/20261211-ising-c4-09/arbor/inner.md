# 内向实场屏与小球上的二点亏量

Lacia，ising-max-09。候选。将 04 [薄环 (1)–(4)](../../20261211-scale-information/potential/screen.md) 的方向反过来，使用其[外根和偶读数 (1)–(3)](../../20261211-scale-information/potential/outer.md)的计数思路。取稿时两篇的 Git blob 为 c2b456e7、19fbd9a1。本端输入为[实场屏 (1)](screen.md)、[可见根 (1)](visible.md)（d09b7da1），01 [外窗位移 (1)–(2)](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）和 t13s [强正场 (12) 及两组图样](../../20261211-tangent-uniqueness/entropy/mass.md#粗格路径和端点)（176765b9）。这里不依赖[移动盘消去](germ.md)。

## 局部量

题定三维最近邻单位耦合、精确临界、零场、无限体积自由原格。$v\ge0$ 有限表，严格在首根前，$M=E e^{i\sigma(v)}$。记
$$
  q_i=-D_i\log M,\qquad
  H_{ij}=G_{ij}-E[\sigma_i\sigma_j e^{i\sigma(v)}]/M
                  =G_{ij}+q_iq_j-\Gamma_{ij}.
$$
$H$ 记二点亏量，$H_{ii}=0$。由[键距离 (1)](../deform/distance.md)（6ef8c89c）、虚场二点和未截断二点比较，
$$
      0\le H_{ij}\le q_i q_j,\qquad
      \left(\frac{H_{ij}}{q_i q_j}\right)^{1/2}
                     \text{ 在正磁化点上满足三角不等式}.           \tag{1}
$$
确实 $\Gamma-G$ 半正定且其对角为 $q_i^2$，归一后 $H_{ij}/(q_iq_j)$ 是两单位向量距离平方的一半。没有把这份平方本身当距离。

设 $Q_{4l}(o)$ 无源，$l$ 大于固定格常数。令 $W=Q_{3l}(o)\setminus Q_{2l}(o)$，$f=\mathbf1_W/(l^3g_l)$，全正钉 $W$ 时的提升相位 $\Phi_W(v)\le B$，$B\ge1$。可用更大钉集的相位支付，均只给全正。写
$$
                 N(A)=\|E[e^{i\sigma(v)}\mid\sigma_A]\|_\infty/M .
$$
则存在仅依赖 $B$ 及模型的有限常数 $C_B,k_B$，使
$$
 \boxed{\quad
     N(Q_l(o))\le C_B(1+q_f)
                 \left(1+\frac{H_{ff}}{1+q_f}\right)^{k_B}.
 \quad}                                                           \tag{2}
$$
$H_{ff}$ 用双线性求和，$q_f=\sum_i f_i q_i$。允许源在外面多个方向，未用其总质量。可以取 $k_B\le C(1+B)$，$\log C_B\le C(1+B)\log(2+B)$。

## 从内向外逐层给实场

置 $L(t)=\log[Z(t f+i v)/(Z(t f)M)]$，用实场屏 (1) 得 $0\le\Re L(t)\le\Re L(1)+B\log t$ 于 $t\ge1$。以下先证
$$
               N(Q_l)\le\exp\{\Re L(1)+C B\log(2+B)\}.              \tag{3}
$$
中心省略。$N$ 对给定集的包含非减，由条件期望收缩。无源内盒 $Q_a$ 的 $N$ 等于 $\partial Q_a$ 的 $N$，最大模在全正取得，采用[实部最小 (6)](../coefficient/minimum.md)。取
$$
  r_j=\left\lfloor l(11/4-2^{-j}/2)\right\rfloor,\quad
  P_j=\partial Q_{r_j},\quad
  k_j=A(B+j+1),\quad t_j=C_0(2^j k_j)^4 .
$$
这些壁从内往外走，全部在 $W$ 中。令 $J$ 为最小的 $j$ 使 $2^j k_j>c_0 l$。对 $j<J$，在 $P_j,P_{j+1}$ 的中间一半厚度上施加 $t_j f$ 的限制。按 04 薄环 (2) 同样的强实场估计，给定内壁全正或不钉时，外壁 $P_{j+1}$ 两份图样概率的相对差不超过 $e^{-c k_j}$。具体地取磁长度参数 $l'\asymp c' l/(2^j k_j)$，则所用实场强度乘 $(l')^3 g_{l'}$ 有固定正下盖；横截面上的 $C(2^j k_j)^2$ 个粗胞由 $k_j\ge A(j+1)$ 吸收。$c_0$ 先取得足够小，保证中间带有完整粗胞。两组壁互换不改变所用的联合图样赔率。

给正钉 $P_j$ 后添这份非负实场只会提高条件模。给定 $P_{j+1}$ 后，源在外，刚才的两种内区实操作均不改变源的条件消息。相减并对第一项用模单调将实场增到 $t_j f$，得
$$
     N(P_j)\le e^{\Re L(1)} t_j^B +e^{-c k_j}N(P_{j+1}).
$$
在 $J$ 处，$t_J f$ 在 $W$ 上的每站强度至少为 $c C_0 l/g_l$，按最近邻条件概率和并集上界，$C_0$ 充分大使全正概率至少 $3/4$。因给定 $W$ 时最大模在全正，反三角给 $N(P_J)\le N(W)\le 2e^{\Re L(1)}t_J^B$。取 $A$ 充分大，展开上式后所需的和
$\sum_{j\ge0}\exp(B\log t_j-c\sum_{i<j}k_i)$
至多 $e^{C B\log(2+B)}$。这证明 (3)，包括 $J=0$。

## 先扣最大的一枚

写 $c_j,e_j$ 为 $M(v+t f)$ 和 $M(t f)$ 的正倒根，递减计重，负倒根另记。真空方差 $G_{ff}\le C$。同 04 外根稿，用 01 位移 (1)–(2) 取 $k\le C(1+B)$ 且 $k\ge2$，有
$$
      c_{k+1}\le1,\qquad
      \left|\sum_{j\le k}c_j-q_f\right|\le C(1+B),\qquad
      \left|\sum_{j\le k}c_j^2-\Gamma_{ff}\right|\le C(1+B).        \tag{4}
$$
最后一项在原格由有限支撑的实根乘积给 $\Gamma_{ff}$ 等于全部有号倒根平方和。负谱平方和不超过真空负谱平方和，用位移单调。正谱一以下平方和用函数 $\min((x_+)^2,1)$，真空上盖 $G_{ff}$，位移部分至多 $2\xi([0,1])\le4\phi_R(1)$，其中 $\xi$ 是外探针位移，$\phi_R(1)=\arg Z(f+i v)\le B$。

若 $q_f\ge C_1(1+B)$，取 $C_1$ 充分大，则 $c_1\ge q_f/(2k)$。由 (4)，
$$
   2c_1 c_2\le\left(\sum_{j\le k}c_j\right)^2-
                         \sum_{j\le k}c_j^2
                  \le H_{ff}+C(1+B)(1+q_f).
$$
若 $q_f<C_1(1+B)$ 则 $c_2\le c_1\le C(1+B)$。所以总有
$$
         c_2\le C(1+B)^2
                        \left(1+\frac{H_{ff}}{1+q_f}\right).
$$
由可见根 (1)，$\Re L(1)\le C(1+B)+\log_+ c_1+(k-1)\log_+ c_2$。用 $c_1\le q_f+C(1+B)$ 和 (3)，得到 (2)。对 $W$ 与外壁间为无源区而源在 $W$ 内侧的几何，按 04 薄环 (1) 的原方向同样有 (2)，左边换为更外壁。体窗和壁的相对比例取其他固定值只会改变模型常数。
