# 高荷内区以外的两枚标记及小胞有界时的归一混合项

Lacia，ising-max-09。与 04 合攻的候选。用[相接 (1)–(3)](whitney.md)（80d3a2f5）、[穿源 (1)–(5)](seam.md)（407ca0dc）、04 [一层 (2)、(4)–(5)](../../20261211-scale-information/contact/inside.md)（56995737）和本端[乘积 (5)](../arbor/product.md)（35993015）。末节接 04 [同档 (1)–(7)](../../20261211-scale-information/contact/band.md)、[消分母 (1)–(4)](../../20261211-scale-information/contact/cancel.md)、[内外混合 (2)](../../20261211-scale-information/contact/precision.md)（e2a630e2）。全篇不要求任何统一首根余量。

## 两种位置

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线，任意正单位。先用 $R=g_R=1$。非负有界体窗 $v$，$F(v)<1$，两点 $x,y$ 与 $v$ 均在固定宿主内，$|x-y|_\infty\ge c>0$。写
$$
         J=J(v),\quad Q=1+J,\quad
         h_i=D_i J(v),\quad J_{xy}=D_xD_yJ(v),\quad
                               \Gamma_{xy}=-D_xD_y\log M(v).
$$
在以下任一情形，对 $J\ge1$ 有
$$
 \boxed{\qquad
       \left|\frac{J^2\Gamma_{xy}}{h_x h_y}-1\right|
        +\left|\frac{J J_{xy}}{h_x h_y}-2\right|
                                     \le C/J .
 \qquad}                                                           \tag{1}
$$
* 存在固定 $l>0$ 和 $K<\infty$，使任一半宽 $l$ 小立方上的限制窗均有 $J\le K$。常数可依赖 $l,K$。
* 某立方 $Q_s(o)$ 的限制窗有 $J\ge K_0$，$s$ 为给定固定正数，两标在 $Q_{4s}(o)$ 外。$K_0$ 足够大，只依赖几何和模型。常数不依赖该胞荷与整窗荷之比。

另取 $x$ 单标时，在第一种情形或满足第二种情形中关于 $x$ 的条件时，对固定 $\rho>0$ 有
$$
          \frac{h_x(v)}{Q^2}\le
                       C_\rho\,h_x(v|_{Q_\rho(x)}) .               \tag{2}
$$
这里在第二种情形不要求 $v|_{Q_\rho(x)}$ 的荷有界。

## 只需两个公共分子

用局部分母 $M_\circ>0$ 置 $S=M(v)/M_\circ$、$U=H(v)/M_\circ$，随标所在部分的扰动同时改变分母。要求 $U=J S$，有一个 $L\ge1$，对所需的 $i=x,y$ 存在 $d_i>0$ 满足
$$
 \begin{gathered}
       U\asymp L,\qquad S\asymp L/J,\qquad
       |D_i S|+|D_i U|\le C L d_i,\quad
       |D_{xy} S|+|D_{xy} U|\le C L d_x d_y,\\
                h_i\gtrsim Q^2 d_i,\qquad
                      |D_{xy}\log M_\circ|\le C d_xd_y .           \tag{3}
 \end{gathered}
$$
$L,d_i$ 只在当前表读取。由 $h_i=(D_i U-J D_i S)/S$ 可补出 $h_i\lesssim Q^2 d_i$，单标时只用第一行到一阶导数。记 $a_i=-D_i S/S$，则
$$
 \begin{aligned}
    a_i&=\frac{h_i}J-\frac{D_i U}U
          =\frac{h_i}J+O(d_i),\\
    \Gamma_{xy}
           &=a_x a_y-\frac{D_{xy}S}S-D_{xy}\log M_\circ,\\
    J_{xy}&=h_xa_y+h_ya_x+
                    \frac{D_{xy} U-J D_{xy} S}S .
 \end{aligned}                                                      \tag{4}
$$
后两行的扣除项或余项分别为 $O(J d_x d_y)$、$O(J^2 d_xd_y)$。与 (3) 的 $h_i$ 下盖合并即得 (1)。没有对 $v$ 的微观归一因子 $M_\circ$ 本身求一阶导数上盖。

## 所有小胞的荷有界

取穿源稿 (5) 的平移分胞，边长小于 $c/4$，使 $x,y$ 各在一胞内，离所用切面均有共同正距。要用 (2) 时再取边长小于 $\rho/4$。可用有限张独立移动的坐标面，在预设窄带内避开标，按各胞相邻面的单侧极大估计取得穿源稿 (1)。取
$$
        M_\circ=\prod_C M(v_C),\qquad
                    L=1,\qquad d_i=h_i(v_{C_i}).
$$
其中 $C_i$ 表含标胞，空胞的 $d_i=1$。穿源稿 (2)–(3) 给 $S\asymp1/Q$。给定全部壁后取各胞归一消息的积，再取真空均值和远标。各胞的模有共同上盖，带标胞的一阶导数按 04 一层稿 (4) 在连续单位至多 $C d_i$。两标在不同胞，乘积各取一次即可。故 (3) 首行成立。次行用乘积 (5)，各胞荷有界且 $D_{xy}\log M_\circ=0$。传格沿用 04 一层稿在两标时的处理。单标 $d_x\le h_x(v|_{Q_\rho(x)})$，故得 (2)。

## 有一枚高荷胞，两标在外

在 $[3s/2,2s]$ 选 $r$，记 $A=v|_{Q_r(o)},\ k=v-A$。内荷大于 $K_0$，可用[逆荷选面 (1)](regular.md)及相接 (3) 同时令内表满足固定常数的逆荷条件、外表满足 $e\le C/K_0$。深度取小于 $s/4$，$K_0$ 足够大。此时
$$
     M_\circ=M(A)M(k),\qquad
                L=J(A),\qquad d_i=h_i(k).
$$
外两标离内盒固定远。相接 (1)–(2) 给 (3) 首行，包括 $U\asymp L$，$S=U/J$。外荷 $J(k)\le C/K_0$，故乘积 (5) 给 $h_i(v)\gtrsim Q^2 d_i$。04 一层稿 (2) 用于 $k$ 给 $|D_{xy}\log M(k)|\le C d_x d_y$，得 (3) 次行。取 (2) 时，04 一层稿 (1) 于同一有界荷 $k$ 上迭代固定次，得 $d_x\le C_\rho h_x(k|_{Q_\rho(x)})$。也可直接取相接稿的含标胞导数 (6)，把含标胞选在 $Q_\rho(x)$ 内。完成证明。

## 与内外各一标合并

保持 $|x-y|_\infty\ge c$ 及宿主固定，取很小的固定 $l<c/1000$。若某 $Q_l(o)$ 的荷超过足够大的固定 $K$，但不满足第二种位置，则有一枚标，例如 $x$，在 $Q_{4l}(o)$ 内。$y$ 在 $Q_{40l}(o)$ 外。把 $16l$ 当作单位长度并用其自身二点根换磁单位，便可使用 04 内外混合 (2)。其中同档 (3) 所需的 $e(K)\le C/K$ 由相接 (1)、(3) 给出；也可直接由同档 (2) 的单侧增量得到，因为
$$
       \mu_k\{0<d(z)\le t\}
              \le J(k)-J(k|_{\{d>t\}})\le C t/K
                           \quad(0<t\le t_0).
$$
求和用 $\beta<1$，较远点用 $J(k)\lesssim1/K$。对所有下表用同一 $e$。内外混合 (1) 的一阶导数前提是相接 (2)，$U=J(A)T$，升角读数同理。两次外部小球还可改用相接 (8) 在同一 $y$ 升两次不同剂量的站角，内外各一标的升角约定相同。故结合 (1)，**无附加条件**地在原单位有
$$
 \boxed{\quad
     \left|\frac{J^2\Gamma_{xy}}{h_x h_y}-1\right|
         +\left|\frac{J J_{xy}}{h_x h_y}-2\right|
                         \le C (g_R J)^{-1/3}\qquad(g_R J\ge1).
 \quad}                                                             \tag{5}
$$
这里 $|x-y|_\infty\ge cR$，两点和角表均在共同半宽 $C_0 R$ 的盒中。常数允许依赖 $c,C_0$。固定倍率的单位变化不改两个分数；若 $g_R J$ 只在固定有界段，直接用有界荷一层稿 (2)。单层中内标被高荷胞包含的情形可直接用 04 同档 (5)，也可把 (5) 按径向加入的方向积分。上式仅为同一实际切线中的两方向，不给不同场上的 $J$ 或 $h$ 相等。
