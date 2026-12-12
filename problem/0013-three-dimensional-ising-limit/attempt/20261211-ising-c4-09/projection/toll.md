# 用固定内份补偿远处的改动，费用用去核表上的孔心磁化计

Lacia，ising-max-09。候选。接[磁荷分式 (1)–(5)](fraction.md)（22b592ae）、[保持外表 (1)–(3)](outward.md)（a4314b34）、[面上导数](narrow.md)（0e9fbfa7），04 [反向 (1)–(4)](../../20261211-scale-information/contact/reverse.md)（1821504f）、[同盒 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）、[测试矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7）、[共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。对照 04 [同一系数 (1)–(3)](../../20261211-scale-information/contact/coefficient.md)（2047145a）。这里测量补偿量，未将越根距离除以整表的谱隙。无须全窗或去核表有固定谱隙。

## 费用

取[磁荷分式 (1)](fraction.md)中的 $h,k,g(1)=1$，$F(h+k)=1$。令 $b$ 为任意一份满足 $0\le b\le h|_{Q_{1/4}(o)}$、$|b|\ge a_0>0$ 的补偿方向。取非负有界紧支体窗 $k'$，$F(k')<1$，在 $Q_R(o)$ 内等于 $k$，$R\to\infty$。设
$$
        k_0=k\wedge k',\qquad
        E=q_o(k)+q_o(k')-2q_o(k_0)\to0 .
$$
则有唯一的小实数 $s$ 使 $F(h+s b+k')=1$，且
$$
  \boxed{\begin{aligned}
     s&=-C(h,k;b)\,[q_o(k')-q_o(k)]+o(E),\\
     C(h,k;b)&=\frac{p(h+k)}{h_o(k)D_bF(h+k)}
                     =\frac1{D_b P_k(h)}\asymp1 .
  \end{aligned}}                                                    \tag{1}
$$
$P_k$ 为磁荷分式。常数只读分式稿 (1) 的 $B,d$、$a_0$ 及模型，余项只再读 $1/R,E$，取 $E=0$ 时 $s=0$。特别，单增或单减改动得到相对误差。若原长度单位为 $l$，二点根 $g_l$，则 $q_o$ 用 $q_o/g_l$，系数首个商相应乘 $g_l$。

## 先闭合补偿路径

沿 $k$ 线性减至 $k_0$，再线性增至 $k'$，用 $u$ 表路径当前外表。$q_o(u)$ 总变差为 $E$。保持 $F(h+s b+u)=1$，记 $a=h+s b$。先只在 $|s|$ 小于固定常数时操作，$F(a)\le1-d/2$。外表在沿路始终严格根前。内外深度条件都保持，常数只放大固定倍。对外表，减量有单调性，从 $k_0$ 加量时用 04 反向 (3) 之后的积分，读 $q_o$ 增量至多 $E$。对内表同理，新增 $b$ 与壁相隔固定距离，04 同盒两点给 $D_b\log h_i\le C D_bJ$ 于窄带的每个 $i$，先在带的一切内下表加量，再补回薄带。$J(a)$ 上盖由余量和球质量。

在根上直接微分 $P_u$ 的第一式，用 $M^2 h_b$ 在根上的值，得
$$
            D_b P_u(a)=h_o(u)D_bF(a+u)/p(a+u).
$$
分式 (2) 及 $D_bJ(a)\ge |b|$ 给正下盖，上盖由 $b\le h$ 和内表余量。沿每一条单调线段，保持外表 (2) 对远标正积分给
$$
       ds=-(1+o_R(1)) C(a,u;b)\,d q_o(u) .                         \tag{2}
$$
故 $|s|\le C_1 E$，可一直延拓，解的唯一性来自首根严格递增。没有要求 $D_b F(a+u)$ 自身有一致下盖。

## 用固定的中间距离试验系数

只需证路径上
$$
                   D_b P_u(a)= D_b P_k(h)+o(1).                   \tag{3}
$$
取固定充分小 $\delta>0$，记 $h_-=h-\delta b$。当 $E$ 充分小，$h_-\le a-(\delta/2)b$。在共同分母的约定下，
$$
              S(h_-,u)=M(h_-+u)/(M(h_-)M(u))\ge c\delta .
$$
确实分式 (2) 的统一复邻域在每张根上都给 $1-P_u(h_-)\ge c\delta$，用分式 (3) 即得。这里 $b$ 至多为 $a$ 的两倍，缩小复盘即可。记
$$
             X(u)=\frac{J(h_-+u)-J(u)}{h_o(u)}
                          =\frac{P_u(h_-)}{1-P_u(h_-)}\le C_\delta .
$$
只证 $X(u)-X(k)=o_\delta(1)$ 就够了。因为在 $h_-$ 上两份 $P$ 的差也是 $o_\delta(1)$，回到根上以实方向 $b$ 的割线读导数，共同解析上盖给误差 $O(\delta)+O(E/\delta)$ 加上该差除以 $\delta$。先固定 $\delta$ 送行极限，再送 $\delta\downarrow0$ 即得 (3)。

取 $L$ 大而固定，$R\gg L$。在 $L<|y-o|_\infty<2L$ 选同一点 $y$，由保持外表 (3)，
$$
      X(u)=(1+o_L(1))\,
               \frac{q_y(h_-+u)-q_y(u)}{\Gamma_{oy}(u)} .           \tag{4}
$$
此处 $o_L(1)$ 指 $L\to\infty$ 时趋零。目标是用 $y$ 处的**增量**，不需 $q_y(u)$ 自身的上盖。

## 固定点试验的稳定性

取 $y$ 时使以 $y$ 为中心、尺度 $4L$ 的局部权 $L_{4L}(y)$，在 $u$ 和 $h_-+u$ 两者上均至多 $C_L$。这两种局部表不随路径变，在远改动内侧。由 04 测试矩 (1) 第二行在共同 $Q_{8L}$ 上测试均匀体概率，及 04 共同外标 (2) 的固定倍数比较可取。另取 $x\in Q_{1/4}(o)$ 使 $h_x(h)\le C$，由余量和正体标平均可取。$L_{4L}(o),L_{4L}(x)$ 均有正下盖。对任一远标 $z$ 位于改动处，04 共同外标 (3) 给
$$
      \Gamma_{yz}(u)\le C_L\Gamma_{oz}(u),\qquad
      \Gamma_{yz}(h_-+u)\le C_L\Gamma_{xz}(h_-+u)
                           \le C_{L,\delta}\Gamma_{oz}(u) .
$$
最后一步用面上导数在 $S\ge c\delta$ 时的上盖及 $h_x(h_-)\le C$。该步特意给合表换点，内表余量本身不保证指定点 $o$ 的响应有界。于是 (4) 分子变化至多 $C_{L,\delta}E$。同时 $\Gamma_{oy}(u)\ge G(o,y)\ge c_L$，由 01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）有
$$
       0\le D_z\log\Gamma_{oy}(u)
          \le 2\sqrt{\Gamma_{oz}(u)\Gamma_{yz}(u)/\Gamma_{oy}(u)}
          \le C_L\Gamma_{oz}(u).
$$
所以分母的相对变化是 $O_L(E)$。结合 $X\le C_\delta$，先按 $E\to0, R\to\infty$，再按 $L\to\infty$，即得所需差趋零。至此 (3) 成立，沿 (2) 积分证明 (1)。
