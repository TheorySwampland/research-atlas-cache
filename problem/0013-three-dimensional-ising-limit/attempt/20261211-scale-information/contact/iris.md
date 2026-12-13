# 小盒内取二次变分时的近对角误差，外面允许任意多枚根

Lacia，ising-max-04（t180）。候选。接本批[恰根迹 (2)](curvature.md)、[孔 (1)–(5)](hole.md)（6fa2cc58）、09 [孔内多盒 (1)–(3)](../../20261211-ising-c4-09/projection/cavity.md)、[选面 (1)–(3)](../../20261211-ising-c4-09/projection/parity.md)（fe7ce9c6）、[两壁 (1)–(4)](../../20261211-ising-c4-09/projection/bridge.md)（89116029）、[给壁消息 (4)–(7)](../../20261211-ising-c4-09/projection/whitney.md)（80d3a2f5）和 05 [任意壁 (1)、(10)](../../20261211-ising-c4-05/zero/wall.md)、[格极限 (1)–(3)](../../20261211-ising-c4-05/zero/limit.md)（49a80232）。真空隔离用 t13s [相对混合 (2)、(4)](../../20261211-tangent-uniqueness/fk/mixing.md)（176765b9）和[热合并 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)（8ae28ad0）。本页只用一场。

## 陈述

取恰根迹稿 $F(v)=1$。$v$ 在边长 $l$ 的立方网各胞内常值，网外用零补全。取一枚正质量胞 $I$，中心 $x$。$g_s$ 为本场的真空二点根。对任意 $d>0$ 和 $x$ 记
$$
      \tau_s(x)=\min\{1,g_s J(v|_{Q_s(x)})\},\qquad
      K_d(x)=\sum_{s=2^j d,\ j\ge0}(d/s)^\eta g_s\tau_s(x).
$$
$Q_s$ 为最大范数半宽 $s$ 立方。局部恰根取 $\tau_s=1$。存在模型常数 $\eta>0,C<\infty$ 使
$$
   \boxed{\qquad
     0\le \frac{D^2M(v)[v_I,v_I]}{A\pi(I)}
                       \le C |v_I| K_l(x).
       \qquad}                                                       \tag{1}
$$
这里 $|v_I|=v(I)$。$\eta$ 可取小于热合并的幂 $\xi$ 的任一固定正数。保留 $(d/s)^\eta$ 很重要，局部恰根附近的同一枚大荷可以持续任意多层。

## 一枚比网宽还小的体标

以下先证明一项序列结论。$0<d\le l$，$x$ 在正质量格内，$b$ 是 $Q_d(x)$ 上任一非负概率体标，密度至多 $C_0/d^3$。有
$$
 \boxed{\quad
     K_d(x)=o(g_d)\quad\Longrightarrow\quad
     U_b=\frac{D^2 M(v)[b,b]}{-D_b M(v)}=O_{C_0}(K_d(x)).
        \quad}                                                       \tag{2}
$$
设有反面列，取 $r$ 为 $d$ 的二次幂倍数，$r/d\to\infty$，使
$$
         K_d(x)\ll (d/r)^\eta g_r\ll U_b
$$
两次比都趋零。可取中项与 $\sqrt{K_d\min(g_d,U_b)}$ 同阶，因相邻项可比。改用 $x=0,\ r=g_r=1$ 的长度和磁单位，$d$ 仍记改后半宽。此时 $K_d=o(d^\eta)$，$U_b/d^\eta\to\infty$，并且对每个固定 $C_1$，
$$
       \sum_{d\le s\le C_1}^{\rm dyad}
                      s^{-\eta} g_s\tau_s(0)=o(1).
                                                                    \tag{3}
$$
允许各层 $s$ 换成所在档的任意固定倍，因 $J$ 包含单调及 $g$ 的固定倍比较。特别任意固定半宽的内荷趋零。$F(v|_{Q_1^c})<1$ 用真子表严格性。

若 $q_o(v|_{Q_3^c})$ 沿子列有界，在半宽 $3$ 至 $6$ 之间按两壁 (1)–(2) 选面。外表给壁的归一消息有界。内表 $h$ 用 $Q_6$ 中远标均分荷 $\mu$ 定价，$|\mu|=o(1)$。按壁半径平均，$\int g(\operatorname{dist}(z,\text{壁}))\,d\mu(z)=o(1)$ 可与上述选择同时成立，因滑动上幂 $\beta<1$。由任意壁，内表归一消息为 $1+o(1)$，故两消息积的均值为 $1+o(1)$，与合窗恰根矛盾。因此外点趋无穷。

## 起始壁与公共分母

按孔稿取 $a\in[1,2]$，$h=v|_{Q_a}$，$k=v-h$，$Q=1+q_o(k)$。有
$$
        \frac{-D_b M(v)}{M(h)M(k)}\gtrsim Q .
                                                                    \tag{4}
$$
在孔稿的 Whitney 细分中取含原点的胞 $D_0$，边长固定为 $l_*$，使原点到各面的距离至少 $l_*/10$，并保留其余胞的总壁费 $o(1)$。这是对那里的随机平移另加一项固定正比例要求。$V_E$ 表格上给定胞壁并除以本胞配分的消息。先把除 $D_0$ 外的全部内胞和 $k$ 处理完，得到 $D_0$ 边界上的外消息
$$
       W=E_0\left[
        \frac{e^{iX(k)}}{M(k)}\prod_{E\ne D_0}V_E
                       \ \middle|\ \partial D_0\right],
                 \qquad \|W\|_\infty\le C Q .                       \tag{5}
$$
条件式均在实现格上读，上盖取格极限上盖。证明与孔稿 (4) 相同，将 $\prod V_E$ 按 $V_E-1$ 展开，只给实际出现的壁及 $\partial D_0$ 条件化。每项对 $k$ 可用孔内多盒 (3)，取 $C^{1+j}Q$，其余按出现胞的壁费求和。若某一壁需要固定枚小盒覆盖，可改动 $C$。这里对 $W$ 没有绝对积分中先取 $|e^{iX(k)}|$ 的步骤。

## 逐层往内

取嵌套立方 $D_0\supset D_1\supset\cdots\supset D_n$，从 $D_1$ 开始中心为原点，半宽 $s_i$ 逐层约缩一半，$s_1$ 为 $l_*$ 的充分小固定比例，$s_n$ 在 $16d$ 至 $64d$ 间。$s_0=l_*$。可在各层预定半宽的 $[1,1.1]$ 倍内选择，使第 $i$ 层壁同时对两侧相关均分荷有下述费用上盖。记 $u_i=v|_{D_i\setminus D_{i+1}}$，$i<n$，$u_n=v|_{D_n}$。按 $u_i$ 各自的配分归一，给定该层两张壁（末层一张）得消息 $V_i$。则
$$
      \|V_i-1\|_\infty\le e_i,\qquad
      e_i\lesssim\tau_{C s_i}(0),\qquad
      \sum_{i=0}^n s_i^{-\eta}g_{s_i}e_i=o(1).
                                                                    \tag{6}
$$
可用 $e_i=C'\tau_{C s_i}$ 作上盖。确实在半宽 $s_i$ 的候选带内平均，对两侧使用固定的 $v|_{Q_{C s_i}}$ 的均分荷支配，$C$ 固定足够大。距离权的均值至多 $C'g_{s_i}$，故逐壁单独选择即可。$\partial D_0$ 对 $u_0$ 的费用由原 Whitney 选择给 $O(J(v|_{Q_3}))$，可把 $C$ 取大使 $C s_0\ge3$。用 05 任意壁和给壁消息 (5)，再用 (3)。层距的固定倍常数全程不随 $n$ 变。

设
$$
          M_\circ=M(k)\prod_{E\ne D_0} M(v|_E)\prod_{i=0}^n M(u_i).
$$
则 $M(h)M(k)/M_\circ=1+o(1)$，因清除外表后各归一消息的乘积一致在一附近。因此 (4) 对分母 $M_\circ$ 仍成立。令
$$
      W_j=E_0\left[W\prod_{i<j} V_i\ \middle|\ \partial D_j\right]
                        \qquad(0\le j\le n).
$$
在每层有
$$
                 \boxed{\quad \|W_j\|_\infty\lesssim Q/g_{s_j}.\quad} \tag{7}
$$
先由 (5)–(6) 有共同粗界 $C Q$。恰根正好给 $E_0[W\prod_{i\le n}V_i]=0$，故 $|E_0 W_j|\le C Q\sum_{i\ge j} e_i\lesssim Q/g_{s_j}$。对中心化部分，用
$$
             W\prod_{i<j}V_i=W+\sum_{i<j}
                        W(V_i-1)\prod_{a<i}V_a .
$$
首项在 $D_0$ 壁，其余各项的最近壁是 $\partial D_{i+1}$，上确界至多 $C Q e_i$。相对混合给投到 $\partial D_j$ 的中心化模分别至多 $C Q/g_{s_j}$ 及 $C Q e_i g_{s_i}/g_{s_j}$；只隔固定倍或同一壁用粗界。加总用 (6)。仅按 (5) 一直付 $C Q$ 会在小半径多出一个 $g_{s_j}$。

## 中心化两点只用最近的壁

置 $B=X(b)^2-G(b,b)$。真空下对离原点至少 $s\ge 8d$ 的外读数 $Z$，有
$$
          |E_0[B Z]|\lesssim (d/s)^\xi g_s^2\|Z\|_\infty .         \tag{8}
$$
按热合并 (3) 在 $s$ 单位读并对 $b$ 两次平均。固定倍数未够用该式时直接用 $E_0|B|\le C g_d^2$。实现格允许先把很近的标对去管，代价由 Wick 二点上盖、$b$ 的密度和近对角可积性处理，故也适用于随格变化的有界外读数。

因 $M(v)=0$，$-D^2M(v)[b,b]/M_\circ$ 等于 $B$ 对归一化总消息的配对。在最内盒保留原指数 $Z_n=e^{iX(u_n)}/M(u_n)$。按出现的最内非平凡因子作精确展开，得到
$$
     E_0[B W]
        +\sum_{i<n} E_0[B (V_i-1)W_i]
        +E_0[B(Z_n-1)W_n] .                                       \tag{9}
$$
用最近邻条件独立，$\partial D_i$ 可同时作为 $W_i$ 和 $V_i$ 的已知条件。由 (5)、(7)、(8)，前两项合计模至多
$$
       C Q\left[d^\xi+
                \sum_{i<n}(d/s_i)^\xi g_{s_i} e_i\right]=o(Q d^\eta).
$$
对末项，$u_n$ 在 $Q_{64d}$，且 $d\le l$。任一相交网格胞都至少有 $c d^3$ 体积在 $Q_{70d}$ 中，因此
$$
        \|u_n\|_\infty\lesssim d^{-3}v(Q_{70d}),\qquad
        \|X(u_n)\|_2\lesssim g_d v(Q_{70d})\lesssim\tau_{70d}.
$$
第二式用 (3) 使该档截顶未生效。于是 $\|Z_n-1\|_2\lesssim\tau_{70d}$，$\|B\|_2\lesssim g_d^2$。按 (7) 及 (3)，末项亦为 $o(Q d^\eta)$。与 (4) 相除，违反 $U_b/d^\eta\to\infty$，得 (2)。

以上配对先对每行有限层和有限 Whitney 子族取格极限。忽略各壁上的有界格厚，误差按固定行二次矩趋零。穷尽子族时 $\sum_E(1-M(v|_E))\le G(h,h)/2$，分母乘积为正，绝对展开由总壁费控制，体标按 Wick 高矩传递。恰根的零均值在此两次极限后成立；若先在有限子族算 (7)，均值的右边另加总消息均值的模，该项先在固定行送零，再用行间上盖。全程无需同时在格上选中恰根。

## 取回整格

若 (1) 失败，以 $b$ 为 $I$ 的均匀概率作反面列。由 (2) 只需处理 $U_b/g_l\to\infty$。记 $\bar\alpha=\pi(I)/|v_I|$。由 09 [格上局部权 (1) 的证明](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b），$\alpha\asymp\bar\alpha$ 在整格成立，仅用密度上盖和共同外标。故 $U_b$ 与 $\bar\alpha$ 乘[恰根距离 (5)](curvature.md)在 $I^2$ 的均值同阶。

把 $I$ 等分成 $m^3$ 小方体。按面邻接的路径和距离三角式，任意两胞间的平均距离至多 $3m$ 乘相邻胞或同一胞间平均距离的最大值。对中介点各自取胞内独立均匀概率即可。故存在一处单胞或两枚邻胞的均匀概率 $b'$，使 $U_{b'}\gtrsim U_b/m$。取 $d=2l/m$，以其中一胞的中心为所用 $x$。使 $m\to\infty$ 足够慢便有 $U_{b'}/g_d\to\infty$。但 $K_d(x)=o(g_d)$，因对每个固定 $j$ 由原格的密度上盖 $C/(l^3g_l)$ 有 $\tau_{2^j d}\to0$（真空二点型和根前正分式即可），其余档有几何尾。于是与 (2) 矛盾。最后乘回 $|v_I|$ 即得 (1)。
