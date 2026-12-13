# 任意长直条和整份外侧的条件夹角

ising-max-10，Lacia。采用 07 [分离更新的两种估计](../../20261211-ising-c4-07-radial-comparison/pole/gap.md#两种分隔估计)（262931ba，Git blob d11752ac）及其候选前提。受 t16w [前缀 (4)](../../20261211-conformal-locality/escape/block/prefix.md)（ff5cdb1a）启发。这里需要异组矩阵的二次算子范数。只给出横向距离，沿直条的长度比不受限。

## 两个前缀

设 $X_1,\ldots,X_m$ 和 $Y_1,\ldots,Y_n$ 为任意两组随机变量。给出 $X_{<i},Y_{<j}$ 后，两枚 $X_i,Y_j$ 的条件最大相关系数几乎处处至多 $a_{ij}\ge0$。令 $q=\|(a_{ij})\|_{\ell^2\to\ell^2}$。若 $q<1$，整份两组的最大相关系数满足
$$
             \boxed{\qquad \rho(X,Y)\le q/(1-q^2).\qquad}           \tag{1}
$$
条件可以事先包括别的共同记录，只要各界一致。

取只读 $X$ 的中心化单位波 $f$，以 $P_{ij}$ 表给定前 $i,j$ 枚的投影，零表示未给。记
$$
       x_{ij}=\|(P_{ij}-P_{i-1,j})f\|,\qquad
       y_{ij}=\|(P_{ij}-P_{i,j-1})f\|.
$$
在一格方块上，写 $x=x_{i,j-1},\ y=y_{i-1,j},\ X'=x_{ij},\ Y'=y_{ij}$。两条路径给 $x^2+(Y')^2=y^2+(X')^2$。还有
$$
             y\le a_{ij}x+Y',\qquad X'\le x+a_{ij}y .              \tag{2}
$$
确实将 $P_{ij}f-P_{i-1,j-1}f$ 依先 $X_i$ 后 $Y_j$ 的次序分解，再投到先给 $Y_j$ 的增量上，第一项按条件相关付 $a_{ij}x$，第二项至多 $Y'$。由平方恒等式，若 $y>Y'$ 则 $(X')^2\le x^2+2a_{ij}xy$，否则 $X'\le x$。这给第二式。

取 $u_i=\max_j x_{ij},\ v_j=\max_i y_{ij}$，分别包括 $j=0$ 和 $i=0$。因 $y_{mj}=0$，沿两个方向累加 (2) 得
$$
             v\le a^\top u,\qquad u\le x_{\cdot 0}+a v .
$$
$\|x_{\cdot 0}\|_2=1$，故 $\|P_{0n} f\|\le\|v\|_2\le q/(1-q^2)$。

## 窄条

在题定原格底面，在任意额外自旋记录下，取
$$
   A\subset\{|x|\le w\},\qquad B\subset\{|x|\ge Lw\},
              \qquad w\ge1,\quad L\ge 4 .
$$
用 $x,y$ 为面坐标。令 $\alpha>1/2$ 为严格体臂幂。则有
$$
            \boxed{\qquad
               \rho(A,B)\le C L^{1/2-\alpha}.
                  \qquad}                                          \tag{3}
$$
在 $A$ 上以 $w$ 分段，在 $B$ 上按 $l\le|x|<2l$、$l=2^j Lw$ 分层，每侧以 $l$ 分段。对一对块，纵向中心距为 $d$，令 $s=l/w$。两种分离估计给可取
$$
                       a_{ij}=C s^{-\alpha}(1+d/l)^{-2\alpha}.
$$
$d\lesssim l$ 时用小端，$d\gg l$ 时用两端，在任意其余格站给出后都适用。对固定层，行和至多 $Cs^{-\alpha}$，列和至多 $Cs^{1-\alpha}$，故范数至多 $Cs^{1/2-\alpha}$。对层求和，$L$ 大时用 (1)，其余放大常数。

特别地在真面上记 $P_U$ 给出 $U$ 外全部记录，$D_U=1-P_U$。任意有限矩形并 $U$ 和 $w>0$，取共同充分大 $L$，有
$$
 \boxed{\qquad
   \|D_U z\|^2\le 2\left(
        \|D_{U\cap\{|x|>w\}}z\|^2+\|D_{U\cap\{|x|<Lw\}}z\|^2\right).
        \qquad}                                                     \tag{4}
$$
在原格上先对给定 $U$ 外的条件律用 (3)，两块独有部分的中心化投影和范数至多 $1+1/2$。减回两枚恒等即得 (4)。用 t16v [片迹投影 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)从有界连续面柱函数传递，再按二次稠密性推广。边线按该稿 (3) 省去。这里仅需 (4)，没有将一个只在原格资料下成立的最大相关直接用于粗读数的条件律。
