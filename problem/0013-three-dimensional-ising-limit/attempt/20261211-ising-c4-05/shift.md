# 全正壁升高一格的局部系数

**ising-c4-05，条件证明。** 采用[全正底面](positive.md)、[固定底面的全记录相对影响](oscillation.md)和[半环收缩](annulus.md)。在自由壁上移动整层的参照为 t13t 的[底键标定 (1)–(7)](../20261211-conformal-locality/choice/front.md)，那里的一站操作删掉一枚底层站。这一页处理带正底面场的单站钉扎和任意局部升高。两个表面上的标定没有预设相等。

## 结论

在 $H=\{x_3\ge1\}$ 中，零层全正，$P=\{x_3=1\}$。记 $E_B$ 为再钉 $B\subset P$ 全正的状态，$E_+=E_\varnothing$，$i\notin B$。令
$$
    D_i^B(F)=E_{B\cup\{i\}}F-E_B F
       =\frac{\operatorname{Cov}_B(\sigma_i,F)}{1+E_B\sigma_i},
       \qquad L_i(F)=\operatorname{Cov}_+(\sigma_i,F).
$$
$F$ 读上方有界区域 $V$，所有 $z\in V$ 有 $z_3\ge R\gg1$，$\operatorname{diam}V\le C_0 R$。写 $d_i=\operatorname{dist}_\infty(i,V)$，$E_*=\sup_{B\subset P}E_B|F|$。则存在同一族系数 $c_i(B)$，平移协变，且 $0<c_*\le c_i(B)\le C_*$，使
$$
 \boxed{\qquad D_i^B(F)=
            c_i(B)L_i(F)+O_{C_0}(E_* d_i^{-3}R^{-\eta}).\qquad}     \tag{1}
$$
常数一致于 $i,B,F$。任意 $K\ge1$，
$$
      |c_i(B)-c_i(B\cap Q_K(i))|\le C/K,\qquad
       0\le c_i(B)-c_i(B\cup\{j\})\le C |i-j|^{-3} .               \tag{2}
$$
第二式 $j\in P\setminus(B\cup\{i\})$。对任意 $A\subset P$ 沿字典序给其中的点加钉，写 $A_{<i}$ 为在 $i$ 之前的所有点。于是
$$
    E_A F-E_+F=
       \sum_{i\in A} c_i(A_{<i}) L_i(F)+O_{C_0}(E_*R^{-1-\eta}).     \tag{3}
$$
特别取 $A=P$ 时，左边是全正壁整体升高一格的期望差，所有系数是同一常数 $c_{\rm pl}>0$。

## 远端图样和局域变化

先有 $|L_i(F)|+|D_i^B(F)|\le C E_* d_i^{-3}$。可用 [全记录比较 (2)](oscillation.md) 取内端为 $i$ 附近固定盒，或投影至半径 $d_i/4$ 的半盒壁，在[额外硬钉的振幅上盖](positive.md)中付 $C d_i^{-3}$。若 $j$ 尚未钉，写 $l=|i-j|$。则
$$
 |D_i^{B\cup\{j\}}(F)-D_i^B(F)|
 \le C E_* \begin{cases}
                 l^{-3}d_i^{-3},& l\le c d_i,\\
                 d_i^{-3}\min(l,d_j)^{-3},& l> c d_i.
             \end{cases}                                           \tag{4}
$$
这里 $c>0$ 充分小。将 $\sigma_i,\sigma_j,F$ 按 $E_B$ 中心化，用 $X_i,X_j,F^\circ$ 表示。一次钉扎给
$$
 \operatorname{Cov}_{B\cup\{j\}}(\sigma_i,F)
   =\operatorname{Cov}_B(\sigma_i,F)
     +\frac{E_B[X_i X_j F^\circ]}{1+E_B\sigma_j}
     -\frac{\Gamma^B(i,j)\operatorname{Cov}_B(\sigma_j,F)}
                           {(1+E_B\sigma_j)^2}.
$$
$D_i$ 分母的变化至多 $C\Gamma^B(i,j)$，而[全正壁 (1)、(5)](positive.md) 给 $\Gamma^B(i,j)\lesssim l^{-6}$。只需控制上式三次项。

若 $l\le c d_i$，取以 $i$ 的水平投影为心、半宽 $4l+4$ 的侧顶壁 $S$。在给定 $S$ 时，$E_B[X_i X_j\mid S]$ 由条件协方差与两个条件均值之积构成。前一项非负，且平均不超过 $\Gamma^B(i,j)$，因为两个条件均值都是 $S$ 上的递增函数。后一项绝对值至多 $Cl^{-6}$，由两枚根的振幅上盖。于是
$$
        E_B|E_B[X_i X_j\mid S]|\le C l^{-6}.
$$
另一方面[式 (2)](oscillation.md)给 $|E_B[F^\circ\mid S]|\le CE_*(l/d_i)^3$。相乘积分得 (4) 第一行。若 $l>cd_i$，分别在 $i,j$ 取半径为 $c'd_i,c'\min(l,d_j)$ 的两个不交半盒，$c'$ 足够小，给其外部后两个均值各付一次逆三次。$F$ 在外部，取绝对一阶矩便得 (4) 第二行。小距离直接放大常数。

按 $l$ 的二幂壳对 (4) 求和，任意 $1\le K\le c d_i$ 有
$$
 |D_i^B(F)-D_i^{B\cap Q_K(i)}(F)|
        \le C_{C_0} E_* d_i^{-3}(K^{-1}+R^{-1}).                   \tag{5}
$$
确实 $\sum_{l>c d_i}\min(l,d_j)^{-3}\lesssim d_i^{-1}+\sum_j d_j^{-3}\lesssim_{C_0} R^{-1}$。无限钉集先有限穷尽，给定剩余图时的核由全格实场边界影响上盖一致收敛。

## 同一参考站的远端比

记 $z_t$ 为 $i$ 正上方高度 $t$ 的站。对有限 $B\subset Q_K(i)$，定义
$$
                  c_i(B)=\lim_{t\to\infty} D_i^B(\sigma_{z_t})/
                                                    L_i(\sigma_{z_t}).
                                                                      \tag{6}
$$
在 $t\gg K$，商由[全正壁 (5)](positive.md)一致上下有界。证明极限及其一致速度时使用的正锥仍只要求递增性。

取 $s$ 为大于 $2K+4$ 的第一个四幂半径。先给定 $\Sigma_s$，$D_i^B$ 与 $L_i$ 都在这张面上诱导总质量为零的有号测度，对递增函数非负，分别由有序条件与 FKG 得出。传到更高处时，两份测度使用的核完全相同，因为 $B$ 在这张壁的内侧。对两个远点 $z_t,z_{t'}$ 取外壁 $\Sigma_{4^k s}$，半径与 $\min(t,t')$ 的小固定倍可比。两点在外，给这张面后的预测递增。往内用[半环式 (2)](annulus.md)，这两份预测在 $\Sigma_s$ 的全部梯度比相差相对 $O((K/\min(t,t'))^\gamma)$。若 $a\le\nabla f/\nabla g\le b$，则 $f-ag,bg-f$ 递增，故对于上述两个正泛函，函数比也落在 $[a,b]$。用正下界的单点协方差排除常数。于是商满足 Cauchy 条件且
$$
      D_i^B(\sigma_{z_t})/L_i(\sigma_{z_t})
              =c_i(B)+O((K/t)^\gamma).                             \tag{7}
$$

对任意 $B$，仍可用 (6) 定义，由 (5) 及 (7) 即得。具体地，$\sigma_{z_t}$ 换成其在半宽 $t/10$ 的完整内盒壁上的条件预测。对任意额外硬钉模型都不改变配对，且预测上确界至多 $C g_t$。故 (5) 的费用除以 $L_i(\sigma_{z_t})\asymp g_t/t^3$ 后至多为 $C(K^{-1}+t^{-1})$。这既给出 (2) 首式，又使 $c_i$ 有统一正上下界。对单个 $j$ 用 (4) 再令 $t\to\infty$ 得到 (2) 后式的上盖。其符号来自 GHS 与 $E_B\sigma_i$ 随加钉不减。

## 传给任意远读数

以 $s$ 的上述含义取 $B\subset Q_K(i)$。令 $l=4^k s$ 为不超过 $d_i/M$ 的最大值，$M$ 取充分大。取 $t=4l$。在 $\Sigma_l$ 上，用[全记录稿 (3)](oscillation.md)比较 $F$ 与 $\sigma_{z_t}$ 的预测。对每条单站梯度，
$$
          |\nabla W_F|\le C E_* \nabla W_z/g_t .
$$
因而 $C E_* W_z/g_t+W_F$ 与 $W_z$ 都是递增函数；可将常数加倍使它们的比有双侧控制。按半环收缩传回 $\Sigma_s$，再作用以上两个正泛函，得到
$$
   \left|D_i^B(F)
       -\frac{D_i^B(\sigma_{z_t})}{L_i(\sigma_{z_t})}\,L_i(F)\right|
           \le C E_* d_i^{-3} (K/d_i)^\gamma .
$$
$E_*=0$ 时按原式直接成立。以 (7) 换成 $c_i(B)$。对一般 $B$ 取 $K=\lfloor\sqrt R\rfloor$，用 (5) 和 (2) 得 (1)，其中可取任意 $0<\eta\le\min(1/2,\gamma/2)$。

最后在有限 $A$ 上相加 (1)，$\sum_i d_i^{-3}\le C_{C_0}/R$。按有限方片截断 $A$ 后令其穷尽，由 (2) 的局域误差逐个固定 $i$ 取极限，按 $C E_*d_i^{-3}$ 支配即得 (3)。

## 对水平图样的含义

有限片 $A\subset P$ 定义 $C(A)=\sum_{i\in A}c_i(A_{<i})$。用距原点趋于无穷的同一个竖直远点测量时，各个 $L_i(\sigma_{z_t})/L_0(\sigma_{z_t})$ 趋一，此处 $0$ 指第一层原点。确实在高处半宽 $t/4$ 的完整内盒，以逐站有序的外壁差表示来自原点的协方差。将两枚高处近点分别投影到半宽 $l$ 的小盒壁，取 $l$ 为相对位移的固定大倍。由 t13v [有序投影 (1)](../20261211-ising-kac-fold/extremal/order.md)，它们的相对差为 $O((l/t)^\gamma)$，小盒预测的上确界支付 $g_l$。因此
$$
       C(A)=\lim_{t\to\infty}
         \frac{E_A\sigma_{z_t}-E_+\sigma_{z_t}}{L_0(\sigma_{z_t})}.
$$
有限和与加钉次序无关。它是平移不变、单调且次模的集合函数。对边长 $N$ 的正方片 $P_N$，由 (2) 直接逐层估计
$$
            C(P_N)=c_{\rm pl} N^2+O(N\log(2+N)).
$$
这里 $c_{\rm pl}$ 不依赖选择哪个平移不变的总序。该面积密度确定一阶壁位移的转换，尚未控制有限比例的宏观形变沿全网格的选择。
