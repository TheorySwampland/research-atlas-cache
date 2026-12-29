# 固定强度比下只比较对数增长率

`ising-c4-01` · Lacia。条件择律。对[前稿](detector.md)的热迹判据改变每层的份数和两类模板的权重。热迹差自己定标时，只需每层读一枚固定强度比。高斯定标时，只需两条切线的热迹差在指数率上相同。沿用[前稿输入](detector.md#可用的估计)，另用 t13s 的[共同首根恢复][first]。这些输入保留候选状态。未证明原格的对数振幅条件。

## 自定单位

设 $Y_R(h)=\sum_z h(z/R)\sigma_z$ 为题面原格的**未归一**磁化。对非负窗 $h$ 写
$$
       \widetilde T_{R,h}(x)=\sum_{k\ge1} E_1(x y_{R,k}(h)^2),
            \qquad E_1(u)=\int_u^\infty e^{-v}\frac{dv}v ,
$$
$y_{R,k}(h)$ 是 $E e^{itY_R(h)}$ 的正根，计重。取下文构造的一枚固定非负紧支光滑窗 $f$，写 $\check f(z)=f(-z)$。这两窗的支撑仅在原点相交。只用一个实函数
$$
             \widetilde J_R(s)=
              \widetilde T_{R,f+\check f}(1/s)-2\widetilde T_{R,f}(1/s)
                       \qquad (s>0).                              \tag{1}
$$
任意固定 $n\in\mathbb N$，当 $R$ 充分大时下列等式有唯一解 $s_R(n)>0$，
$$
                  \widetilde J_R(s_R(n))=e^n.
$$
预先任选一个固定的 $0<\alpha<1$。则 [Comparator C][statement] 等价于
$$
 \boxed{\quad
       \operatorname{osc}_{R\to\infty}
           \log\widetilde J_R(\alpha s_R(n))=o(n)
                         \qquad(n\to\infty).
 \quad}                                                             \tag{2}
$$
这里 $\operatorname{osc}_{R\to\infty}$ 是全正实半径的上极限减下极限。只在下文 (8) 给出的稀疏整数列上检验 (2) 也足够。系数 $\alpha$ 的选择不改变窗。原格磁单位乘任意依赖 $R$ 的正常数不改变 (2)。例如取 $\alpha=1/8$，只需在定标后把 $s$ 降至八分之一，两个读数在不同格距间允许有 $e^{o(n)}$ 的倍率差。另有预先固定所有强度的版本，见末节。

## 两个模板群

采用[前稿的模板对](detector.md#模板与固定光滑窗) $A=(u_A,v_A)$，并允许整对乘任意 $0<q\le1$ 的有理数。每层 $j$ 选两对 $A_j,B_j$ 及有理数 $\delta_j\in(0,1/8)$，每个这样的三元组无限次出现。模板在 $[-j,j]^3$，两片相距至少 $1/j$，按前稿的延后规则，对任一固定导数阶，充分晚层上的上界为 $j$。置
$$
 \begin{aligned}
    M_1&=10^4,\qquad M_{j+1}=M_j^3,\qquad
     b_j=e^{-M_j},\qquad d_j=e^{-M_j/2},\\
    D_j&=\lceil e^{\sqrt{M_j}}\rceil,\qquad a_j=e^{-D_j},\qquad
       N_j=\lfloor e^{\kappa M_j}\rfloor,\qquad \kappa=1/4,\qquad
       Q_j=\lfloor e^{\delta_j M_j}\rfloor .
 \end{aligned}                                                       \tag{3}
$$
以 $p=2^{-j} e_1+k d_j e_2$ 为中心，其中 $0\le k<N_j(1+Q_j)$ 取整数。前 $N_j$ 处选模板 $A_j$，后 $N_j Q_j$ 处选模板 $B_j$。在中心 $p$ 选模板 $A$ 表示给 $f$ 加上
$$
                     a_j u_A((z-p)/b_j)+a_j v_A((-z-p)/b_j).
$$
所有这些项相加给固定的 $f$。一层长度至多 $C e^{-M_j/8}$，每个支撑宽度至多 $C j b_j$，相邻支撑相距至少 $d_j/2$。同[前稿](detector.md)即得光滑性与支撑结论。

在证明中用高斯方差单位的切线 $X$。记
$$
      J_X(s;A)=T_{X,u_A+v_A}(1/s)-T_{X,u_A}(1/s)-T_{X,v_A}(1/s),
               \qquad J_X(s)=J_X(s;(f,\check f)).
$$
对每对模板 $A$，把 $J_X(s;A)$ 作为 $E_1(\lambda/s)$ 的和，合并相同根平方的整数系数。存在第一枚系数非零的 $\lambda_X(A)>0$，且该系数为正。事实上 $J_X(s;A)>0$，由[两窗热迹增量 (1)–(2)](addition.md)及 $G_X(u_A,v_A)>0$。所有根平方在有界段内有限，由[前稿 (8) 之后](detector.md#先读出每张表允许的比例)的指数尾比较可得
$$
          \lim_{M\to\infty}\frac1M\log J_X(1/(Mx);A)
                           =-\lambda_X(A)x\qquad (x>0).           \tag{4}
$$
在 $x$ 趋向任一固定正数时也成立。此处准许三组根有抵消。整对模板乘 $q$ 把 $\lambda$ 除以 $q^2$。

## 两段指数率

记 $c_Z(a)^2=E Z(\psi(\cdot/a))^2$，$Z^a(h)=Z(h(\cdot/a))/c_Z(a)$，见[前稿 (5)](detector.md)。设 $\eta>0$ 为该稿 (3) 中的分离指数，置 $\epsilon_0=\min(1/12,\eta/8)$。沿重复出现的三元组 $(A,B,\delta)$ 取层号 $j$，以下只用 $\delta<\epsilon_0$。对任意切线 $Z$，令
$$
        X=Z^{1/b_j},\qquad
        s=\frac{c_Z(1/b_j)^2}{a_j^2 M_j x}.
$$
只要 $s\le e^{2D_j+6M_j}$，有一致的**绝对误差**
$$
 \frac{J_X(s)}{2N_j}=J_Z(1/(M_jx);A)+
                Q_j J_Z(1/(M_jx);B)+O(e^{-\epsilon_0 M_j}).       \tag{5}
$$
这也是 $x$ 可以依赖 $j$ 的估计。具体用[前稿 (7)](detector.md#一层的展开)的三项拆分。

* 去尾费除以 $2N_j$ 以前至多
    $$
       C e^{2D_j+6M_j}\sum_{l>j}l^3 a_l b_l^3 N_l(1+Q_l),
    $$
    降得快于 $e^{-c M_j}$ 对任意固定 $c>0$ 都成立。
* 本层拆分费除以 $2N_j$ 后至多 $C(1+Q_j)(j b_j/d_j)^\eta$，故为 $O(e^{-\epsilon_0 M_j})$。
* 前层相互作用除以 $2N_j$ 后至多 $C N_j^{-1}\sum_{l<j} l^6 N_l(1+Q_l)=e^{-\kappa M_j+o(M_j)}$。

当 $Z$ 固定、$x$ 趋于固定正数且
$$
                F_Z(x)=\max\{-\lambda_Z(A)x,\ \delta-\lambda_Z(B)x\}
                          >-\epsilon_0
$$
时，由 (4)–(5) 及 $c_Z(1/b_j)\lesssim e^{5 M_j/2}$ 得
$$
              \frac1{M_j}\log J_{Z^{1/b_j}}
                    \left(\frac{c_Z(1/b_j)^2}{a_j^2M_j x}\right)
                              \longrightarrow\kappa+F_Z(x).       \tag{6}
$$
若 $F_Z(x)\le-\epsilon_0$，只能先取上界 $\kappa-\epsilon_0$。未把 (5) 的绝对误差当成对所有 $x$ 的相对误差。

## 自定标存在及其传递

$J_X(s)$ 在 $s>0$ 连续严格递增，零端为零，且
$$
                        \inf_X J_X(s)\longrightarrow\infty
                                         \qquad(s\to\infty).       \tag{7}
$$
取任意一张固定表及充分小的 $\delta$，在 (5) 中令 $M_jx=1$。右侧第一项在所有 $Z$ 上有一致正下界，由严格正性、固定窗连续性与切线紧性。左侧的 $X$ 取遍所有切线，$s$ 可统一上调至 $e^{2D_j+6M_j}$。随层号增大 $N_j\to\infty$，得到 (7)。

用原格高斯标准差 $A_R$，则 $\widetilde J_R(s/A_R^2)$ 是高斯单位下的读数，固定 $s$ 时沿实现 $X$ 的子列收敛到 $J_X(s)$。原格在充分大 $R$ 时两窗都采到非零站，故 $\widetilde J_R$ 本身严格递增。由 (7) 和子列紧性，每个固定 $n$ 的定标方程最终有解。对 $s_X(n)=J_X^{-1}(e^n)$，在真解两侧分别取固定点夹逼，得到 $A_R^2 s_R(n)\to s_X(n)$，并有
$$
            \widetilde J_R(\alpha s_R(n))\longrightarrow
                                     J_X(\alpha s_X(n)).
$$
因此固定 $n$ 的振幅恰为切线族上相应读数的振幅。特别地若 C 成立，(2) 的振幅逐项为零。

## 一次固定比例读出两枚指数的比

令 $\theta=(1+\alpha)/2$。取
$$
        n_j=\operatorname{round}
                 \big((\kappa+(1-\theta)\delta_j) M_j\big).         \tag{8}
$$
检验 (2) 时只须 $n=n_j$。固定两条切线 $Z,W$ 及任意两对模板 $A,B$。先把 $B$ 乘一个共同的有理小倍数，使
$$
    \frac{\lambda_Z(A)}{\lambda_Z(B)}<1-\frac{\alpha}{\theta},
         \qquad
    \frac{\lambda_W(A)}{\lambda_W(B)}<1-\frac{\alpha}{\theta}.
$$
这一步只在证明中选用已写入固定窗的模板。再取有理 $0<\delta<\alpha\epsilon_0/2$，沿三元组 $(A,B,\delta)$ 的无穷层列。对 $X=Z^{1/b_j}$，在 (6) 的变量下，
$$
      x_j^*=\frac{c_Z(1/b_j)^2}{a_j^2 M_j s_X(n_j)}
                           \longrightarrow\frac{\theta\delta}{\lambda_Z(B)}.
$$
事实上右侧给 $F_Z$ 取值 $(1-\theta)\delta>0$，第二条直线严格在上。在该点左右各取一个充分近的固定点，(6) 及 $J_X$ 单调性夹逼即得。改读 $\alpha s_X(n_j)$，相应 $x$ 除以 $\alpha$。按上述两个比值条件，此处第一条直线严格在上，其值大于 $-\epsilon_0$。故
$$
 \boxed{\qquad
    \lim_j\frac1{M_j}\log J_{Z^{1/b_j}}
                \big(\alpha s_{Z^{1/b_j}}(n_j)\big)
          =\kappa-\frac{\theta\delta}{\alpha}
                         \frac{\lambda_Z(A)}{\lambda_Z(B)} .
 \qquad}                                                            \tag{9}
$$
对 $W$ 有对应的等式。由 (2) 和 $n_j\asymp M_j$，两枚极限相同。撤去 $B$ 的共同倍数，得到全部模板的 $\lambda_Z/\lambda_W$ 是一个共同正常数。

## 首项可能抵消时的恢复

任取 $0\le h\le1$ 的非零紧支连续窗。选模板 $A_l=(u_l,v_l)$ 使 $u_l+v_l$ 在同一个有界支撑中弱 $L^2$ 趋于 $h$，$u_l,v_l$ 各自趋于 $h/2$。可按细立方的平均值选两块各有相应一半体积分数的有理子盒，留出趋零的相对缝隙，最后用小到 $L^2$ 误差趋零的卷积半径。局部二点算子紧，磁读数均方收敛，Wick 上盖给特征函数整收敛。若 $h$ 光滑，则两片的首根分别趋向 $2 y_1(h)$，合并窗的首根趋向 $y_1(h)>0$。用[首根存在和稳定性][first]，对两枚切线同时，充分大的 $l$ 均有
$$
                  \lambda_Z(A_l)=y_{Z,1}(u_l+v_l)^2 .
$$
因为另外两根严格较晚出现，首项未抵消。因此全部非负紧支光滑窗的首根比相同。经齐次性和截尾传至[首根恢复稿 (1)][first]的正高斯平移和，得到 C。关于其它正单位的非零弱切线，用[前稿的子列论证](detector.md#恢复磁场)即可。

## 强度全预定的版本

以高斯单位设 $J_R(s)=\widetilde J_R(s/A_R^2)$。取前稿的整数采样块
$$
       \mathcal M_j=[2D_j+4M_j,\,2D_j+6M_j]\cap\mathbb Z.
$$
另一个与 C 等价的条件为
$$
 \boxed{\qquad
       \sup_{m\in\mathcal M_j}\operatorname{osc}_{R\to\infty}
                     \log J_R(e^m)=o(M_j).
 \qquad}                                                            \tag{10}
$$
因为 $M_j\asymp(\log m)^2$ 在块上一致，若 $\limsup_R J_R(e^m)/\liminf_R J_R(e^m)$ 至多按任意固定次幂 $m^p$ 增长，就已足够。这里**无需**该比值趋一。也可在 (3) 改 $D_j=0$、不用卷积、取两片指示窗。此时 (10) 允许比值为 $e^{o(m)}$。指示版不对模板直接乘有理数，改为在同一有界支撑上按弱 $L^2$ 逼近来选择较弱的模板，如下所述。

**证明。** 固定 $Z,W$，取一对模板 $A,B$ 使 $\lambda_Z(A)<\lambda_Z(B)$，只规定 $Z$ 上的顺序。选有理 $0<\delta<\epsilon_0$ 足够小，满足
$$
        \frac{e\delta\lambda_Z(A)}
             {\lambda_Z(B)-\lambda_Z(A)}<\epsilon_0/2 .
$$
沿重复三元组，令 $m_j$ 为最靠近 $2D_j+2\log c_Z(1/b_j)-\log M_j$ 的整数。任意固定整数 $k$ 最终都有 $m_j+k\in\mathcal M_j$。抽子列使
$$
    \frac{c_Z(1/b_j)^2}{a_j^2 M_j e^{m_j}}\to r\in(0,\infty),
          \qquad
    \frac{c_W(1/b_j)^2}{c_Z(1/b_j)^2}\to d\in[0,\infty].
$$
在 $x=r e^{-k}$ 处，若 $F_Z(x)>-\epsilon_0$，则 (10) 迫使 $W^{1/b_j}$ 对应的对数读数除以 $M_j$ 也趋向 $\kappa+F_Z(x)$。这里 $d$ 不能为零或无穷。取一个充分小的固定 $x$。若 $d=0$，按 (5) 及单调性在 $W$ 一侧用任意固定小正参数 $x'$ 作下盖，其指数率可任意靠近 $\kappa+\delta$，严格高于所需值。若 $d=\infty$，改由任意大固定 $x'$ 上盖，其指数率至多 $\kappa-\epsilon_0$，也矛盾。故 $0<d<\infty$，由 (6) 及其后的上界得到
$$
           F_Z(x)=F_W(d x)\quad
                   \text{于全部满足 }F_Z(x)>-\epsilon_0
                         \text{ 的 } x=r e^{-k}.
$$
充分小的 $x$ 先给 $\lambda_Z(B)=d\lambda_W(B)$。再取严格大于 $\delta/(\lambda_Z(B)-\lambda_Z(A))$ 的第一枚几何点，按 $\delta$ 的选取仍有 $F_Z(x)>-\epsilon_0$。该点第一条直线严格在上，而两边的第二条直线已相同，故 $\lambda_Z(A)=d\lambda_W(A)$。如果原先 $W$ 上有严格顺序，交换 $Z,W$ 也可。若两条切线各自的两值都相等，比值结论直接成立。这样对任意两对模板得到了共同的比，再按上一节恢复 C。逆向仍是各个固定参数的振幅为零。

指示版中模板直接遍历两枚相距正数的非空有理盒有限并，即可在 (10) 中使用上述顺序论证。由于 $M_{j+1}=M_j^3$ 和 $b_l^3 N_l(1+Q_l)\lesssim e^{-21M_l/8}$，(5) 的去尾估计仍成立，边界仍零测。若也要使用自定标版 (2)，对任一 $A,B$ 可另取一份两片各自弱逼近 $q h/2$ 的模板 $B'$，$h$ 固定非零、光滑、非负、紧支且不超过一，$q$ 小到其合并首根足够晚。由上节的无抵消论证，$\lambda_Z(B'),\lambda_W(B')$ 可以同时任意大。把 (9) 分别用于 $A,B'$ 及 $B,B'$，即可得到 $A,B$ 的共同比。

## 失效时的量级

若 C 失败，(9) 给一列 $n_j$，在两条可随层号重标的实际切线之间，$\widetilde J_R(\alpha s_R(n_j))$ 的上下极限比至少为 $e^{c n_j}$，其中 $c>0$ 可以依赖那两条初始切线。由 (10)，在固定强度版本也有某列 $m\in\mathcal M_j$ 的比值至少为 $e^{c'M_j}$。两条结论针对这里构造的固定窗。用于尝试证明 C 时，需要对这两种增长中的一种给出实际原格的排除估计，普通的分离上盖 (3) 或热迹的单侧单调性并未排除它们。

[first]: ../../20261211-tangent-uniqueness/field/first-zero.md
[statement]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限
