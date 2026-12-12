# 分歧 FK 簇的直径不能以很小的质量实现

沿用[局部厚度稿](sector.md)中的分区、双副本和输入，外记录可任意固定分区和两种 FK 键，不能指定其颜色。连通均用 $D$ 的实键。$C(x;U)$ 表示仅用 $U$ 内部路径的 $x$ 簇，$x\notin D$ 时为空。若 $B_R(x)$ 内完整，则存在 $a,c,C>0$ 使
$$
 \Pr\big(C(x;B_R(x))\text{ 碰 }\partial B_R(x),\
              |C(x;B_R(x))|\le\epsilon v_R\big)
                  \le C g_R \exp(-c\epsilon^{-a}).                    \tag{1}
$$
并且只要 $B_{3r}(o)$ 内完整，
$$
 \Pr\left(\begin{array}{c}
 \text{有一枚 }B_{3r}(o)\text{ 内的簇，碰 }B_r(o)\text{ 及 }\partial B_{2r}(o)\\
 \text{在 }B_{3r}(o)\text{ 内站数不超过 }\epsilon v_r
 \end{array}\right)\le C \exp(-c\epsilon^{-a}).                      \tag{2}
$$
两式可取不同的正指数，$0<\epsilon<1$。第二式读整个局部簇，没有固定根。以下给出证明，特别处理从尚未读出的外部回接的问题。

## 一次试验

先固定大整数 $n$，$s=\lfloor R/n\rfloor\ge1$，$h=\log(2+n)$。宽度以格距计。只在 $R/3$ 至 $2R/3$ 的半径区间里试验。一次试验以前已给出 $B_u(x)$ 内的分区和内部键，此外允许一开始就给定 $B_R(x)$ 外的分区和外外键。将允许路径的范围扩大到 $A=B_w(x)$，其中
$$
          w-u=\lceil C_* h^{10}\rceil s .
$$
以下概率都可以是在任一上述历史下的条件概率。设 $K=C(x;A)$，试验成功指 $|K|\ge c_0 v_s$，$c_0$ 用[局部厚度 (1)](sector.md)的质量常数。试验在给出 $A$ 的内部记录后就已定。将要证明
$$
               \Pr(K\text{ 碰 }\partial A,\ |K|<c_0 v_s)
                         \le 1-c_1 h^{-2}.                           \tag{3}
$$
只须在 $\Pr(K\text{ 碰 }\partial A)\ge 1/2$ 的情形证明成功概率下界。

### 一组目标

用中心 $z\in x+s\mathbb Z^3$ 的 $J_z=B_s(z)$ 覆盖。按 $|z-x|_\infty$ 分成等宽连续的径向层，层宽 $b s$，$b$ 是大于 $10(L+2)$ 的固定整数，$L$ 是[局部厚度](sector.md)的缓冲倍数。取中间 $m=\lceil C_2 h\rceil$ 层，编号 $1,\ldots,m$，再加前后各一层 $0,m+1$。每层保留其中全部中心。$C_*$ 取大，确保全部目标连同 $B_{Ls}(z)$ 的缓冲离 $B_u(x)$ 和 $A^c$ 均至少 $h^{10}s$。忽略取整造成的固定格距差异可通过增大 $C_*$ 一次满足。每层中心数至多 $C_b n^2$。

令 $H_j$ 是第 $j$ 层 $J_z$ 被 $K$ 碰到的个数。碰到 $\partial A$ 时，每层均有命中。此时至少存在一层 $1\le j\le m$ 满足
$$
                          H_{j-1}+H_{j+1}\le4H_j.                    \tag{4}
$$
否则从中间一层出发，每步走向数量大于本层两倍的邻层，只能一直前进，抵达端层时已超过 $C_b n^2$。这里一次取 $C_2$ 足够大，再取 $C_*$。

### 不见缓冲内部的权重

固定 $1\le j\le m$。对其每个 $z$，设 $U_z=B_{Ls}(z)$，用仅在 $A\setminus U_z$ 行走的 $x$ 簇计数。记 $P_z$ 为该簇碰到 $\partial B_{Ls+1}(z)$ 的事件，$H^{-z}$ 为该簇碰到 $j-1,j,j+1$ 三层目标盒的总数。设
$$
                       W_z={\bf1}_{P_z}/(1+H^{-z}).
$$
该量只需 $U_z$ 外记录。它又是给出 $K$ 的全部站和内部实键之后可算的量，因为删掉 $U_z$ 后从 $x$ 还能到达的点原先全在 $K$。若 $K$ 碰到 $J_z$，则 $P_z$ 成立。在 (4) 的层，
$$
              \sum_{z\text{ 在本层}} W_z{\bf1}_{K\cap J_z\ne\varnothing}
                           \ge H_j/(1+5H_j)\ge 1/6 .                 \tag{5}
$$

相反，每一层在每个记录上都有
$$
                           \sum_{z\text{ 在本层}} W_z\le C_L h .       \tag{6}
$$
在 $K$ 的开图中从 $x$ 按连通前缀逐点扫描，遇到 $\partial B_{Ls+1}(z)$ 即给 $z$ 编号，平手任排。这正好遍历 $P_z$ 成立者。在第 $k$ 次首次遇见时，已扫前缀没有进入当前 $U_z$，因路径先要经过该外邻层。每个先前遇见的点都属于三层内至少一个目标盒，且在 $A\setminus U_z$ 内可由 $x$ 到达。每个这样的目标盒至多为 $C_L$ 个不同缓冲的首次遇见点提供覆盖，由网格距离即得。所以 $1+H^{-z}\ge c_L k$。调和求和给出 (6)。

### 只给当前路径上的厚度计价

令 $K^\infty$ 表示原有限图上允许一切路径的 $x$ 簇。给出 $U_z$ 外分区及外外键，(1) 的[局部版本](sector.md)给
$$
  \mathbb E W_z{\bf1}_{|K^\infty\cap J_z|\ge c_0v_s}
       \ge c_3\mathbb E W_z{\bf1}_{K^\infty\cap J_z\ne\varnothing}
       \ge c_3\mathbb E W_z{\bf1}_{K\cap J_z\ne\varnothing}.           \tag{7}
$$
若 $x$ 是 $E$ 点则两端均为零。此处不能把左端直接换成 $K$。若左端发生而 $|K|<c_0v_s$，至少有一个 $J_z$ 点在 $K^\infty\setminus K$。从该点到 $x$ 的任一实路径都须先离开 $A$，在离开前始终不碰 $K$。于是 $A$ 内另一枚簇从 $J_z$ 走出 $B_{\lfloor h^{10}s/2\rfloor}(z)$。

给出 $K$ 的全部站和内部实键，$W_z$ 已定。上述另一枚长臂的概率由[删簇后的上盖 (2)](sector.md)至多为 $C h^{-5}$。所用的大盒不碰原历史，也不碰 $A$ 的边界。因此 (7) 推出
$$
 c_3\mathbb E W_z{\bf1}_{K\cap J_z\ne\varnothing}
 \le \mathbb E W_z{\bf1}_{|K|\ge c_0v_s}+C h^{-5}\mathbb E W_z .      \tag{8}
$$
对中间 $m$ 层所有中心求和，由 (5)、(6)，
$$
           c_4\Pr(K\text{ 碰 }\partial A)
          \le C h^2\Pr(|K|\ge c_0v_s)+C h^{-3}.
$$
当穿越概率至少为 $1/2$，取 $n$ 足够大即得 (3)。整个论证从未把仅限当前路径的连通当作外记录中预先给好的接线。

## 长臂上的重复试验

原点要先有一条到 $R/3$ 的臂，其概率由[单臂上盖 (2)](sector.md)至多 $C g_R$。从这里向外顺次进行至少 $c n/h^{10}$ 次上述试验，末次不超过 $2R/3$。给出每个新半径内的分区和内部键，向外走出的边暂不读。若原点簇达到 $R$ 而在 $B_R(x)$ 内的站数小于 $c_0v_s$，每次都穿越且失败。因此该概率至多
$$
                  Cg_R\exp\{-c n/h^{12}\}.
$$
取 $n=\lfloor\epsilon^{-1/4}\rfloor$。若事件非空，$\epsilon v_R\ge R$ 故 $n\le\sqrt R$。于是 $s\ge R/(2n)$，$v_s/v_R\ge c n^{-3}$，当 $\epsilon$ 足够小时 $c_0 v_s>\epsilon v_R$。其余参数只用单臂上盖。这样证明 (1)，例如指数可取 $1/8$。

## 从标记点到未指定的簇

不能把 (1) 直接乘以格点个数。取递减半径
$$
          t_j=\left\lfloor (2+2^{-j-1})r\right\rfloor,\qquad
          \epsilon_j=\epsilon^{2^j},\qquad j\ge0 .
$$
(2) 中的某一枚簇若存在，在 $B_{t_0}$ 内的质量至多 $\epsilon_0 v_r$，各 $B_{t_j}$ 中的质量都至少为一。所以有 $j$ 使其在 $B_{t_j}$ 中的质量至多 $\epsilon_j v_r$，而在 $B_{t_{j+1}}$ 中的质量大于 $\epsilon_{j+1}v_r$。

可只考虑 $\epsilon$ 充分小的情形，且有可能的 $j$ 均满足 $2^j\log(1/\epsilon)\le 3\log r$。由此 $d_j=\lfloor 2^{-j-4}r\rfloor\ge c2^{-j}r\ge1$，并且每个 $y\in B_{t_{j+1}}(o)$ 的 $B_{d_j}(y)$ 都在 $B_{t_j}(o)$ 内。簇直径至少 $r$，故其中每个这样的 $y$ 都有一条走出局部盒的臂，而仅读此局部盒时的质量至多 $\epsilon_j v_r$。用 (1) 逐点求期望，再除以 $\epsilon_{j+1}v_r$，该 $j$ 的事件概率至多
$$
          \frac{Cr^3 g_{d_j}}{\epsilon_{j+1}v_r}
          \exp\{-c(v_{d_j}/(\epsilon_j v_r))^{a}\}
       \le C\,2^j\epsilon_j^{-2}\exp\{-c(2^{-3j}/\epsilon_j)^{a}\}.
$$
对 $j$ 求和给 (2)，允许减小正指数。这里在 $B_{t_j}$ 中始终数同一枚 $B_{3r}$ 内的簇，未要求它在每个内盒中保持连通。
