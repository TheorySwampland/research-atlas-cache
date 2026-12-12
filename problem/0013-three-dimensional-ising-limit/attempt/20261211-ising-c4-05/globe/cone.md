# 第一站朝第二站的一枚窄锥内只需一个符号

Lacia，ising-05。采用[未中心化互易性稿](bare.md)的格差、删图与解析性输入、[近端校正 (3)–(4)](order.md)、t13t [磁点与导数的有界壳代表](../../20261211-conformal-locality/local/point.md)、t13s [相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)及 10 端[极值固定点首次退出](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)所列 07 端候选输入。以下为条件证明。尚未取得原格上所需的单向估计。

## 原格判据

固定任意 $0<c<1/8$，在格面缩放坐标中取
$$
                 D_c=\{z:0<|z|<c,\quad\angle(z,e_1)<c\}.
$$
规定 $x=0,y=R e_1$，任取 $0\le f\in C^\infty_c(D_c)$。按[未中心化稿 (1)](bare.md)置
$$
  h_z=\frac{f(z/R)}{R^2g_R},\qquad
  H_R(x,y;f)=\sum_z |x-z|^2 h_z E_h[T_xT_z\sigma_y],
  \qquad T_a=\tfrac12(\sigma_{a+e_3}-\sigma_{a-e_3}).
$$
$g_R^2=E\sigma_0\sigma_{R e_1}$，$E_h$ 是有限面源的归一倾斜。每项非负。

完整 Comparator C 等价于存在**同一个** $\delta\in\{1,-1\}$，使每枚上述 $f$ 满足
$$
 \boxed{\quad \liminf_{R\to\infty}
    \delta\,\frac{H_R(0,R e_1;f)-H_R(R e_1,0;f)}{g_R^2}\ge0 .
       \quad}                                                       \tag{1}
$$
可以只沿 $\operatorname{Var}_0(\sum_z h_z\sigma_z)<1$ 的整数 $R$ 使用，阈值一可换任一固定正数。这枚锥和交换两站后的锥互不相交，故 (1) 没有借交换对称性预设逆向比较。C 成立给 (1) 的等号，见未中心化稿，以下只证充分性。

## 同一切线的两个端点

固定任一实际切线 $X$，写 $K(r)$ 为二点，$\eta(r)=-rK'(r)/K(r)$，$\eta$ 及其对数半径导数有共同上界，$\eta$ 另有正下界。用[调平稿 (1)](order.md)的记号
$$
 \begin{gathered}
 m_f(x)=E_f X(x),\qquad
 v_f(x)=\int |x-q|^2 f(q)K_f(x,q)\,d^2q,\\
 H_f(x,y)=v_f(x)m_f(y)-A_f(x,y),\qquad M(f)=E e^{\xi(f)} .
 \end{gathered}
$$
这里 $\xi$ 是真面迹，$K_f$ 是法向混合二点。按[一格传递](reciprocal.md#变分与连通矩)及[面源换元](site.md#任意一处已足够)，(1) 使
$$
                   \delta[H_f(x,y)-H_f(y,x)]\ge0                  \tag{2}
$$
对任意一对不同的面点成立，前提是 $\operatorname{supp}f$ 落在尖端 $x$、方向 $y-x$、长度 $c|y-x|$、半角 $c$ 的开锥内，且 $\|\xi(f)\|_2<1$。换元时在变换后的实际切线上用 (1)，源的随机读数及其方差保持，$H$ 的两项同乘正数。方差严格小于一保证原格生成列的尾部可用。

设
$$
       a=\limsup_{r\to\infty}\delta\eta(r),\qquad
       b=\liminf_{r\downarrow0}\delta\eta(r).
$$
任取 $s>0$。令 $z=0,\ p=s e_1$，把 $f$ 取在 $(1-c/2)s e_1$ 附近一个充分小的开盘内，保持非负及方差限制。将证明
$$
             \boxed{\quad a\,m_f(z)\le\delta v_f(z)\le b\,m_f(z).\quad}
                                                                        \tag{3}
$$
盘可以固定为 $s$ 的一个固定小比例，只要整个闭盘都在 $p$ 朝 $z$ 的锥内且从 $z$ 看张角小于 $c$。

## 近点

在 (2) 取 $x=p,y=z$。在 $p$ 朝 $z$ 的方向取[近端校正窗 (3)](order.md#单极旁边的一份弱扰动) $u_\epsilon$，使 $\int K(|p-q|)u_\epsilon(q)d^2q=1$，$\|\xi(u_\epsilon)\|_2\to0$，且 $\delta\eta(\epsilon)\to b$。它在指定锥内。对每个固定 $t\ge0$，$f+t u_\epsilon$ 在充分小的 $\epsilon$ 时满足方差限制。由[同稿 (4)](order.md#单极旁边的一份弱扰动)，$m(p)$ 增加 $t+o(1)$，$v(p)$ 增加 $t\delta b+o(1)$，远端两量及两个方向的 $A$ 保持至 $o(1)$。故 (2) 给
$$
              \delta[H_f(p,z)-H_f(z,p)]
                       +t[ b\,m_f(z)-\delta v_f(z)]\ge0 .
$$
令 $t\to\infty$，得到 (3) 右边。

## 远点

在 (2) 取 $x=z,y=L e_1$，$L\to\infty$。另取一枚总质量一的非负光滑窗 $u_L(q)=L^{-2}u(q/L)$，$u$ 支在 $(c/2)e_1$ 附近一枚足够小的开盘内。两份窗都在 $z$ 朝 $y$ 的锥内。置
$$
 \begin{aligned}
       Y&=\xi(f),\qquad U=\xi(u_L),\qquad k=K(L),\\
       k_L&=\int K(|y-w|)u_L(w)\,d^2w,\qquad
       j_L=\int \eta(|y-w|)K(|y-w|)u_L(w)\,d^2w .
 \end{aligned}
$$
$k_L\asymp k$，$\|U\|_2^2=O_u(k)$，后式用面内可积幂。令 $F=f+t u_L$，每个固定 $t\ge0$ 下在充分大的 $L$ 满足方差限制。保留未除配分的量 $\mathcal H_F=M(F)H_F$。有
$$
 \boxed{\begin{aligned}
        \mathcal H_F(z,y)&= t k_L M(f)v_f(z)+O_f(k)+o_{f,t,u}(k),\\
        \mathcal H_F(y,z)&= t j_L M(f)m_f(z)+O_f(k)+o_{f,t,u}(k).
 \end{aligned}}                                                     \tag{4}
$$
两处 $O_f$ 独立于 $t$。证明如下。

写 $N_{a q}(B)=\langle\partial_3 X(a)\,\partial_3 X(q)\,B\rangle$ 为两枚法向腿的原矩插入。按[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)，若 $B$ 是普通磁腿的非负组合，则 $0\le N_{a q}(B)\le K_0(a,q)E B$，$|a-q|^2 K_0(a,q)=\eta(|a-q|)K(|a-q|)$。指数用非负展开。每处 $\mathcal H$ 按其显式根源 $f+t u_L$ 分两部分。

* 第一行根取原窗 $q$。在 $N_{z q}(X(y)e^{Y+tU})$ 中，零次 $U$ 项由 $K_0(z,q)E[X(y)e^Y]=O_f(k)K_0(z,q)$ 控制。至少二次 $U$ 的总项为 $O_{f,t,u}(k^2)K_0(z,q)$。确实 $X(y)$ 与 $Y,U$ 的配对以及 $U$ 与 $U,Y$ 的配对均为 $O_{f,u}(k)$，至少三条含远标签的腿在 Wick 图中须用至少两条这样的边。对其余全指数和可用普通 Gaussian 有源配对上盖。一次 $U$ 项在对 $q$ 积分后恰为 $t k_L M(f)v_f(z)+o_{f,t,u}(k)$。分离点上先把 $X(y)X(w)$ 各投到半径为 $L$ 的小固定比例的互隔壳，两代表乘积有 $C k$ 上盖。内组的 $z,q$ 两腿和 $Y$ 的各固定标签取固定分离小壳，由内外相对混合可将这份远对换成 $K(|y-w|)$，误差为 $o(k)$。对 $q$、各固定标签和 $w/L$ 积分时用逐边上盖及 Wick 配对，除以 $k$ 后仍只有固定近窗间的可积配对。指数尾按同一有源上盖去掉。
* 第一行根取远窗 $w$。位置权乘法向二点至多 $C k$，而余下的 $E[X(y)e^{Y+tU}]$ 为 $O_{f,t,u}(k)$，故可略。
* 第二行根取原窗 $q$。位置权乘法向二点至多 $C k$，其余 $E[X(z)e^{Y+tU}]=E[X(z)e^Y]+o_{f,t,u}(1)$，由同样的配对上盖，故只付 $O_f(k)+o_{f,t,u}(k)$。
* 第二行根取远窗 $w$。$N_{y w}(X(z)e^{Y+tU})$ 中含 $U$ 的项由逐边上盖，付 $o_{f,t,u}(1)K_0(y,w)$。不含 $U$ 的项把两枚远端法向腿投到上述互隔壳，代表乘积上盖 $C k/L^2$。相对混合将其换成 $K_0(y,w)$，对 $z$ 及 $Y$ 的分离标签和指数尾如第一项处理。乘回位置平方后得第二行的主项。

证完 (4)。取 $L$ 的一列使 $\delta\eta((1-c/2)L)\to a$。令 $u$ 的支撑半径为 $\rho$，则在此列上 $\delta j_L/k_L=a+O(\rho)+o(1)$，由 $\eta$ 的对数导数上盖。对 (4) 的差使用 (2)，除以 $k_L$，先沿此列取极限，再令 $t\to\infty$，最后令 $\rho\downarrow0$，得 (3) 左边。

## 端点相等给逐槽，相异给严格排序

将 (3) 的 $f$ 先缩小振幅取线性项，再缩至开盘中心，得到
$$
                  a\le\delta\eta(r)\le b\qquad(r>0).
$$
因为 $(1-c/2)s$ 取遍正数。按 $a,b$ 的定义，$\delta\eta$ 在无穷远真有极限 $a$，在零点真有极限 $b$。

若 $a=b$，则 (3) 在盘内每一小振幅正源上均取等。给 $v_f(z)$ 与 $m_f(z)$ 同乘 $M(f)$ 后按任意互隔标签极化，得
$$
                 B_z S_n=\delta a S_n
$$
在其余标签全位于该盘时成立。记号见[未中心化稿](bare.md)。由分离解析性和去掉 $z$ 后的面内构形空间连通，延为任意互异共面标签。平移并轮换 $z$ 即得全部槽。按[旋转求和与单面重建](pole-law.md#法向二阶与平面伸缩)，$X$ 有尺度律。

若 $a<b$，任一负向聚点都由固定倍率换元与二点核导数收敛得到 $\delta\eta\equiv b$，任一正向聚点给 $\delta\eta\equiv a$。它们自己仍是实际切线，按上一段都是尺度律固定点。磁维数分别为 $\delta b/2$ 与 $\delta a/2$。因此每条非固定轨道的固定端点上，连续实函数 $d_0=-\delta\Delta$ 从负端到正端严格增加。按[极值固定点首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)，得完整 C。

**仍缺。** (1) 只比较同一近站锥内的两份磁化保留量，各自非负。尚不能从删图、反射或磁化同侧序推出加权保留量的次序。
