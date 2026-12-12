# 双层法向流不能由单层插入表示

**候选，待独立复核。** 采用[三点恒等式 (1)–(5)](identity.md)与下列候选输入。固定任意一条实际归一磁切线，不预设尺度律。将 $K(s)$ 写成单层二点，$g=\sqrt K$，$\ell$ 是远磁荷。仍按前稿定义 $\mathcal W_t$。以下 $\mathcal W_t$ 用面外体点 $x=(z,t)$ 的函数，不对高度另作积分。

**结论。** 存在随切线而定的集合 $E\subset(0,\infty)$，在每个紧正区间内有限，使
$$
     \boxed{\qquad
          t\notin E\quad\Longrightarrow\quad
          \exists\,i,j,k\in\Pi\ \text{互异},\
                     \mathcal C_{ij|k}(I_t)\ne0 .
          \qquad}                                                   \tag{1}
$$
故这些高度的双层法向流不能在全部一次、三次、五次面多项式上同时等于任意一份[满足 (2) 的单层插入](identity.md#单层的限制)。下文两种情况只用实际热系数同一列尺度上的量级，不选取临界指数。

## 热插入的单位和核

取 t16v [热荷 (1)–(5)](../../20261211-tangent-uniqueness/thermal/charge.md)及[短键热插入 (1)–(3)](../../20261211-tangent-uniqueness/thermal/insertion.md)的配对单位，热荷归一为一的点插入记为 $\mathcal E(0)$，其外侧壳代表见 [03 的热插入 (5)](../../20261211-ising-c4-03-even-channel/algebra/insert.md#热插入的使用)。定义
$$
  A(s)=\Lambda_{\rm th}[X(0)X(s e_1)],\quad
  \Gamma(s)=\ell[\mathcal E(0)X(s e_1)],\quad
  H_y(x)=E[\mathcal E(0)X(x)X(y)] .
$$
$\Lambda_{\rm th}$ 表单层热荷，与 $\ell$ 和双层 $\Lambda$ 分开。$\Gamma$ 为正径向核，写 $\Gamma(x)=\Gamma(|x|)$，$K$ 亦同。所需比较为
$$
 \begin{aligned}
  &\Gamma(s)\asymp K(s)/A(s),\quad
       c\le s A'(s)/A(s)\le 1-c,\quad -K'(s)\asymp K(s)/s,\\
  &s^m|\Gamma^{(m)}(s)|\le C_m\Gamma(s),\qquad
       s^m|K^{(m)}(s)|\le C_m K(s) .
 \end{aligned}                                                       \tag{2}
$$
具体用 t16w [短键对远磁荷 (1)–(2)](../../20261211-conformal-locality/choice/seam/charge.md)、t16v [热斜率 (1)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)。对给出切线的原格分母 $N$，记 $p_l=P(1,l)$ 为热臂，省去整数取整。每个固定 $s$ 在充分晚格上有
$$
      K(s)\asymp q_{sN}/q_N,\quad
      A(s)\asymp K(s)\,p_N/p_{sN},\quad
      \Gamma(s)\asymp p_{sN}/p_N .
$$
第二项用热荷单位 $\lambda_N\asymp1/p_N$，第三项把短键乘 $\lambda_N$，一枚磁腿的场单位与远荷相消。格到切线时先以正距外壳上的条件代表比较，亦见 [t16w 两磁标 (6) 后](../../20261211-conformal-locality/thermal-seam/pair.md#取极限与短对)。各比较常数不依赖 $s$。取尺度 $s$ 的小固定倍作分离半径时，点热代表范数 $\le C\Gamma(s)$，磁点的 $m$ 阶导数代表范数 $\le C_m g(s)s^{-m}$，远荷为 $C/g(s)$，得 (2) 的导数界。$-K'$ 的下界也可由凸性和滑动幂直接取割线。尤其 $s\to\infty$ 时 $K(s)\lesssim s^{-2\alpha}$，$\alpha>1/2$，$\Gamma(s)/K(s)\to0$，两核均趋零。

两核在正轴实解析。$K$ 用分离核，$\Gamma$ 用 t16y [无穷远解析性 (1)](../../20261211-scale-rigidity/mirror/infinity.md)移动磁点，热插入在原点用任意小的固定壳代表。确实 $\ell$ 限制到半径 $2^i$ 球面交资料上有代表，二次范数 $\le C/g(2^i)$，只按固定幂增长。对更内球面的兼容性是把内测试条件到更外球面后，与任一更远磁窗的配对不变，再送远窗。这里用到可在所有大球面上取相容代表。

### 中心化磁对与热首项

设 $i,j$ 在零面上，相距 $a$，中点为 $u$，令
$$
      b_d(x)=B_{-d/2,d/2}(x),\qquad d\in\Pi,\quad |d|=a .
$$
$B_{ij}$ 是[前稿](identity.md#双层检验的核)的中心化三点核。对 $s=|x|\ge C a$，有
$$
 \begin{aligned}
     b_d(x)&=A(a)\Gamma(x)+O\big(A(a)\Gamma(s)(a/s)^\eta\big),\\
     \partial_{d_l} b_d(x)
            &=A'(a)\frac{d_l}{a}\Gamma(x)
                      +O\big(a^{-1}A(a)\Gamma(s)(a/s)^\eta\big).
 \end{aligned}                                                       \tag{3}
$$
两行的误差各作一次 $x$ 导数或者两次时再付 $C/s$ 或 $C/s^2$，允许减小 $\eta>0$。对 $i=0,j=d$ 同理，只须把热插入放在原点，首行仍成立。另对任意固定 $y\in\Pi\setminus\{0\},t>0$，
$$
   \frac{E[(X(0)X(d)-K(a))X(x)X(y)]}{A(a)}
                  \ \longrightarrow\ H_y(x)
                                                                    \tag{4}
$$
连同 $x$ 的一次导数，在分离紧集一致，$a\downarrow0$。

先证 (3) 首行。将两磁点各投到半径 $ca$ 的互离小壳，中心化后一次范数 $\le C K(a)$，热荷 $A(a)$。用[热秩一 (1)](../../20261211-tangent-uniqueness/thermal/rank.md)将此量在 $cs$ 半径外配对换成 $A(a)\mathcal E(0)$，误差范数至多
$$
        C K(a) P(aN,sN)(a/s)^\eta
                \le C A(a)\Gamma(s)(a/s)^\eta.
$$
按[准乘 (2)](../../20261211-tangent-uniqueness/thermal/product.md)及 (2) 的格单位换算。原格换短键后先作固定 $s,a$ 的切线极限，远荷以外壳有界代表检验。若用平移后的中心，或者把两近点之一作为中心，热秩一的同一估计都适用。磁点 $x$ 的代表和远荷上盖相消。$x$ 导数由相同分离壳上的点导数界取得。(4) 用同一估计，$y$ 再取固定小壳。大 $s\gg 1+|y|$ 时，(4) 左边和右边连同乘 $s$ 的一次导数均为 $O_y(K(s))$。先把除 $X(x)$ 外的整组投到固定壳，热替代保证范数一致有界，该组翻号奇，向外再得 $C_y g(s)$，与磁点的 $g(s)$ 相乘即可。

补 (3) 的 $d$ 导数。在 $a/2<|d'|<2a$，两枚磁点各在半径 $ca$ 的固定小壳上取导数，中心化后二阶 $d$ 导数范数 $\le C K(a)/a^2$。传到 $cs$ 外配对用中心化偶混合 $C P(aN,sN)$，得 $C a^{-2} A(a)\Gamma(s)$。热荷本身的二阶导数也有 $C a^{-2} A(a)$ 上盖，由同一小壳代表和半径 $O(a)$ 的热荷上盖得到。每个固定 $x$ 导数仍多付 $C/s$。对首行误差以步长 $a(a/s)^{\eta/2}$ 作差商，就得次行。上述对 $d$ 的局部固定壳可随求导中心选择，分离配对不依赖所选壳。

## 取一条短边

在[五次检验 (5)](identity.md#双层检验的核)中令 $i=0$，$j=a e$，$e$ 是水平单位向量，$k=y\ne0$ 固定，$a\downarrow0$。设 $t>0$ 有如下性质
$$
                   \mathcal C_{ij|k}(I_t)=0
                    \qquad\text{对全部互异三点}.                     \tag{5}
$$
以 $\partial_{u_e}$ 表把下标 $u$ 沿 $e$ 平移的导数，后取 $u=0$。由 (3)–(4)，
$$
 \begin{aligned}
    0={}&\frac{A(a)^2}{K(a)}\big[\mathcal U_t(y)+o(1)\big]
                         +a^2\big[\mathcal V_{t,e}(y)+o(1)\big],\\
    \mathcal U_t(y)&=\mathcal W_t\big(H_y-\Gamma(y)K,\Gamma\big),\\
    \mathcal V_{t,e}(y)&=\mathcal W_t
                     \big(\partial_{u_e} k_u,\partial_{u_e}B_{u y}\big).
 \end{aligned}                                                       \tag{6}
$$
这里 $K$ 在 $\mathcal W_t$ 内表示 $K(x)$，$k_u(x)=K(x-u)$。第一项使用 $(m-K(a))/A(a)\to\Gamma(y)$。对固定 $t,y$，在大 $s$ 可用 (3)–(4) 的上盖交换极限。第二项是两次普通位置差，远区导数可先在内端固定小壳计算后再投到大壳，$x$ 的高度导数多付 $C/s$。特别 $\mathcal U_t(y)$ 不依赖短边方向。

令 $D(a)=A(a)^2/(a^2 K(a))$。若 $\liminf_{a\downarrow0}D(a)<\infty$，沿有界子列把 (6) 除以 $a^2$ 后对两个方向相减，得到 $\mathcal V_{t,e}(y)$ 与 $e$ 无关。否则 $D(a)\to\infty$，除以 $A(a)^2/K(a)$ 得 $\mathcal U_t(y)=0$。这两个必要条件均对所有水平 $y\ne0$ 成立。

## 有界子列时的方向差

取 $y=\rho e_1$，令 $\rho\downarrow0$，$t$ 不动。在 $\mathcal V_{t,e_l}$ 的水平积分内把原点移到两端 $u,y$ 的中点（先微分，后移积分变量）。用 $x$ 表换元后的位置，$d=\rho e_1$。因
$$
          B_{u y}(x_{\rm old})=b_{y-u}(x_{\rm old}-(u+y)/2),
$$
两处负号相消，得到
$$
 \mathcal V_{t,e_l}(\rho e_1)=
     \mathcal W_t\left(
        \partial_l K(x+d/2),
        \ \partial_{d_l} b_d(x)+\tfrac12\partial_l b_d(x)\right).    \tag{7}
$$
$b_d$ 对水平变量取反为偶，因为两近点可交换，故 $\partial_{d_l}b_d$ 是偶，$\partial_l b_d$ 是奇。将第一槽展开成
$$
         \partial_l K(x)+\tfrac\rho2\partial_{1l}K(x)
                        +O(\rho^2 K(s)/s^3).
$$
余项的一次高度导数多付 $C/s$。用奇偶和 (3)，
$$
 \mathcal V_{t,e_l}(\rho e_1)=
       \frac{A(\rho)}2\mathcal W_t(\partial_l K,\partial_l\Gamma)
       +\frac{\rho A'(\rho)}2 {\bf1}_{l=1}
                         \mathcal W_t(\partial_{11} K,\Gamma)
       +o_t(A(\rho)).                                               \tag{8}
$$
这里 $s\ge t$，各误差可按 $C_t K(s)\Gamma(s)$ 乘所示小量积分。第一项与 $l$ 无关。用 (6) 后的方向无关性与 $\rho A'(\rho)\ge c A(\rho)$，水平分部积分给
$$
        \mathcal W_t(\partial_1 K,\partial_1\Gamma)
                          =-\mathcal W_t(\partial_{11}K,\Gamma)=0 . \tag{9}
$$
无穷远的边界项由 (2) 消失。

## 无界下极限时的远点

若 $\mathcal U_t(y)=0$ 对所有 $y\ne0$，取 $R=|y|\to\infty$。关键上盖为
$$
  \left|H_y(x)-K(R)\Gamma(x)\right|
    +s\left|\partial_t[H_y(x)-K(R)\Gamma(x)]\right|
       \le C (s/R)^\eta\Gamma(R) K(s),\qquad s=|x|\le c R.          \tag{10}
$$
普通的奇首项绝对幂误差未必够用。用 t16y [多盒稿 (3)](../../20261211-scale-rigidity/response/addition.md#奇通道的误差)，其输入含 t16v [第二奇模态 (2)](../../20261211-tangent-uniqueness/thermal/wedge.md)。令 $d_*=g(R)/g(s)$。近组为 $\mathcal E(0)X(x)$，两插入用半径 $cs$ 的互离小壳，近组翻号奇，范数 $\le C\Gamma(s)g(s)$，磁荷精确为 $\Gamma(x)$。对 $X(y)$ 取半径 $cR$ 壳，范数 $\le Cg(R)$。从近组在 $cR$ 外的预测中扣去 $\Gamma(x)$ 乘原点磁场预测，配对误差至多
$$
       C\Gamma(s)g(s)\,g(R)\,\frac{P(sN,RN)}{d_*}(s/R)^\eta
                     \le C\Gamma(R) K(s)(s/R)^\eta .
$$
这里 $\Gamma(s)P(sN,RN)\asymp\Gamma(R)$ 是 (2) 及准乘。此式可先在原格上将短键与近点各自投影，投影保持近组与一切更远磁窗的配对及磁荷。再用[磁荷传递](../../20261211-tangent-uniqueness/transport/charge.md)的远端一致误差，先对固定分离的磁窗传到切线，再取点。对导数可直接用连续壳代表。具体地原格多盒稿 (3) 对有界连续奇柱传递后，由近端磁荷和两区相对密度的一次范数上盖，延到任意局部奇读数。把近组的磁点换成其一次导数代表，磁荷变为 $\partial_t\Gamma(x)$，上盖多付 $C/s$。这给出 (10)。

由 (10) 有
$$
                    \mathcal W_t(H_y,\Gamma)=o_t(\Gamma(R)).        \tag{11}
$$
在 $s\le cR$，$K(R)\Gamma(x)$ 的贡献在 Wronskian 中逐点为零。除以 $\Gamma(R)$ 后，误差由 $C_t (s/R)^\eta K(s)\Gamma(s)/s$ 上盖，对水平位置用支配收敛即可。

对 $cR<s<C R$，记 $l=|x-y|\ge t$。在原点取半径 $c'R$ 的热壳，两枚磁点各取半径 $c'l$ 的壳，常数依固定的 $c,C$ 选小。于是
$$
               |H_y|+l|\partial_t H_y|\le C\Gamma(R)K(l).
$$
该带积分至多 $C_t\Gamma(R)^2\int_t^{(C+1)R} K(l)\,dl=O_t(\Gamma(R)^2)$，用 $2\alpha>1$。若 $s>C R$，前两枚近端各以 $R$ 级壳表示，另一磁点用 $s$ 级壳，得
$$
          |H_y|+s|\partial_t H_y|\le C\Gamma(R)g(R)g(s).
$$
积分至多 $C_t\Gamma(R) g(R)\int_{CR}^\infty g(s)\Gamma(s)\,ds=o_t(\Gamma(R))$。由此证毕 (11)。将 $\mathcal U_t(y)=0$ 除以 $\Gamma(R)>0$ 后送远，得到
$$
                         \mathcal W_t(K,\Gamma)=0.                 \tag{12}
$$

## 反演与例外高度

记 $c(t)=2\pi t K(t)$。以 $s^2=|z|^2+t^2$ 换元，径向性给出
$$
 \begin{aligned}
 c(t)\mathcal W_t(K,\Gamma)
    &=2\pi t\!\int_t^\infty(K\Gamma'-\Gamma K')(s)\,ds,\\
 c(t)\mathcal W_t(\partial_1 K,\partial_1\Gamma)
    &=\pi t\!\int_t^\infty(1-t^2/s^2)
                          (K'\Gamma''-\Gamma'K'')(s)\,ds .
 \end{aligned}                                                       \tag{13}
$$
第二式是把两处 $z_1/s$ 的公共因子约去高度求导时的相消项，再作角积分。两右端都是正轴实解析函数，由 (2) 的可积上盖和变动下限的解析原函数即知。

第一式若恒零，对下限求导得 $\Gamma/K$ 恒定。第二式若恒零，除 $\pi t$ 后求导，除 $-2t$ 再求导，得 $K'\Gamma''-\Gamma'K''=0$。因 $K'<0$，有 $\Gamma=c_1 K+c_2$，无穷远给 $c_2=0$。两者均与 $\Gamma>0$ 且 $\Gamma/K\to0$ 矛盾。因此 (9)、(12) 各自只可能在离散正高度成立。取两零集之并为 $E$，(1) 随即成立。

**范围。** (1) 利用带系数的有号面多项式。尚未声称可由这三个点单独恢复伸缩响应，或已从原格得到所需的某个整层上盖。对真正应力迹的后果见[迹检验](trace.md)。
