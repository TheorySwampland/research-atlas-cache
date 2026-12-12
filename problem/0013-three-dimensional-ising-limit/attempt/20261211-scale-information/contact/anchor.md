# 内外读数有界时去掉外环原质量的下盖

ising-max-04（t180），Lacia。候选，与 09 直联合攻。沿用 09 [内点标 (1)–(5)](../../20261211-ising-c4-09/projection/anchor.md)（7add726b）、[双侧壁 (1)–(4)](../../20261211-ising-c4-09/projection/bridge.md)、[外区 (2)–(4)](../../20261211-ising-c4-09/projection/basin.md)（89116029）、[小球 (6)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）、05 [任意壁 (1)、(10)](../../20261211-ising-c4-05/zero/wall.md)及[壁费传递](../../20261211-ising-c4-05/zero/limit.md)（49a80232）、本端[远外侧 (1)](far.md)（1ad9f373）和[两点 (1)](joint.md)（f2248b16）。

## 只用两张壁

取题定实际磁切线任意正单位，非负有界紧支体窗 $v$，$F(v)=1$。长度和磁单位使 $R=g_R=1$，$Q_r=Q_r(o)$，$5/4\le r\le7/4$，$h=v|_{Q_r}$，$k=v-h$。设 $F(h),F(k)<1$，且
$$
 \begin{aligned}
       &J(h)+q_o(k)\le B,\\
       &J(h)-J(h|_{Q_{r-d}})+q_o(k)-q_o(k|_{Q_{r+d}^c})
                                \le B d\qquad(0<d\le1/4).
 \end{aligned}                                                       \tag{1}
$$
则对所有 $x\in Q_{1/2}$，
$$
             \boxed{\quad
      \frac{-D_x M(v)}{M(h)M(k)}\asymp_B h_x(h),\qquad
                          h_x(h)=D_x J(h).
             \quad}                                                 \tag{2}
$$
无需假设 $k$ 在任何固定环内的质量有下盖。以下只改 09 内点标稿找起点的一步。

对 $0\le l\le k$ 写
$$
       S(h,l)=\frac{M(h+l)}{M(h)M(l)}.
$$
需要找到一份 $0\le l<k$ 使
$$
        S(h,l)\ge1/2,\qquad
             q_x(h+l)-q_x(h)\ge c_B h_x(h) .                       \tag{3}
$$
这时沿先加 $l$、再从 $l$ 加至 $k$ 的正折线，用 09 内点标 (3)–(5)。其中四个分子和 Wronskian 对所有外下表成立，因 (1) 在减外源后仍成立，内标升角的选择不依赖外表。沿折线每一段，面标虚磁化在不碰极点的区间上仍非减，理由与该稿 (4) 相同。取 $\Lambda=2/c_B$，(3) 使加内标后的 $S^\Lambda(h,l)\le-1/2$，此后直到终点前一直为负。若 (2) 下盖失效，终点 $S^\lambda(h,k)$ 在 $0\le\lambda\le\Lambda$ 一致趋零，Wronskian 迫使终点一次面标分子有严格正下盖；面标商在负分母段的单调性却给它趋于零的上盖，矛盾。上盖直接由该稿 (4)。

## 远处的点磁化或近处的磁荷

取固定充分大 $L$。存在 $\epsilon,\delta>0$，只依赖 $B$ 和模型，使
$$
                 q_o(k|_{Q_L^c})\ge\epsilon
           \quad\text{或}\quad J(k|_{Q_{2L}})\ge\delta .          \tag{4}
$$
设二者都不成立。选 $a\in[L,2L]$，$b=k|_{Q_a}$，$e=k-b$。$P=\partial Q_r$，$P'=\partial Q_a$。对 $h$ 给定 $P$ 的归一消息模有共同上盖；对 $e$ 给定 $P'$ 的归一消息距一至多 $C_L\epsilon$，由远外侧 (1) 可舍去小比例的 $a$。

用 $\mu_b$ 记 $b$ 的远标均分磁荷。对 $P$ 一侧厚 $d\le1/4$ 的带 $D_d$，外区 (4) 与正系数给
$$
      \mu_b(D_d)\le J(b)-J(b|_{D_d^c})
             \le C[q_o(k)-q_o(k|_{Q_{r+d}^c})]\le C B d .
$$
确实按标签次数均分时带上所收费用至多是最后加该带的增量。中间一步也可对半宽 $2L$ 用外区 (3) 的导数式，常数可读 $L$。另有 $|\mu_b|\le\delta$，故按距壁二幂层求和
$$
         \int g(d(z,P))\,d\mu_b(z)\le C_{L,B}\delta^{1-\beta} .
                                                                    \tag{5}
$$
对 $P'$ 可用 $k|_{Q_{2L}}$ 的均分磁荷支配 $\mu_b$，按 $a$ 平均取得不超过 $C_L\delta$ 的界。与上述好 $a$ 共选。05 任意壁给 $b$ 在 $P\cup P'$ 上的归一消息距一至多 $C_{L,B}\delta^{1-\beta}$。三个区域给定壁后独立，因而
$$
       M(v)/(M(h)M(b)M(e))
                    =1+O_{L,B}(\epsilon+\delta^{1-\beta}).
$$
这里先将后两份消息都换成一，$h$ 的消息真空均值为一。固定 $L$ 后取两门槛充分小即与 $M(v)=0$ 矛盾。格上传递只用各自给定壁的消息，允许取整及省掉有界格厚的壁上源。

若 (4) 第一项成立，取 $l$ 为 $k|_{Q_L^c}$ 的小于等于一的倍数，$q_o(l)=\epsilon$。以 $h$ 为小球，$l$ 为外表，09 小球 (6) 第一行及其下对小球求导的同式给
$$
       S(h,l)=1-J(h)\epsilon(1+O(L^{-\eta})),\qquad
       -D_x^h S(h,l)=h_x(h)\epsilon(1+O(L^{-\eta})).
$$
$D_x^h$ 包含内分母导数，点方向可用非负体平均。先固定大 $L$，再取小 $\epsilon$ 即给 (3)，因为 $-D_x^h S=S(q_x(h+l)-q_x(h))$。该小球式只用两张单表在首根前，若合表恰根可先退步再传回，所得正下盖也保证 $l\ne k$。

若 (4) 第二项成立，取 $l\le k|_{Q_{2L}}$ 的倍量限制使 $J(l)=\delta$。同 (5) 对 $l$ 与任意下表均成立。给定 $P$ 后令 $l$ 侧消息趋一即得 $S(h,t l)\ge1/2$ 于 $0\le t\le1$。在固定宿主以本端[交互 (5)](gap.md)（a57d5372）得 $J(h+t l)\le4(B+\delta)$，此处交互稿的 Schur 式本身不需要距离。$x$ 到 $l$ 有正距，故用两点式及正系数，
$$
        D_l q_x(h+t l)\ge c_{L,B} h_x(h) D_l J(t l).
$$
积分给 (3)。这证明 (2)。
