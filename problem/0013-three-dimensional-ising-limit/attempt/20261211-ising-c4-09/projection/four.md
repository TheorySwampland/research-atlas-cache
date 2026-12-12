# 首根前任意多近根时的两点比和三点换标

Lacia，ising-max-09。与 04 相接的候选。用[有界两侧 (1)](narrow.md)（0e9fbfa7）、[逆量深度 (1)–(4)](double.md)及[无界一侧 (1)–(5)](extreme.md)。04 [两点比 (1)](../../20261211-scale-information/contact/normal.md) 及[三点换标 (1)](../../20261211-scale-information/contact/third.md)（5e81759d）先取得固定第二根余量的版本。本页从四个二点的交叉比直接得到三点式。

## 二点

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态任一实际磁切线及其正倍数。设 $v$ 为非负有界紧支体窗，$F(v)<1$。在 $v$ 处读 $\Gamma_{ij}=-D_iD_j\log M,\ h_i=D_iJ$。任取 $x,y\in Q_r(o)$，$z,w\notin Q_R(o)$，有
$$
   \boxed{\qquad
    \frac{\Gamma_{xz}\Gamma_{yw}}{\Gamma_{xw}\Gamma_{yz}}=1+o(1),
        \qquad \frac{\Gamma_{xz}}{\Gamma_{yz}}
                       =(1+o(1))\frac{h_x}{h_y}
                  \qquad (R/r\to\infty).
     \qquad}                                                       \tag{1}
$$
误差对位置、窗、场和单位一致，$1-F(v)$ 可任意小。均可取相应输入区域上的非零非负有界紧支体标；只须在交叉相乘后分别积分。无须在 $v$ 的支撑上挖出任何空区。

对第一式，在 $[r(R/r)^{1/4},R(r/R)^{1/4}]$ 上取
$g_s J(u_s)+q_o(k_s)/g_s$ 的上确界，$u_s=v|_{Q_s}, k_s=v-u_s$。在任一反证列上，若某子列有上盖，直接用有界两侧 (1)。否则取一处其中一读数趋于无穷，用无界一侧 (1)。第二式按 04 [共同外标 (4) 后](../../20261211-scale-information/contact/harnack.md)（6fa2cc58），对每行单独送 $w$ 至无穷即得。

## 一枚真球直接给导数

令
$$
           B(i,j,a)=\frac{D_a\Gamma_{ij}}
                         {2\sqrt{\Gamma_{ij}\Gamma_{ia}\Gamma_{ja}}}.
$$
若 $a$ 亦在 $Q_R$ 外，与 $z$ 不同，则一致有
$$
    \boxed{\qquad
        B(x,z,a)-B(y,z,a)=o(1),\qquad
   \left|D_a\log\frac{\Gamma_{xz}}{\Gamma_{yz}}\right|
          \le o(1)\sqrt{\frac{\Gamma_{xa}\Gamma_{za}}{\Gamma_{xz}}}.
          \qquad}                                                  \tag{2}
$$
这里 $z,a$ 之间的距离无下盖。若两枚固定近标为 $x,a$，则 $B(x,z,a)-B(x,w,a)=o(1)$ 也成立，见下节。

为证 (2)，先固定一行，在 $a$ 挖极小孔，暂记挖孔后仍为 $v$。取任意 $t>0$，在孔内装入更小的正球 $b$，令
$$
                          J(b)=t/(1+t q_a(v)).
$$
按[真实小球 (2)、(6)](jump.md)（81d5246e），$S\to1/(1+tq_a)>0$，对 $b$ 的全部同比下表也有严格正下盖，故合窗可行。固定 $t$ 缩球时，$i=x,y$ 有
$$
 \begin{aligned}
    \Gamma_{iz}(v+b)
      &\longrightarrow
        \Gamma_{iz}+tD_a\Gamma_{iz}+t^2\Gamma_{ia}\Gamma_{za},\\
    \frac{\Gamma_{ib}(v+b)}{\Gamma_{yb}(v+b)}
      &\longrightarrow \frac{\Gamma_{ia}}{\Gamma_{ya}} .
 \end{aligned}                                                       \tag{3}
$$
第一行来自 $-D_iD_z\log S$，第二行用沿球增量的导数。先缩球再填孔，各处仅需固定分离点的传递。球可能只在 $Q_{R/2}$ 外，在 (1) 用这个略小半径即可。与 (1) 用在旧表的两个外点相比较，(3) 首行除以 $\Gamma_{iz}$ 后，$x,y$ 两式的比为 $1+o(1)$，误差不读 $t$。置 $U_i=\sqrt{\Gamma_{ia}\Gamma_{za}/\Gamma_{iz}}$，则 $U_x/U_y=1+o(1)$，两式分别是
$$
                        1+2 t U_i B(i,z,a)+t^2 U_i^2 .
$$
取 $t=1/U_x$，用 $0\le B\le1$ 即得两式。全程只在每一行的球极限以后选取 $t$ 的大小，无须统一的填孔半径。

## 两近标时

前节不是简单互换内外区域。要在 $x,a$ 不动时交换 $z,w$，可在**内侧的 $a$ 处**装同一枚球。此时由 (1) 在合窗比较内标 $x,b$ 对外标 $z,w$，故
$$
      \frac{\Gamma_{xz}(v+b)}{\Gamma_{xw}(v+b)}
                     =(1+o(1))\frac{\Gamma_{bz}(v+b)}{\Gamma_{bw}(v+b)}
                   \longrightarrow (1+o(1))\frac{\Gamma_{az}}{\Gamma_{aw}}.
$$
箭头中保留行上由倍率给出的相对误差。再用旧表上的 (1)，重复 (3) 的二次式，$U_z=\sqrt{\Gamma_{za}\Gamma_{xa}/\Gamma_{zx}}$ 与 $U_w$ 的比趋一，即得
$$
         B(x,z,a)-B(x,w,a)=o(1),\qquad
    |D_a\log(\Gamma_{xz}/\Gamma_{xw})|\le o(1)\,U_z .                \tag{4}
$$
(2)、(4) 亦允许把移动方向 $a$ 取为相应内区或外区的非负有界紧支体窗。对第二个不等式先按点积分，Cauchy 给写出的整窗上盖，再用 (1) 及 $B\le1$ 得第一个。遇重合点按连续体密度可略过，近对角由二点可积性及 01 删根 (4) 支付。
