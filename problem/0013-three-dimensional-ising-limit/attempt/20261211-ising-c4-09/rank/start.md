# 无源格盒的小相位启动

本端 ising-09，Lacia。候选推导。接[双份图](mirror.md)、[截顶增量](increment.md)、[局部点](local.md)、[实图高斯权](row.md)、[分离盒列](chain.md)。另用[外片稿](relay.md)及所引 01、05 端中转估计、[全尺度二点输入](../../20261211-tangent-uniqueness/rigidity/upper.md)和[正实增量的相位中点 (3)](../tube.md#结论)。对应 01 [外壁反测](../../20261211-c4-01-dilation-order/terminal/phase-test.md)中小片尺度可能趋零的情形。本稿不设首根余量的统一下界。

查重补记。05 端较早的[清环 (1)–(2)](../../20261211-ising-c4-05/zero/barrier.md)已独立覆盖下文 (3) 的无源外壁启动，并有导数结论。该端用复鞅差及随磁荷收缩的清环。本稿保留无远端小量前提的 (1) 和双份反号方法，其中[截顶增量](increment.md)及[分离盒列](chain.md)对有源探测表也可用。

## 结论

取题定三维临界最近邻无限自由原格，零外场。$v\ge0$ 有限支撑，在首根前，记
$$
    q_y(v)=-\partial_{v_y}\log M(v),\quad
    J(v)=\lim_{y\to\infty}q_y(v)/G_{yo},\qquad
    g_r^2=G_{o,r e_1}.
$$
$Q_r(x)$ 为最大范数闭格盒，$\phi(P)$ 为把 $P$ 全钉正时 $E e^{i\sigma(v)}$ 的相位，从零剂量连续提升。存在模型常数 $d,c,C>0$ 使得对任意整数 $r\ge1$ 和 $v|_{Q_{5r}(x)}=0$，
$$
   \boxed{\qquad
       \phi(Q_r(x))\ge B:=1/32
               \quad\Longrightarrow\quad
            \inf_{y\in Q_r(x)}q_y(v)\ge d g_r .
   \qquad}                                                         \tag{1}
$$
因此
$$
    \boxed{\qquad
         g_rJ(v)\le c\quad\Longrightarrow\quad
         q_x(v)\le C g_r^2 J(v),\qquad
         \phi(Q_{\epsilon r}(x))\le C g_r J(v),
    \qquad}                                                        \tag{2}
$$
其中 $\epsilon>0$ 取固定小常数，非整数半径向下取整。若 $v$ 支在 $Q_{R/8}(o)$，$R$ 为正整数，则
$$
    \boxed{\qquad
           g_RJ(v)\le c
                \quad\Longrightarrow\quad
           \phi(\partial Q_R(o))\le C g_RJ(v) .
    \qquad}                                                        \tag{3}
$$
(2)、(3) 中 $c$ 可统一减小，$C$ 可统一增大。

有限格站表的角及条件相位均可先自由耗尽。由[实背景无零域 (1)](../tube.md#结论)，条件配分沿整段与零有正距离，有限图上沿虚剂量的提升可传到极限。相位对钉正站集包含单调，因对非负实场增量单调后送至无穷。又若 $P$ 被若干小片 $P_j$ 覆盖，则只要每一 $\phi(P_j)<\pi/2$，就有
$$
                       \phi(P)\le2\sum_j\phi(P_j).                 \tag{4}
$$
这是逐片用相位中点，见 01 [外壁小片](../../20261211-c4-01-dilation-order/terminal/linear.md#外壁小片)。若某片已达 $\pi/2$，下文只用它本身的下界。

## 归纳

固定一个充分大的整数 $\Lambda$，稍后规定下界。对 $r$ 作强归纳。小半径 $r\le C_*\Lambda$ 时用单点覆盖，$C_*$ 为固定充分大常数。单站相位为 $\arctan q_i(v)$，故若 (1) 左项成立，某一站 $i\in Q_r(x)$ 有 $q_i(v)\ge B/(2|Q_r|)$。又
$$
                           q_y(v)\ge G_{yi} q_i(v).
$$
确实在 $i$ 全钉正的条件下写 $X+iY=E_{i=+,iv}\sigma_y$。按[正虚角 (2)](../tube.md#结论)及[磁化实部下盖](../coefficient/minimum.md)，$Y\ge0$、$X\ge G_{yi}$，而 $q_y=Y+q_i X$。或直接用[局部点稿 (3)](local.md#原格上的点与盒)。固定 $\Lambda,C_*$ 后这些半径有共同的正下盖 $d$。

现取 $r>C_*\Lambda$，置 $h=\lfloor r/\Lambda\rfloor$。任意 $2r\le l\le 3r$ 的整数半径上，由包含单调性和最近邻性，
$$
       \phi(\partial Q_l(x))=\phi(Q_l(x))
                            \ge\phi(Q_r(x))\ge B .                  \tag{5}
$$
等号用源在整个大盒外。每一壁的站点 $z$ 都满足 $Q_{5h}(z)\subset Q_{5r}(x)$。

### 一张壁上的盒子全有小相位

若存在这样一张壁，使每个 $z\in\partial Q_l(x)$ 都有 $\phi(Q_h(z))<B$，以至多 $C\Lambda^2$ 个片 $P_z=\partial Q_l(x)\cap Q_{\epsilon h}(z)$ 覆盖该壁。$\epsilon$ 取[外片稿 (4)](relay.md#实际原格上的外片)中所用的固定小常数，$C_*$ 可保证 $\epsilon h$ 足够大。由 (4)、(5) 得某片的相位至少为 $c B/\Lambda^2$。在该片的守护盒 $Q_h(z)$ 取原格归一的条件奇部 $O$。它是只读盒壁的递增奇函数，$q_j(v)=E[\sigma_j O]$ 于盒内。用[外片稿 (4) 的证明](relay.md#实际原格上的外片)中保留中心点的一步，得
$$
          c B/\Lambda^2\le\phi(P_z)
                 \le C E[O\mid \sigma_{P_z}=+]
                 \le C q_z(v)/g_h .
$$
前一上盖用归一条件实部的下盖及相位至多 $B$，后一上盖由 05 端[清洁中转 (3)](../../20261211-ising-c4-05/relay.md#清洁中转盒)。再由同一中转 (2)，在 $Q_{c_1h}(z)$ 的各站有
$$
                     q_j(v)\ge c_2 B g_h/\Lambda^2.
$$
因 $O$ 只读壁，可在同心半盒上使用中转。所获格盒占 $Q_{4r}(x)$ 至少 $c_3\Lambda^{-3}$ 比例。由[局部点稿 (3)](local.md#原格上的点与盒)，$Q_r(x)$ 上 $q_y(v)/g_r$ 有只依赖 $\Lambda$ 和模型的正下盖。这一分支在固定 $\Lambda$ 后缩小 $d$ 即够。

### 每张壁上都有一枚大相位盒

若前一分支不成立，则每个 $2r\le l\le3r$ 上都有 $z\in\partial Q_l(x)$ 使 $\phi(Q_h(z))\ge B$。按半径公差 $4h$ 取一列，数目 $N\asymp\Lambda$，得到的 $z_j$ 逐对满足
$$
                      |z_j-z_k|_\infty\ge4h|j-k|.
$$
归纳假设给每枚 $Q_h(z_j)$ 上 $q_i(v)\ge d g_h$。对任一 $y\in Q_r(x)$，它至各枚子盒内各站的距离都与 $r$ 可比，比较常数与 $\Lambda$ 无关。故[分离盒列 (8)](chain.md#用于跨尺度传递的量级)给
$$
              \frac{q_y(v)}{g_r}\ge
                    c_4 d\,\frac{\Lambda^{1-\beta}}
                                     {[\log(2\Lambda)]^3}
                 \qquad\text{当 } d\le N^{-1/2}.                  \tag{6}
$$
因 $\beta<3/4$，可先固定充分大的 $\Lambda$ 使右端至少为 $d$。再取 $d>0$ 小于全部小半径和前一分支所给下盖，并使 $d\le N^{-1/2}$ 对一切 $r>C_*\Lambda$ 都成立。这里 $N\le C\Lambda$。两分支都已得到 (1)，归纳完成。

## 启动和投影

由[反号增量稿 (2)](increment.md#结论)，整盒有
$$
         |Q_r|^{-1}\sum_{i\in Q_r(x)}\min\{q_i(v),\eta/J(v)\}
                                               \le C g_r^2 J(v).
$$
若 $g_rJ(v)\le c$，将 $c$ 取得充分小，(1) 的结论与此矛盾。因此 $\phi(Q_r(x))<B$。这时[外片稿 (4)](relay.md#实际原格上的外片)即给出 (2)。

也可不引用外片稿的复协方差下盖及 (3)。按第一分支的 05 端清洁中转 (2)，在 $Q_{c_1r}(x)$ 有 $q_j(v)\gtrsim q_x(v)$，因 $O$ 已递增。代入上式得 $\min\{q_x(v),\eta/J(v)\}\lesssim g_r^2 J(v)$，充分小的 $g_r J(v)$ 排除右端达到截顶高度，故 $q_x(v)\lesssim g_r^2 J(v)$。再用第一分支的片相位估计即可。此证只用 01 端[有限图相位递增 (4)](../../20261211-c4-01-dilation-order/terminal/monotone.md#条件虚场的奇部本身递增)及模下盖确定 $O$ 的性质。

在 (3) 的外壁以 $r=\lfloor R/16\rfloor$ 和 $\epsilon r$ 取固定数目的守护盒与小片。对大 $R$，各守护盒的大五倍盒均与源分离，$g_r\asymp g_R$。逐片用 (2)，取 $c$ 充分小后用 (4) 得 (3)。小 $R$ 只涉及固定数目的单站，可由 $q_i(v)\le J(v)$ 和单站相位直接得到，前式是 $q_y\ge G_{yi}q_i$ 送远所得。

## 使用范围

沿任一实际磁切线，固定非负体窗、首根前的剂量及与支撑保持正距的盒，再按原格实现。$g_rJ$ 在磁单位换算下不变，原格的长度和剂量常数可留固定余量。故 (2)、(3) 可按[外壁反测稿](../../20261211-c4-01-dilation-order/terminal/phase-test.md)的格上极限上盖理解。再按 01 端[相位递增 (5)](../../20261211-c4-01-dilation-order/terminal/monotone.md#在第二张壁上只付真实磁荷)投影，只须第一壁 $g_R J$ 充分小并有几何空带。本稿的常数不读 $1-F(v)$。源若贴着已选壁，不能把整窗直接套入 (3)。这里也未由无源外壁推出不同切线间的首根统一间隙或 Comparator C。
