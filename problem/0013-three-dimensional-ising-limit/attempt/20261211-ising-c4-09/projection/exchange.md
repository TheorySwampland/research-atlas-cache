# 同一站角前后的逆荷增量与换序差

Lacia，ising-max-09。候选。接[单站增益 (5)–(7)](perturb.md)（2eb9c356）、[混合下盖 (1)–(3)](../arbor/relay.md)及[换元 (2)–(5)](../arbor/product.md)（35993015）、[填入 (1)–(2)](fill.md)（81d5246e）和 04 [短区间 (1)、(5)](../../20261211-scale-information/contact/concentrate.md)、[集中球 (1)–(3)](../../20261211-scale-information/contact/packet.md)（12b76a4f）。这里保留一份同角的超模函数，精确指出换序需要控制的量。

## 一枚角读完整一档

沿用填入稿的实际磁切线和单位，宿主半宽固定，包住全部非负有界体窗和单站 $x$，$g_*$ 是宿主的二点根。写 $Q_u=1+J(u)$，$F(V)<1$，$U\le V$ 且 $H\le Q_U\le Q_V\le 2H$，$H$ 大。只在离 $x$ 固定正距处从 $U$ 增加至 $V$，按任意一条正的逐层路径。对全体 $0\le u\le V$ 固定同一枚升角，定义
$$
 b_u=\frac{1}{h_x(V)/Q_V+q_x(V)-q_x(u)},\qquad
 \lambda_u=\frac{b_u h_x(u)}{Q_u},\qquad
 J^\sharp(u)=J(u)+b_u h_x(u),\qquad h_x=D_xJ .
$$
取换元稿原来的 $W,\psi$，令
$$
      p(u)=\psi(g_*J(u))/g_*,\qquad
      p^\sharp(u)=\psi(g_*J^\sharp(u))/g_*,\qquad
      D=p^\sharp-p .
$$
$p,p^\sharp$ 均非减、超模，$D$ 也非减。只需关于离 $x$ 固定正距处的可变表，公共底窗可碰 $x$。格上用单站增益稿的升角实现，统一以终点决定角。说明混合下盖仍适用于升角后的表。旧表在离 $x$ 正距处单站格磁化为 $O_{\rm 行}(g^{\rm lat})$，升角以后也如此，因升角平移系数是 $O_{\rm 行}(1/g^{\rm lat})$，乘 $\Gamma^{\rm lat}_{xi}\le G^{\rm lat}_{xi}+q_x^{\rm lat}q_i^{\rm lat}$。外壁及再升一次任一待微分站后所需的外环亦满足此界。因此混合下盖稿 (2)–(6) 可原样在格上使用。$W$ 中常数取大以覆盖这些相同的模型常数。格上在增加 $x$ 的角和任一可变站时也可用原表至升角表之间的混合下盖，所需的方向上界 (2) 只须对可变站及远侧读数，亦可直接对 $x$ 使用 (3) 再升角，外环的上盖不变。对各矩形积分再传极限即得断言，未假定 $D$ 本身超模。

$\lambda_V=1$，单站增益稿 (5) 给 $\lambda_u\le C Q_u/Q_V$。当 $U\le u\le V$ 时，
$$
           D(u)\asymp \frac{\lambda_u}{Q_u(1+\lambda_u)} .
                                                                    \tag{1}
$$
用 $d\tau=dJ/Q^2$，$d\sigma=dq_x/h_x$，按新站 $y$ 的剂量分配 $d\tau$，记所得测度为 $d\nu$。在增加时读取
$$
            P=Q^2\Gamma_{xy}/(h_xh_y),\qquad
            L=QJ_{xy}/(h_xh_y),\qquad d\sigma=\int_y P\,d\nu .
$$
对固定角表，逐层增加包括 04 的倾斜切面。对同时增加的方向按其密度积分。取某个 $\zeta>0$，由单站增益 (6) 与 $W$ 的渐近逐站有
$$
    \frac{dD}{d\nu}
       = c\,\frac{\lambda(L-2)+\lambda^2(P-1)}{(1+\lambda)^2}
                           +O(H^{-\zeta})(1+\lambda^2 P),            \tag{2}
$$
$c=c_*/g_*^2\asymp1$。密度式约定先在每个新增位置写，再推到路径参数。这里用了 $L\le 2\sqrt P$ 和 $\lambda\le C$。若
$H[D(V)-D(U)]\le c_0$，$c_0>0$ 足够小，则
$$
 \boxed{\quad
 H\int (|P-1|+|L-2|)\,d\nu
       +\int |d\log(h_x/Q^2)|
            \le C H[D(V)-D(U)]+C H^{-\zeta}.
 \quad}                                                             \tag{3}
$$
确实 (1) 和 $D(V)\gtrsim 1/H$ 给沿途 $\lambda\gtrsim1$。混合下盖和 $L\le2\sqrt P$ 使 $L-2,P-1$ 的负部均为 $O(H^{-\zeta})$。故 (2) 中的误差可吸收，沿途 $H\int d\nu\le1$。末项用 $d\log(h_x/Q^2)=\int_y Q(L-2)d\nu$。在只考察部分区间时，若另知这些区间上 $\lambda$ 有统一正下盖，(3) 同样适用于其并集，右边只收该并集上的 $D$ 增量及同一误差。

## 先把贴近的小表挪到最后

写 $\delta_b f(A)=f(A+b)-f(A)$。设实际从 $A+k$ 加入 $b$，$A+k+b\le V$。$k$ 是希望先移开的部分，$Q_A\ge c_1 H$，且去掉 $k$ 后 $A,b,x$ 满足填入稿 (1) 的全部空盒与路径条件。$L_0$ 为空盒半宽，$H/g(L_0)$ 足够大。则
$$
 \boxed{\quad
  0\le \delta_b D(A+k)
       \le C(g(L_0)/H)^\eta\,\delta_b p(A+k)
                                    +\delta_k\delta_b p^\sharp(A).
 \quad}                                                             \tag{4}
$$
沿 $A\to A+b$ 用填入稿 (2) 和本页 (2)，即使 $\lambda$ 很小仍有
$\delta_b D(A)\le C(g(L_0)/H)^\eta\delta_b p(A)$。此处缩小 $\eta$，只用 $Q\asymp H$，没有对升角表再作一次填入。再用恒等式
$$
          \delta_b D(A+k)=\delta_b D(A)
               +\delta_k\delta_b p^\sharp(A)-\delta_k\delta_b p(A)
$$
和 $p$ 的超模性，得到 (4)。交换项恰为把 $k$ 推迟后其所得的**新增**费用。若同一步另有远处余项 $b'$，可最后加 $b'$ 并另付 $\delta_{b'}p^\sharp(A+k+b)$。也可先加 $b'$，这时 (4) 要对新底表检验。

若整段都有固定的 $V$ 和升角，且一路 $Q\asymp H$，两份增量的总量各为 $O(1/H)$，用 (4) 要的是交换项合计 $o(1/H)$ 或更强的幂小。若临时随斜率选择 $V$，不可直接代入 04 [角平均 (1)](../../20261211-scale-information/contact/slope.md)的第二份固定集合函数。另须注意，只有实际换序前的增量很小并不保证 (4) 末项小。04 已指出单中心的两模反测，本页不声称只用集中球和超模性就能给此项上盖。
