# 用薄带内的强正实场消去不命中的权重

Lacia，ising-max-09。候选。接[长环带 (1)–(4)](corridor.md)、[薄带 (1)–(6)](slab.md)、[两组体标 (1)–(7)](sector.md)。另用本端[实场屏 (4) 的两端赔率](../arbor/screen.md)（d09b7da1，所引 t13s 176765b9）、[实部 (2)](../coefficient/minimum.md)（f7149bd0）、05 [复协方差 (1)、(3)–(5)](../../20261211-ising-c4-05/zero/modulus.md)（695786a6）。模型为题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线及其正倍数。

## 一段的结论

设 $F(v)<1$，非负有界紧支体窗。用[长环带稿](corridor.md)的条件，$[a,b]$ 上 $g_s J(u_s),q_o(k_s)/g_s\le B$，每个倍段上 $S_l\ge1/B$ 的相对长度至少四分之三，$B$ 固定。则
$$
 \boxed{\quad
    \frac{\Gamma_{xz}(v)\Gamma_{yw}(v)}
         {\Gamma_{xw}(v)\Gamma_{yz}(v)}
                          =1+o_B(1)
       \quad\left(x,y\in Q_a(o),\ z,w\notin Q_b(o),\ b/a\to\infty\right).
          \quad}                                                   \tag{1}
$$
无须任何一个排名有隙。同一极限可将 $w$ 送往无穷远，换作 $h_x/h_y$ 的比较。又有
$$
           \frac{h_x(v)}{h_y(v)}
                    =(1+o_B(1))\frac{h_x(u_b)}{h_y(u_b)} .           \tag{2}
$$
非负窗取代各点亦可，先交叉相乘再积分。$h_x=D_xJ$。

## 真端点的相对屏蔽

采用[薄带稿](slab.md)的单位和记号。取 $h=u_{l-\epsilon},\ k=k_{l+\epsilon}$，$v^0=h+k$，$p$ 为无源薄带中央一半的均匀体概率。令 $j$ 表真外端 $z$ 或所选任一外组圈标，$x$ 是真内端。对 $H\to+\infty$，有
$$
         \left|\frac{\Gamma_{xj}(v^0-\mathrm i H p)}
                            {\Gamma_{xj}(v)}\right|
                                        \le o_{B,\epsilon}(1),      \tag{3}
$$
上盖对全部这些 $j$ 和各行一致。左侧的角变量减 $\mathrm i H p$ 即加正实场。**先取每份固定窗的格极限，再送 $H$**。

在 $p$ 两侧分别取完整立方壁，壁和角源、壁和实场之间留宽度 $c\epsilon$。令 $E_H$ 是只有 $H p$ 实场的平均。在实现格上将 $e^{\mathrm i X(h)}$、$e^{\mathrm i X(k)}$ 分别条件于自己的壁并除以零场 $M(h),M(k)$，得到 $U,V$。两壁图样的联合分布相对于各自边际乘积的密度距一至多 $\eta(H)$，$\eta(H)\to0$，见[实场屏的证明](../arbor/screen.md)及[反方向](../arbor/inner.md)（5c530a63）。这里固定了 $\epsilon$，可先令 $H=C_\epsilon N^4$，用格半宽的固定小倍除以 $N$ 作实场粗胞，横截面 $C_\epsilon N^2$ 因子被指数吸收。粗胞须足够大，故不交换两个极限。给定壁后仍用零场条件函数，且内外条件独立。由[一侧壁 (1)](surface.md)、[外区 (1)](basin.md)（407ca0dc、89116029）两函数上确界至多 $C_{B,\epsilon}$。因为有真间距，深度上盖由 $J(h)$ 和 $q_o(k)$ 的上盖直接得到。

写
$$
     R=E_H(UV)
        =\frac{M(h+k-\mathrm i H p)}{M(-\mathrm i H p)M(h)M(k)},
      \qquad l_x=h_x(h),\quad l_j=\Gamma_{oj}(k).
$$
取四个读数
$$
     R_{uv}=(1+u l_x^{-1}D_x^h)(1+v l_j^{-1}D_j^k)R,\qquad
                                        u,v\in\{0,1\}.
$$
这里 $u,v$ 仅为二值系数，导数不动 $l_x,l_j$，要动两侧分母。四读数组成的二阶行列式绝对值至多 $C_{B,\epsilon}\eta(H)$。

说明导数传递。按[内标 (3)–(4)](anchor.md)（7add726b）和 04 [外标 (3)–(4)](../../20261211-scale-information/contact/reverse.md)（1821504f）同一真实小球法，先在 $x,j$ 各开小孔，在更小球内放非负平滑表，分别使内表 $J$ 或外表 $q_o$ 增加一。每个半边都在自己的首根前，有 $B+1$ 型读数上盖、固定壁间距。四种选择用同一双壁和实场，所以各个读数为两个单壁均值之积加 $O_{B,\epsilon}(\eta(H))$，给行列式上盖。缩球极限恰给所写四式。具体地每次[小球 (6)](jump.md)（81d5246e）使半边归一因子的变动成为 $1+D_x^h/l_x$ 或 $1+D_j^k/l_j$。联合分子的线性展开可同时用两张互离的球壁。以格消息 $1+\mathrm i J(\text{球})B+E$ 代入，除半边的配分比后，误差 $\|E\|$ 趋零，因固定孔时 $J(\text{球})$ 除配分比有有限极限。其余角因子模为一，实权对固定 $H$ 在格上有一致一次矩。球壁以外的 $B$ 用条件平均还原为中心磁点，各读数只含分离的两点，实权由指数矩传递。也可在每份试验中先固定一球再取另一球极限。最后填回小孔，用原密度有界及分离点传递。没有要求整表在加球后仍位于首根前。

因 $|R|\ge S_l\ge1/B$，见实部 (2) 及删带单调，从行列式展开得
$$
       \big|R_{00}R_{11}-R_{10}R_{01}\big|
             =\frac{|R|^2|\Gamma_{xj}(v^0-\mathrm i H p)|}{l_x l_j}.
$$
又 $\Gamma_{xj}(v)\ge\Gamma_{xj}(h+k)\gtrsim_{B,\epsilon} l_x l_j$。确实取两壁之间一枚点 $i$，其局部 $L_1$ 有上盖，因为可缩到空盒。用 04 共同外标 (3) 在 $h+k$ 把 $x$ 换成 $i$，$L_1(x;h+k)\gtrsim l_x$ 由局部权包含单调性和内荷有界。再用 $\Gamma_{ij}(h+k)\ge\Gamma_{ij}(k)\asymp_{B,\epsilon}\Gamma_{oj}(k)$，最后是同一外标在两个空内点的比较。得 (3)。

## 延拓并去掉空带

若 (1) 有反证列，舍去两端任意必要的固定倍率，按两组体标稿先固定齐次子列和每对的 $K_*$，再选中间薄带。对于
$$
         t\longmapsto
           R_j(t)=\Gamma_{xj}(v^0+t p)/\Gamma_{xj}(v),
$$
在条带 $|\Re t|<t_\epsilon$ 有不依赖行和 $j$ 的上盖。用 05 复协方差 (1) 取角上盖 $v^0+t_\epsilon p$，再用薄带 (2)。分母配分在该条带无零，由 $|v^0+(\Re t)p|\le v^0+t_\epsilon p$ 的角域无零及 05 模平方 (3)。在固定切线上也可以非负小体标先作积分再取分离点。故 $R_z$ 和外组 $R_j$ 的平均都是正规族。对角选 $D_0$ 和两个函数的极限，由[两组体标 (7)](sector.md)
$$
                R_z(t)-K_*^{-1}\operatorname{Av}_+ R_j(t)
                               \longrightarrow D_0
$$
在正实开段成立，故沿所选子列在全条带成立。取 $t=-\mathrm i H$，用 (3) 送 $H\to+\infty$，得 $D_0=0$。于是 $1-1/K_*\le C_B\epsilon$。原 $K_*$ 与 $\epsilon$ 无关，故 $K_*=1$。对四种配对同时应用，取任一前后两圈的体标 $i,j$，四个 $K_{ij}$ 的交叉比恰为 (1) 左侧，得到矛盾。

最后取一枚半径 $s=\sqrt{ab}$ 的中间体标 $i$。在 $v$ 及 $u_b$ 上均用 (1) 和送远，$h_x/h_y\sim\Gamma_{xi}/\Gamma_{yi}$。把 $v-u_b$ 加回时直接用最外面未必有有界 $\int h\,dv$。以下利用一张好面的双窗算子，单次处理整份外表。

取 $b/4\le l\le b/2$ 的一张好面，同时满足[两壁 (2)](bridge.md) 及 $S_l\ge1/B$。记 $h=u_l$。对 $j=x,y,i$，
$$
            q_j(v)-q_j(h)\le C_B g_l h_j(h) .
$$
这是[内标 (3)–(4)](anchor.md) 取空面标、平移参数一的上盖，$S_l$ 除回。那里的磁荷增一给壁证明只需两块的界和深度，原表无需恰根；亦可直接用 04 [穿源壁导数 (4)](../../20261211-scale-information/contact/inside.md)（56995737）与外侧有界消息相乘。沿 $v-h$ 积分 01 删根 (4)，Cauchy 给
$$
 0\le\sqrt{\Gamma_{xi}(v)}-\sqrt{\Gamma_{xi}(h)}
       \le\sqrt{(q_x(v)-q_x(h))(q_i(v)-q_i(h))}
       \lesssim_B g_l\sqrt{h_x(h)h_i(h)} .
$$
由长环带 (4) 及该稿 $L_t$ 的分段比较，右端除以 $\sqrt{\Gamma_{xi}(v)}$ 至多 $C_B e(s,l)\to0$。这里可将 $l$ 用略小的固定倍代替以留一层，(1) 的内荷上盖和 04 一层估计只付固定倍。$u_b$ 在 $h$ 和 $v$ 之间，$y$ 同证，得 (2)。
