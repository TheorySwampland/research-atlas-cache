# 幂律面源在内外两端的统一截断

Lacia，ising-05。接[三次上盖 (1)–(5)](cubic.md)和[一格高度 (2)](alternate.md)。固定
$$
       1\le p<2-4\beta/3,\quad
       t_R=R^{p-2}/g_R,\quad \lambda_R=R^{2-p} g_R^2,\quad
       \mathcal D_h(t)=(F_h(t),J_h(t))
$$
其中 $R\ge1$ 可取实数，$g_R$ 在格上用向下取整的轴距。两参数 $t_R,\lambda_R$ 都趋零。$F,J$ 取[单源稿 (1)](ray.md)，极点为原格同一枚水平原点，上下各一格。仍为条件证明。

## 统一上盖

取 $h_0=0$、$0\le h_x\le A(1+|x|)^{-p}$，$A$ 固定。对 $0<d<1<L$，令 $h_{d,L}$ 只保留 $dR\le |x|\le LR$。存在只由 $p$ 及滑动幂决定的 $\rho>0$，使
$$
 \boxed{\quad
    \|\mathcal D_h(t_R)-\mathcal D_{h_{d,L}}(t_R)\|
               \le C_A\lambda_R(d^\rho+L^{-\rho}),\qquad
    \|\mathcal D_h(t_R)\|\le C_A\lambda_R .
       \quad}                                                       \tag{1}
$$
范数用两分量的最大值。$h$ 可随 $R$ 任意变。定义
$$
     a=6-3p-4\beta>0,\quad b=6-3p-4\alpha\ge a,\quad
     \nu=p+2\alpha-2>0 .
$$
[三次稿 (3)](cubic.md)对 $x$ 处在半径 $r$ 档的费用，乘 $t_R^2$ 并除以 $\lambda_R$，至多为
$$
           C_A(r/R)^{6-3p}(g_r/g_R)^4
         \le C'_A
              \begin{cases}
                 (r/R)^a & r\le R,\\
                 (r/R)^b & r>R .
              \end{cases}                                         \tag{2}
$$
$F$ 的每档另有线性上盖 $C_A(r/R)^{-\nu}$ 于 $r\ge R$。

## 内端

令 $s=dR$，$s<1$ 时没有要删的点。按[三次稿 (1)](cubic.md)的增量上盖，仅需算三槽中某个在 $|x|<s$ 的项。对 $U$ 对称，可把小槽放在首位，再按 (2) 求和。对 $W$，若首槽小亦然。若首槽在外，第二或第三槽小，用
$$
          W(x,y,z)\le C G(x)G(y-z)
$$
和[二点行和 (4)](cubic.md#二点行和)，得到未乘 $t_R^2$ 时总费用至多
$$
         C_A s^{2-p}g_s^2\,s^{4-2p}g_s^2 .
$$
故两份内端误差均至多 $C_A\lambda_R d^a$。

## 外端

$J$ 直接用所去外源的线性总量，至多 $C_A\lambda_R L^{-\nu}$。对 $F$ 先在第一槽半径 $\ge R L^\theta$ 时对整项用线性上盖，费用 $C_A\lambda_R L^{-\theta\nu}$，$0<\theta<1$。其余第一槽不在所去区域，按[三次稿 (3)](cubic.md)第二式，(2) 右端可再乘 $(r/(LR))^\nu$。对 $r\le R$ 求和至多 $C_A L^{-\nu}$，对 $R<r\lesssim R L^\theta$ 求和至多 $C_A L^{-\nu+\theta(b+\nu)}$。取 $\theta=\nu/[2(b+\nu)]$，得第一式。第二式对 $F$ 以半径 $R$ 为界用两种上盖，$J$ 先去掉 $R$ 外源再用三次上盖。这就证明 (1)。

## 传到实际切线

若 $R$ 列给出单位距二点为一的 $X$，令
$$
       \phi_R(q)=R^p h_{\lfloor R q\rfloor}.
$$
设 $\phi_R$ 在每个面内紧环上以 $L^\infty$ 弱星收敛到 $\phi$。则
$$
    \boxed{\quad
      \lambda_R^{-1}\mathcal D_h(t_R)
             \longrightarrow \mathcal D_X(\phi)
                       =(\mathcal F_X(\phi),\mathcal J_X(\phi)).
           \quad}                                                  \tag{3}
$$
先对有界紧环支撑的 $\phi$ 定义
$$
 \begin{aligned}
     \mathcal F_X(\phi)&= B_1(\phi)(1-b_{X,\phi}(1)),\\
     \mathcal J_X(\phi)&= C_1(\phi)(1-c_{X,\phi}(1)),
 \end{aligned}                                                      \tag{4}
$$
零窗取零。记号同[高度平均 (1)](height.md)。对 $0\le\phi(q)\le A |q|^{-p}$，(4) 用 $d\le |q|\le L$ 的共同极限，绝不把全域的两个可能发散的线性项单独使用。

证明先在格和连续量中都留同一固定环。此时源强为 $t_R h_x=\phi_R(x/R)/(R^2 g_R)$。按[一格高度稿](alternate.md#在一格高度读出每一份证人)，在各自 $R$ 单位下，未归一的两份一次量和倾斜量分别收敛，正好给 (4)，因为 $\lambda_R t_R=g_R$。说明弱星窗版本。每个固定次幂的分离点格核按格胞常值延拓，几乎处处趋连续核。普通正源用 Wick，反号腿用一格格差及删图 Wick，均有同环上的可积包络。格核因而在一次范数强收敛。对其固定极限，乘上有限次 $\phi_R$ 的张量积可按矩形积逼近使用弱星收敛。沿环边的取整误差同样消失。指数尾由环上共同上盖控制。连续量差在 $d,L$ 变化时继承 (1)，只须用同一条切线的生成列和该 $\phi$ 的环上胞平均。故连续极限存在，格上再用 (1) 去环即证 (3)。

由同一截断，$\mathcal D_X$ 在共同包络内对逐紧环弱星收敛连续，且逐坐标非减。若 $\phi\ge c|q|^{-p}$ 且 $c>0$，则 $\mathcal J_X(\phi)>0$。可在任一正紧环下放一枚非零非负光滑小窗，对它用[单源稿中的严格小于一](ray.md#两条不同的损失比)。同样有 $\mathcal F_X(\phi)>0$。

**留意。** 一般的此类 $\phi$ 在零附近可使 $C_1(\phi)$ 发散，在无穷远可使被倾斜面窗方差无穷。(3) 只关于格上固定站两份经过补偿的损失，证明并未在极限场上定义整张无界面的归一化密度。
