# 真实临界格上按磁窗定标的热方向

这是[固定窗增键](balance.md)在题定模型上的应用。下文不预设任何尺度协变或二点幂律。全尺度传递为条件推导，使用 t13s 的[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[热臂下盖](../../20261211-tangent-uniqueness/scale/boundary.md)、[热单位](../../20261211-tangent-uniqueness/thermal/charge.md)及[单键连续插入 (1)、(7)](../../20261211-tangent-uniqueness/thermal/insertion.md)，另用 t13t 的[齐次正场 (1)–(3)](../../20261211-conformal-locality/choice/magnetic/thermal.md)。上游仍是候选稿。

## 结论

采用三维最近邻、单位耦合、精确临界、零场无限体积自由态。记 $g_R=\sqrt{G(0,\lfloor R\rfloor e_1)}$，$p_R=P(1,R)$。在 $R\to\infty$ 的全部正实宽度上，取 $u_R\asymp1/g_R$，按格胞积分写固定非负非零光滑紧支体窗
$$
      W=X_R(v)=\sum_j w_j\sigma_j,\qquad
      w_j=u_R\int_{(j+[0,1)^3)/R} v(x)\,dx,\qquad V=E W^2 .
$$
固定另一枚非负光滑紧支概率窗 $\phi$，用 t13s 的原格热泛函 $L$ 定
$$
                      \lambda_R=L(X_R(\phi)^2)\asymp p_R^{-1}.
$$
每站 $j$ 只用从它沿 $e_1$ 出发的同一条短键 $e(j)$，$\varepsilon_j=\sigma_j\sigma_{j+e_1}$。令
$$
 r_j=E[\sigma_j W],\quad
 D_j=\tfrac12\operatorname{Cov}(\varepsilon_j,W^2),\qquad
 b_j=w_j r_j/D_j
$$
在 $w_j>0$ 处取商，其余取 $b_j=0$。给所列短键加 $s b_j$，只取 $s=0$ 的导数 $\partial_b$。这等价于在原无限体积上用有限支撑的 $\exp(s\sum b_j\varepsilon_j)$ 重权归一，原格状态不换。则
$$
   \boxed{\begin{aligned}
       \partial_b V&=2V,\\
       c_{v,m}\ \le\ \partial_b\,
       \frac{(-1)^{m-1}\kappa_{2m}(W)}{V^m}
                &\le C_{v,m}\qquad (m\ge2).
   \end{aligned}}                                                   \tag{1}
$$
每个固定整数 $m$ 的两常数都严格正且有限，适用于充分大 $R$。$b$ 对所有阶取同一份，不依赖待测阶数。改变 $u_R$ 的整体倍数也不改变 $b$。

沿任一取得磁切线 $X$ 的列，记 $K_X v$ 为二点核作用于 $v$，令 $J_X(x;f)$ 为单键连续插入稿 (1) 的一枚热标，置
$$
     A_X(x;v)=[t^2]J_X(x;t v),\qquad
     b_X(x;v)=\frac{v(x) (K_X v)(x)}{A_X(x;v)} .
$$
则
$$
 \boxed{\begin{aligned}
     (R^3/\lambda_R)b_j&=b_X(j/R;v)+o(1),\\
     \partial_b\log E e^{zW}
        &\longrightarrow
        \int b_X(x;v)\frac{J_X(x;z v)}{E e^{zX(v)}}\,dx .
 \end{aligned}}                                                     \tag{2}
$$
第一式在全部格点一致，第二式在分母不为零的复紧集上一致，故 (1) 的读数沿同一列有极限。$\lambda_R$ 采用指定 $\phi$，$b_X$ 的单位也随它变化，乘积公式不变。量级上 $b_j\asymp (\lambda_R/R^3)$ 乘该格胞上 $v$ 的平均值。

## 读数的紧性

对所有 $j/R$ 在任一固定紧盒内，有
$$
        u_R r_j\longrightarrow (K_X v)(j/R),\qquad
        \lambda_R D_j\longrightarrow A_X(j/R;v)                   \tag{3}
$$
按两边差趋零理解。第一式先去掉半径 $\delta$ 的近点，用[分离核](../../20261211-conformal-locality/stress/kernel.md)的传递和格胞和。去掉的项按二点行和不超过 $C\delta^{3-2\beta}$，其中 $\beta<3/4$ 是滑动幂上端。第二式直接由单键插入稿 (1) 的局部一致性。两个极限都是连续严格正的，第二个下界可只留 $v$ 的正区内两枚分开小盒，且两盒避开相应热标。使用[热分离](../../20261211-tangent-uniqueness/thermal/separation.md)对这两盒的贡献。由紧性反证，在全部充分大 $R$ 上有 $V\asymp1$，$u_R r_j\asymp1$，$\lambda_R D_j\asymp1$。这里正整数宽度与实宽度相邻时，滑动幂、格胞换元以及子列选取均按 $R/\lfloor R\rfloor\to1$ 使用。把 (3) 代回即得 (2) 首式。第二式由同一插入稿的一致传递、有限重权微分与 Riemann 和得到。

## 每条短键的余量

令 $G_e=E\varepsilon_j$，定义
$$
  B_j(z)=\frac{E_{zW}\varepsilon_j-G_e}{E_{zW}\sigma_j},
                  \qquad L_j=\frac{D_j}{r_j}.
$$
$E_{zW}$ 表指数倾斜。在 $w_j>0$ 处，有支在 $[0,F_R(v)^2]$ 的概率 $\nu_j$，$F_R(v)$ 为 $W$ 的首根倒数，满足
$$
     \frac{B_j(t)}{t L_j}=\int\frac{d\nu_j(a)}{1+a t^2},\quad t>0,
       \qquad
     \frac{B_j(\mathrm i t)}{\mathrm i t L_j}
                         =\int\frac{d\nu_j(a)}{1-a t^2},\quad
                                   0<t F_R(v)<1.                    \tag{4}
$$
这是[输运 (8)](transport.md)。在有限连通自由盒可给全部零源坐标加趋零正数再取极限，单个原尺度下先送此参数到零，再送盒到无穷。源的方差给首根倒数统一上盖，例如 $M(t)\ge1-t^2 V/2$。局部一致整函数收敛给首根前的传递，实轴分母严格正由 GKS。虚磁化的线性项为 $r_j>0$ 且以后各项非负，故虚轴分母亦不为零。对 $E_{tW}\sigma_j$ 本身，同一条射线的正实部表示给
$$
                 E_W\sigma_j\ge\frac{r_j}{1+F_R(v)^2}.
$$
这里不移位，极点来自 $M$，推导同输运稿或 [t13t 正实部](../../20261211-conformal-locality/choice/magnetic/odd.md)。于是由 FKG，$t\ge1$ 时该磁化至少为 $c r_j$。

下面给出常数 $a_*,c_*>0$，对全部充分大 $R$ 和活动站同时有
$$
                         \nu_j([a_*,\infty))\ge c_* .               \tag{5}
$$
取常数 $t\ge1$ 暂时固定，$H=t\|v\|_\infty u_R/R^3$。由 GKS，$E_{tW}\varepsilon_j-G_e$ 不超过齐次 $H$ 场下的键增量 $e(H)$。写 $s=(H m(H))^{-1/3}$，由齐次正场稿 $H\asymp1/(s^3 g_s)$，$e(H)\lesssim p_s$。若 $s\le R$，则
$$
 t\asymp(R/s)^3(g_R/g_s)\gtrsim(R/s)^{3-\beta},
                  \qquad p_s/p_R\lesssim(R/s)^D
$$
其中 $D<2$ 来自[热臂全宽下盖 (1)](../../20261211-tangent-uniqueness/scale/boundary.md)和准乘性。$s>R$ 时有 $p_s/p_R\lesssim1$。结合 (3) 得
$$
  \int\frac{d\nu_j(a)}{1+a t^2}
     \le C\,\frac{p_s}{t p_R}
          \le C' t^{D/(3-\beta)-1}.                                \tag{6}
$$
常数与所取 $t$ 无关，只要求 $R$ 充分大使 $H$ 够小。指数严格负，先取固定 $T$ 使右侧小于 $1/4$，再取 $R$ 充分大。$a\le T^{-2}$ 时被积项至少 $1/2$，因此可取 $a_*=T^{-2}$、$c_*=1/2$。这还说明沿任何允许的活动站序列，$\nu_j$ 的每份弱极限在零处都没有原子。

## 严格的各阶比较

记 $p(t)=-\log E e^{\mathrm i t W}$，$q_j(t)=E_{\mathrm i t W}\sigma_j/\mathrm i$。由于 $b_j L_j=w_j$，逐键对 $p$ 求导有如下精确恒等式
$$
   \partial_b p(t)-t p'(t)
       =\sum_{w_j>0} w_j q_j(t)\,t
                      \int\frac{a t^2}{1-a t^2}\,d\nu_j(a).         \tag{7}
$$
在首根前各因子的 Taylor 系数非负，$q_j(t)=r_j t+O(t^3)$。$t^2$ 项给出 $\partial_b V=2V$，也可由 $2\sum b_jD_j=2\sum w_j r_j$ 直接得到。$t^{2m}$ 项由 (5) 下盖为
$$
                      c_* a_*^{m-1}\sum_j w_j r_j
                                         =c_* a_*^{m-1}V .
$$
再乘 $(2m)!/V^m$ 即得 (1) 严格下盖，上盖由 (2) 和紧性。等价地，对 $0<tF_R(v)<1$，
$$
        \partial_b p(t)\ge(1+c_* a_* t^2) t p'(t).
$$
在实轴 $P(t)=\log E e^{t W}$，同一计算给
$$
    \partial_b P(t)
      \le\left(1-c_*\frac{a_* t^2}{1+a_* t^2}\right)t P'(t)
                             \qquad(t>0) .                          \tag{8}
$$
所以即使方差的一阶影响已全部扣去，正实场压强的热导数还严格为负。以上是基点为真实临界自由态的导数。尚未把该热方向与真实格距的对数导数相等同。
