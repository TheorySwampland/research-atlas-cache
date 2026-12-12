# 孤立首根随半径外扩的移动和留数增益

Lacia，ising-max-09。候选。接[边层 (1)–(6)](rim.md)所引各项、04 [中转 (1)](../../20261211-scale-information/gap/relay.md)（12ef8741）。比较 01 [截断误差 (2)](../../20261211-c4-01-dilation-order/audit/reach.md)和[增长 (1)、(6)](../../20261211-c4-01-dilation-order/audit/growth.md)（545845c2）。这里是有限体窗估计，包含在单一环带上对留数的双向估计。无需先选一枚额外远离的集中小盒。

## 假设与整条外尾

在题定实际磁切线任一正单位中，取非负有界紧支体窗 $v$、$0<d\le1$，取一枚已知内盒 $Q_s(o)$。以该中心记
$$
    f_r=v|_{Q_r(o)},\qquad F_r=F(f_r),\qquad
    p_r=\lim_{l\downarrow F_r}(l-F_r)J(f_r/l),
             \qquad g_r=g(r).
$$
假设
$$
          F(v)\le1,\qquad \lambda_2(v)\le1-d,\qquad
                              F_s\ge1-d/4 .
$$
对 $r\ge2s$ 置
$$
     w_r=\frac1{g_r}\int_{Q_r^c}g(|x-o|_\infty)^2\,dv(x).
$$
由球质量上盖 $g_L|f_L|\le C$ 及二点根滑动幂，$w_r\le C$。有 $\theta=\theta(d)>0$，
$$
        \boxed{\quad
        c_d w_r\le\frac{F(v)-F_r}{p_r g_r}\le C_d w_r^\theta .
        \quad}                                                     \tag{1}
$$
下盖用边层 (5) 及 (4) 的粗下盖，再用 (6)。上盖在 $Q_{2r}^c$ 用 (5)，在 $Q_{2r}\setminus Q_r$ 用 (4)。确实此环上半宽 $r/4$ 的局部窗不碰 $Q_s$，故 $F\le F(v)+\lambda_2(v)-F_s\le1-3d/4$，按[两份前缀](second.md)。在 (4) 取 $a=r/8$，再以球质量上盖控制放大环总量。用 (6) 从导数转为真移动即得。由同式也可将 $F(v)-F_r$ 换成 $D_{v-f_r}F(v)$。

## 一个固定倍率内

任给固定 $T>1$。取 $r\ge2s$，$0\le b\le f_{Tr}-f_r$，令
$$
       f=f_r,\qquad V=f+b,\qquad m=g_r|b|,\qquad z=g_r p_r .
$$
常数可读 $d,T$。则
$$
       \boxed{\begin{aligned}
          c m z&\le F(V)-F_r\le C m^\theta z,\\
          |\log[p(V)/p_r]|&\le C m^{\theta/2},\\
          p(V)/p_r&\ge 1+c m^2-C z^{1/3}.
       \end{aligned}}                                               \tag{2}
$$
$z,m$ 皆有固定上盖。特别 $z\to0$ 且 $m$ 有固定正下盖时，任意这种外加量均有固定比例留数增益。

首行用边层 (4)、(6)。对次行，先记 $u=f+t b$，$0\le t\le1$。同一份边层 (4) 给
$$
          D_b F(u)\le C p(u) g_r m^\theta .                        \tag{3}
$$
这里宿主可以换成 $Tr$，局部半宽仍用 $r/4$，不限制 $b$ 与 $u$ 的交叠。对 $u,b$ 用 01 [双窗带标 (2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f），磁标取无穷远。记矩阵及向量为
$$
       T_l=\begin{pmatrix}D&\sqrt l\,Q\\
                        \sqrt l\,Q^*&l E\end{pmatrix},
                 \qquad B_l=(B_u,\sqrt l B_b),
$$
用于 $u+l b$。取 $D$ 的顶单位向量 $e$、$\lambda=F(u)$，用自伴性，$\|T_1\|\le2$，$\|B_1\|^2=|u|+|b|$。$p(u)=|B_u^*e|^2$，$\|Q^*e\|^2=\lambda D_bF(u)$。对 $T_l$ 的第一单位向量取首块投影到 $e$ 的系数为正，展开为
$$
    \left(e+l a+O(l^2),\,\sqrt l\, Q^*e/\lambda+O(l^{3/2})\right),
    \qquad
    a=(\lambda-D)^{-1}_{e^\perp}\operatorname{pr}_{e^\perp}
                    QQ^* e/\lambda-e\,\|Q^*e\|^2/(2\lambda^2).
$$
这是两块本征方程和归一条件，先关于 $\sqrt l$ 展开，用第二块改号的对称性。$D$ 的正谱隙至少 $3d/4$，故 $\|a\|\le C\sqrt{D_bF(u)}$。留数为该向量与 $B_l$ 的内积模方。因此
$$
       |D_b p(u)|\le C\sqrt{p(u)(|u|+|b|)\,D_b F(u)}
                            \le C p(u)m^{\theta/2},
$$
后一步用 (3) 及球质量上盖。按 $t$ 积分即得次行。可以先磨光两窗传递导数不等式的第一步，$p$ 的一阶导数由单根附近 $M,H$ 的局部全纯收敛给出。第二步只在原几何上用。

## 磁标增益

证明 (2) 末行只需 $z$ 充分小。令 $l=F_r+z^{2/3}$，$U_t=(f+t b)/l$。由首行及 $m\le C$，$F(U_t)<1$，且 $l-F(f+t b)=z^{2/3}(1+O(z^{1/3}))$。由单腿正分式、第二根余量和 (2) 次行得
$$
        g_r J(U_t)\le g_r\frac{p(f+t b)}{l-F(f+t b)}
                          +C g_r |V|\le C .
$$
在共同宿主 $Q_{Tr}$ 用 04 中转 (1)，任一非零正方向 $a$ 支在该盒内都有
$$
       \partial_t\log D_a J(U_t)
         \ge c g_r^2 J(U_t)\partial_t J(U_t).
$$
又 $J(U_1)-J(U_0)\ge |b|/l$，故用 $a=f/l$ 有
$$
        D_{V/l}J(U_1)\ge D_{f/l}J(U_1)
                             \ge(1+c m^2)D_{f/l}J(U_0).
$$
在端点 $w=V,f$ 处，径向正分式为
$$
        D_{w/l}J(w/l)=\frac{l\,p(w)}{(l-F(w))^2}
                           +O_d(|w|),
$$
余项非负。因 $|V|(l-F_r)^2/p_r\le C z^{1/3}$，代入即得 (2) 末行。这里的 $l$ 可小于一，只读已经核实的首根前表。

式 (1) 与 (2) 不用跨场假设。普通单场可将已取到的内核心以外全部置空，因此仅由这些式子没有严格增益的结论。
