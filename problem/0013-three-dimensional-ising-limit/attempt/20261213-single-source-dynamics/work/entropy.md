# 体窗局部重叠的三半阈值

## 结论

固定题定临界模型。取任何实际磁切线 $X$，允许乘正常数。$X(e^h\cdot)$ 使用含 Jacobian 的拉回约定。定义
$$
  H_X=\left\{h\in\mathbb R:\ \exists c>0,\ \exists\text{非空开盒 }D,\quad
   \mathcal L(X|_D)\ \text{与}\ \mathcal L(cX(e^h\cdot)|_D)
                         \text{有非零公共子测度}\right\}.
$$
这是**一份完整体场样本**的重叠，单窗边际或固定有限网格的重叠不够。各次允许不同的 $D,c$，不要求重叠量有统一下界。

在下述候选输入下，有如下二分。

* 若 $H_X$ 含两个 $\mathbb Q$ 线性无关的实数，则 $H_X=\mathbb R$。有一枚实际尺度协变切线 $Q$ 和 $\Delta=\Delta_Q$，以适当常数给 $Q$ 定标后，$r^\Delta X(r\cdot)$ 在每个有界盒的总变差距离以幂速趋于 $Q$。重叠的振幅只能为 $c=e^{\Delta h}$。若 $X$ 非固定，则 $Q$ 处有一个**非热**的翻号偶标量初级态，反向首能量满足
  $$
                    \lambda_1+\gamma\le d<3/2 .                    \tag{1}
  $$
  其中 $\lambda_1$ 为热能量，$\gamma>0$ 为热余量。$X$ 与 $Q$ 在每个有界体盒上相互绝对连续。给定盒外，$X$ 的局部律是 $Q$ 的条件律乘一个有限本征场指数势再归一化，势的最高项有能量 $d$。
* 其余情形 $H_X$ 包含在 $\mathbb Q h_0$ 中，至多可数。因而除至多可数个倍率外，不论振幅如何调节，$X$ 与伸缩后的律在**每个**非空开盒上都互相奇异。任意时间区间内可取一个无孤立点的紧时间集，使其中不同时间的场在任意开盒、任意单位下两两奇异。事实上枚举非零例外差及其相反数，在第 $n$ 步把每一现有闭子区间换成两个互不相交的小闭子区间，使任意两个新中心的差避开前 $n$ 个例外，缩短区间以保持避开且直径小于 $2^{-n}$ 即可。这里没有把两两奇异当作未知连续标签的可测精确恢复。

因此，在[反向首能级](../../20261211-conformal-locality/escape/level.md)假设下，已有的 $d<3/2$ 局部等价充分条件有**逆命题**。恰在这一级以下才容许**哪怕一个**非平凡倍率的局部体重叠。特别处理了临界值 $d=3/2$。不需要预设首态与两磁点耦合非零，亦不需要 $3-d<\lambda_1$。后一个条件只在 $d\ge2$ 时使用，在那里自动满足。

采用下列候选输入和各自前件。

* t13s [锐面分隔](../../20261211-tangent-uniqueness/fk/sharp.md)，结果库 `sharp-coordinate-trace`，以及 t16w [任意局部函数](../../20261211-conformal-locality/field/base.md) (1)、(3) 及其两端版本。滑动磁指数为 $1/2<\alpha\le\beta<3/4$。
* t16w [停留距离](../../20261211-conformal-locality/choice/beta/residence.md)、[变精度传递](../../20261211-conformal-locality/escape/transport.md)、[反向首能级](../../20261211-conformal-locality/escape/level.md)、[短距极限](../../20261211-conformal-locality/escape/limit.md)、[磁矩一次项](../../20261211-conformal-locality/escape/variation.md)、[反演检验](../../20261211-conformal-locality/escape/riesz.md)。只用首能级稿允许其它低能态的版本，不假定零和三之间只有热态。
* 当 $d<2$ 时用 t16w [真面导数](../../20261211-conformal-locality/escape/trace/score.md)、[有限组面](../../20261211-conformal-locality/escape/trace/screen.md) 的条件得分构造。只有得到 $d<3/2$ **之后**才用[体场](../../20261211-conformal-locality/escape/trace/volume.md)和[精确条件律](../../20261211-conformal-locality/escape/trace/gibbs.md)。

主要新步骤是第 2 节的条件 Hellinger 总预算与第 4 节的一列平行面试验。前者利用最近邻模型的锐面 Markov 性和稀有事件相对混合，后者用反射把跨面投影的全部相关系数转为同一个正核。

## 1. 从一份重叠到短距幂速

设 $P,P'$ 是两份容许换单位的实际切线，在某开盒的限制有质量 $\eta>0$ 的公共子测度。对任意固定有界盒 $D$，考虑 $rD$ 上的一项读数 $U$。用平移不变性，在重叠区内的内立方放入 $N\asymp r^{-3}$ 个平移副本，中心间距至少为盒径的充分大常数倍。可将 $U$ 翻号偶化，保留两侧均值。令 $\bar U$ 为各副本平均。由有正距两端的相对偶混合上盖，间距 $l$ 处协方差绝对值至多 $C(r/l)^{4\alpha}(E|U|)^2$。因 $4\alpha<3$，
$$
         \operatorname{Var}_P\bar U\le C r^{4\alpha}E_P U^2
$$
且另一端同样。把两端的均方偏差都限到公共子测度，得
$$
       |E_PU-E_{P'}U|
       \le C_{\eta,D} r^{2\alpha}
                   (\|U\|_{L^2(P)}+\|U\|_{L^2(P')}).                \tag{2}
$$
常数不随读数变化。以指示函数代入得总变差的幂速；对磁窗的平方代入，Wick 界给二阶矩的相对幂速。各盒可以放在不同位置。

取 $h_i\in H_X$ 对数不共度。由平移、换单位和反向换元可设 $h_i>0$，匹配振幅为 $c_i$。令 $\Delta=(\log c_1)/h_1$，记 $Z_s=e^{\Delta s} X(e^s\cdot)$，$P_s=\mathcal L(Z_s)$。由 (2) 有
$$
           \|P_{s+h_1}-P_s\|_{\mathrm{TV},D}\le C_D e^{2\alpha s}
                            \qquad(s\to-\infty).
$$
沿 $s-nh_1$ 望远镜得到周期 $h_1$ 的局部总变差极限 $Q_s$，误差 $O_D(e^{2\alpha(s-nh_1)})$ 对 $s\in[0,h_1]$ 一致。固定正紧支探针的标准差沿同列由相对幂速给上下正常数及同阶收敛。故由通常磁切线紧性和矩界，各 $Q_s$ 确为实际切线换单位后所得，且 $Q_{s+t}$ 正是 $Q_s$ 作用 $Z\mapsto e^{\Delta t}Z(e^t\cdot)$ 的像。特别 $Q_s$ 弱连续。第二个重叠给 $Q_s$ 与 $(c_2 e^{-\Delta h_2})Q_{s+h_2}$ 同律。迭代并使用探针标准差的一致双边界，得 $c_2=e^{\Delta h_2}$。两个周期迫使 $Q_s=Q$ 恒定。对任何其它 $h\in H_X$ 同样得 $c=e^{\Delta h}$。

以 $Q$ 的相同单位比对，$P_s$ 在固定盒上以 $O(e^{2\alpha s})$ 的总变差趋于 $Q$。用 (2) 的相对矩结论于双窗乘积亦有相同速度，所需正下界由二点比较给出，紧倍率上一致。按停留稿换到双窗单位时，白噪声报告仍有幂速。确实先对两律使用相同增益，加噪不增总变差；在 $Q$ 一端，把增益从 $1+O(e^{2\alpha s})$ 调到一，用[报告密度的 Wiener 展开](../../20261211-conformal-locality/field/base.md) (5)–(6)，稍大固定增益的密度二次范数有界，故变动代价是 $O(e^{2\alpha s})$。于是停留距离 $b(-T)=O(T^{-3})$。

若 $X$ 非固定，就有上述首能级 $d\in[\lambda_1+\gamma,3)$ 和 $Y\ne0$。若 $d\ge2$，则 $3-d\le1<\lambda_1$，磁矩一次项与反演检验给一组互离磁窗的乘积，在 $P_{\log r}$ 和 $Q$ 间均值差有非零的 $r^{3-d}$ 首项。这里可用互异点紧集的一致极限选取小窗。另一方面，沿第一倍率使用 (2) 和矩上盖再望远镜，差至多 $O(r^{2\alpha})$，矛盾。故 $d<2$。

若起初已知 $b(-T)=O(T^{-3})$ 和短距端 $Q$，但只给一项 $h>0$ 的重叠，则先沿该项作上述望远镜。所得周期极限按双窗归一后处处是 $Q$，故它只能是 $a(s)Q$，其中 $a(s+t)=e^{(\Delta-\Delta_Q)t}a(s)$。周期性给 $\Delta=\Delta_Q$ 且 $a$ 为常数。于是以上证明和下文都只需这一项重叠。

## 2. 一份重叠给出的条件 Hellinger 预算

本节独立于短距极限。仍取 $P,P'$ 如 (2)。在重叠开盒内取闭立方，边长 $r_0$。给定整数 $b\ge2$，按每轴 $b$ 等分迭代；$\mathcal F_j$ 为第 $j$ 层全部胞壁的磁迹资料，包含更早各层，胞宽 $r_j=r_0 b^{-j}$，胞数 $N_j=b^{3j}$。均在原体场上用共同的薄层逼近版本取迹。各胞内层新面是下一次 $b$ 等分所加的轴向分隔面在该胞内的部分，去掉已有边界。

对一个 $j$ 层胞 $C$，记两律在相同胞壁迹 $\xi$ 下的内层新面条件分布为 $K_C(\xi),K_C'(\xi)$，设
$$
    A_C(\xi)=\int(\sqrt{dK_C}-\sqrt{dK_C'})^2\in[0,2],
    \qquad T_j=\sum_C A_C,\qquad \mu_j=E_P T_j .
$$
核采用同尺度平移相容的版本，禁止在给定真实胞壁后再用其它胞的信息。零质量例外记录上任取固定概率核。可对两律同时使 $A_C$ 翻号偶。以下证明
$$
              \boxed{\quad\sum_j \mu_j
                 =\sum_j N_j E_P A_{C_j}<\infty .\quad}            \tag{3}
$$
$C_j$ 是任一该层胞。两律可交换。特别 $E_P A_{C_j}=o(r_j^3)$，允许任意固定 $b$。证明不能只把整盒总变差当成单胞误差。

**沿公共部分的预算。** 在 $P$ 下，令 $Z_j$ 是 $P'|_{\mathcal F_j}$ 对 $P|_{\mathcal F_j}$ 的绝对连续部分密度的平方根。锐面分隔给定旧骨架后，各胞新资料的条件律为各自条件核的乘积。因而
$$
 E_P[Z_{j+1}\mid\mathcal F_j]
             =Z_j\prod_C(1-A_C/2).
$$
该式可用两端相对于平均测度的密度在各纤维上直接分解，奇异部分不贡献亲和度。$Z_j$ 非负超鞅，其极限在一件正 $P$ 概率事件上严格正。确实公共子测度对 $P$ 的密度在 $\mathcal F_j$ 上的条件均值为 $Z_j^2$ 的下界，极限的期望仍为 $\eta$。望远镜给 $\sum_j Z_j(1-\prod_C(1-A_C/2))<\infty$ 几乎处处。利用乘积至多 $e^{-T_j/2}$，知道
$$
                         P\big\{\sum_j T_j<\infty\big\}>0 .         \tag{4}
$$

**从公共事件到期望。** 先在同一层用 $A_C^2\le2A_C$ 和相对偶混合，得到
$$
             \operatorname{Var}_P T_j\le C\mu_j+C b^{-4\alpha j}\mu_j^2 .
$$
相邻胞直接用一阶矩；远胞依赖用相对界，因而有 $\mu_j^2$。若 $\mu_j$ 无界，取发散子列将与 (4) 矛盾，故 $\sup_j\mu_j<\infty$。

给定 $k>j$，按小胞距旧骨架的距离 $l$ 分组。若 $l\ge C_0 r_k$，以整个旧骨架读数 $T_j$ 为远端，单端相对界给
$$
       |\operatorname{Cov}_P(T_j,A_C)|\le
                    C(r_k/l)^{2\alpha}\mu_j E_PA_C .
$$
若 $l<C_0 r_k$，展开 $T_j$。离小胞 $O(r_j)$ 的大胞只有有界多个，每一项用 $A_{C'}\le2$。其余各项用相对混合给总上界 $C\mu_j E_P A_C$。因此近处亦有 $C(1+\mu_j)E_PA_C$ 上界。距旧骨架在每个宽 $r_k$ 距离带内的小胞比例至多 $C r_k/r_j$，且 $2\alpha>1$，故
$$
     |\operatorname{Cov}_P(T_j,T_k)|\le C(1+\mu_j)\mu_k b^{j-k}.
$$
合并得到 $\operatorname{Var}_P\sum_{j\le n}T_j\le C\sum_{j\le n}\mu_j$。若右侧和发散，部分和依概率趋无穷，再次违反 (4)。证毕。

下文对 $P=\mathcal L(X),P'=\mathcal L(e^{\Delta h}X(e^h\cdot))$ 使用 (3)，$h>0$ 固定。换至单位胞 $D$ 后得到 $s_j=\log r_j$ 与 $s_j+h$ 两端的条件 Hellinger 平方期望为 $o(e^{3s_j})$。可以平移至同一中心，不要求 $h=\log b$。


## 3. 若首能量至少三半，内部分隔面的得分会被迫有统一上盖

反设 $3/2\le d<2$，写 $a=3-d$，故 $1<a\le3/2$。取单位胞 $D=(0,1)^3$，$\mathcal C$ 为胞壁迹，$\mathcal G$ 为胞壁和 $b$ 等分的所有内面。先固定 $b$，各常数可依赖它，最后要取得一个与 $b$ 无关的上盖。对 $P_s$ 读点迹
$$
             \Theta_s(x)=e^{3s}\Theta_X(e^s x)
$$
的分离插入。$H_s^{\mathcal G}, H_s^{\mathcal C}$ 为两份面资料的伸缩得分。对 $\mathcal A=\mathcal G,\mathcal C$ 定义
$$
     I_s^{\mathcal A}=\int_D \Pi_{\mathcal A}^{P_s}\Theta_s(x)\,dx ,
     \qquad
     I_Q^{\mathcal A}=\int_D \Pi_{\mathcal A}^{Q} O_Y(x)\,dx .       \tag{5}
$$
$\Pi$ 表条件期望。插入点先与所读面分开，故被投影的是有间隙的点代表。积分取去掉面附近后在二次空间的极限。没有在三半或其上假定存在体随机变量 $O_Y(\mathbf1_D)$。

**面的次数与有界性。** 由有限组面稿与真面导数稿，对任一 $1<\nu<\min(a,2\alpha)$，
$$
      \|H_s^\mathcal A\|_2=O_{\mathcal A}(e^{\nu s}),\qquad
        \operatorname{Hell}(P_s|_\mathcal A,Q|_\mathcal A)
                                   =O_\mathcal A(e^{\nu s}).
$$
(5) 则有更好的估计
$$
     \| I_s^{\mathcal A}\|_2\le C_\mathcal A e^{as},\qquad
     \| I_Q^{\mathcal A}\|_2\le C_\mathcal A .
$$
具体地，在距各面并集 $u$ 至 $2u$ 的二幂带内取半径 $u/8$ 的外投影，$e^{-as}\Theta_s$ 和 $O_Y$ 的这种代表二次范数均至多 $C u^{-d}$，前者用首能级稿 (2)，后者用短距极限稿的球面本征态表示。若两中心距大于 $u/4$，两代表的配对按分离插入是至多 $C|x-z|^{-2d}$。其余用二次范数。带体积至多 $C_\mathcal A u$，故先积分再作投影的范数平方至多
$$
        C_\mathcal A u\left(u^{3-2d}+\int_{u/4}^{4} t^{2-2d}dt\right).
$$
平方根按 $u$ 可和，且面附近尾在 $s\to-\infty$ 一致小。$\mathcal A=\mathcal C$ 的常数只由固定胞壁决定。

**外部消去与短距极限。** 有
$$
 H_s^{\mathcal G}-H_s^{\mathcal C}
                          = I_s^{\mathcal G}-I_s^{\mathcal C}.       \tag{6}
$$
按真面导数及有限组面稿，得分是全空间迹插入积分在所读资料上的投影。$x$ 在胞外时先取与闭胞分开的壳代表，给定胞壁后它与内部资料条件独立，所以两投影相同。按共同截断相减即得 (6)。对固定有界连续面柱函数 $F$，
$$
            e^{-as} E_s[F I_s^{\mathcal G}]
                           \longrightarrow E_Q[F I_Q^{\mathcal G}]. \tag{7}
$$
只需验证面外固定正距的插入收敛，再用上述一致薄层估计。面窗先沿法向作薄层平均，场的二次误差由二点上盖 $C |x-y|^{-2\beta}$、分离二点收敛及 $2\beta<2$ 控制。具体先取 $s\to-\infty$ 的上极限，再送薄层宽度到零，用同一二维近对角截断控制真面、薄层的全部混合二矩。本步可先用有界 Lipschitz 柱函数。对带缓冲的点代表，二次范数一致有界，故逼近误差可用 Cauchy 去掉。薄层观测直接用短距极限稿 (1)，系数 $e^{-as}\Theta_s$ 正是 $e^{ds}\Theta_X(e^s\cdot)$，固定磁幅按第一节换算。

**消去边界边际的漂移。** 令 $k_s=E_s[F|\mathcal C]$，$k_*=E_Q[F|\mathcal C]$，各用固定的有界 Borel 版本。设 $D_F(s)=E_s(F-k_*)$。两份联合律及其边界边际的平方根距离给
$$
                  \|k_s-k_*\|_{L^2(P_s)}\le C_F e^{\nu s}.         \tag{8}
$$
例如把联合平方根密度按边缘及条件部分相乘；保持第一份边缘不动，条件部分换成第二份，平方根距离至多为原联合距离与边缘距离之和。即使在第二份边缘零质量的地方也可任取概率核。条件均值差由有界性和条件平方根距离控制。

面导数的区间积分式也用于 $k_*$ 这样的固定有界 Borel 函数，这是按[有限表引理](../../20261211-conformal-locality/escape/trace/equivalence.md)在两端边缘及区间积分律的共同空间逼近得到。因此几乎处处
$$
 \begin{aligned}
     D_F'(s)&= E_s F(I_s^{\mathcal G}-I_s^{\mathcal C})
                              +E_s[(k_s-k_*)H_s^{\mathcal C}],\\
      |E_s[(k_s-k_*)H_s^{\mathcal C}]|&\le C_{F,\mathcal G}e^{2\nu s}.
 \end{aligned}                                                      \tag{9}
$$
另一方面，沿第 2 节的 $s_j$，以 $\pi_s=P_s|_\mathcal C$ 记边缘，
$$
 D_F(s+h)-D_F(s)
   =\int(k_{s+h}-k_s)d\pi_s+
                \int(k_{s+h}-k_*)\,d(\pi_{s+h}-\pi_s).
$$
首项由 (3) 是 $o(e^{3s/2})$。次项按平方根差及和分解，以 Cauchy 和 (8) 给 $O_{F,\mathcal G}(e^{2\nu s})$。这里 (8) 的 $k_{s+h}-k_*$ 在 $\pi_s$ 下也有同阶界，用有界性和两边缘的 Hellinger 距离即可。核的例外版本在 (3) 与此处一致。于是
$$
      D_F(s_j+h)-D_F(s_j)=o(e^{a s_j}).
$$
把 (9) 从 $s_j$ 积至 $s_j+h$，除以 $\int_{s_j}^{s_j+h} e^{at}dt$。按 (7) 第一项中的 $\mathcal G$ 部分趋于 $E_Q F I_Q^\mathcal G$。边界部分用 Cauchy，以 $C_\mathcal C$ 乘 $\|F\|_{L^2(P_t)}$ 作界，后者趋于 $\|F\|_{L^2(Q)}$。误差趋零。故
$$
      |E_Q F I_Q^\mathcal G|\le C_\mathcal C\|F\|_{L^2(Q)},
      \qquad \boxed{\ \|I_Q^\mathcal G\|_2\le C_\mathcal C\ }.       \tag{10}
$$
最后用面柱函数二次稠密。**上界不随 $b$ 增长**。这里没有要求边界条件均值在不同场律之间逐点收敛。

## 4. 平行面试验与三半端点

以下完全在 $Q$ 上。由胞壁 Markov 性，(5) 中 $\mathcal G$ 增加整个闭胞外的场资料，不改变 $I_Q^\mathcal G$。对每个内点用留在胞内且避开骨架的小球代表即得，再取积分极限。因此在 (10) 的配对中也可用这些内面延长成的**整张平面**，无需截断远处平面预测。公共直线或方片边缘不影响整面线性磁迹，因二点核在二维局部可积。

令 $\delta=1/b$，取高度 $z_i=i\delta\in[1/3,2/3]$ 的平行面 $\Pi_i$，数量 $N\asymp b$，写 $J=[1/3,2/3]^2$。用二维坐标 $y$ 和竖直坐标 $z$。定义
$$
     U_i(y)=E_Q[O_Y(y,z_i+\delta)\mid\Pi_i],
       \qquad W_b=\frac1N\sum_i\int_J U_i(y)\,dy .
$$
投影前取距面分离的点代表，二次范数至多 $C\delta^{-d}$。反射使 $+\delta$ 和 $-\delta$ 的条件代表相同。由整面 Markov 性、$Q$ 的标量初级二点函数，
$$
 \begin{aligned}
 E_Q[U_i(y)U_j(y')] &=
    \frac{\|Y\|^2}{(|y-y'|^2+(|z_i-z_j|+2\delta)^2)^d},\\
 \langle O_Y(y',z) U_i(y)\rangle_Q&=
    \frac{\|Y\|^2}{(|y-y'|^2+(|z-z_i|+\delta)^2)^d}
                     \qquad (z\ne z_i).
 \end{aligned}                                                       \tag{11}
$$
首行 $i\ne j$ 时将两点分别放到两面外侧，按两次条件独立撤投影；$i=j$ 时用反射后的两侧。次行亦把投影来源放到异侧。配对时可任意缩小各点代表球，因测试始终在相应的球外。

置 $L_b=b^{2d-3}$ 若 $d>3/2$，$L_b=\log b$ 若 $d=3/2$。第一式对二维差变量积分并对高度求和，给
$$
      E_Q W_b^2 \le \frac C{b^2}
                   \sum_{i,j}((|i-j|+2)\delta)^{2-2d}
                     \le C' L_b .
$$
第二式在 $D$ 积分后，每个 $y\in J$ 和 $i$ 都可保留以 $(y,z_i)$ 为心、半径从 $2\delta$ 到 $1/8$ 的球环。正性给
$$
        E_Q[I_Q^\mathcal G W_b]\ \ge\
              c \int_{2\delta}^{1/8}u^{2-2d}du
                    \ \ge\ c' L_b
                         \quad(b\text{ 充分大}).
$$
固定 $b$ 时，用 (5) 的去面截断极限得到该积分；(11) 的核有 $\delta$ 缓冲。故 $\|I_Q^\mathcal G\|_2^2\ge c L_b\to\infty$，违反 (10)。三半端点恰由调和和的对数发散排除。

## 5. 对剩余分支的限制

由此 $d<3/2$。首能级稿给 $w(u)=O(u^{3-d})$，故满足体场稿的积分条件，平移放大后的各律与 $Q$ 在每个有界盒互相绝对连续，$H_X=\mathbb R$。[精确条件律 (1)–(2)](../../20261211-conformal-locality/escape/trace/gibbs.md)给出
$$
 \frac{d\pi_s^D(\cdot\mid\mathcal C)}
      {d\pi_Q^D(\cdot\mid\mathcal C)}
   =\frac{e^{V_s(D)}}{E_Q[e^{V_s(D)}\mid\mathcal C]},\qquad
 V_s(D)=\sum_{0<E_v\le d}
       \frac{c_v e^{(3-E_v)s}}{3-E_v}\,O_v(\mathbf1_D).
$$
能量 $d$ 的向量非零，且与热态不同。也可直接采用该组[压强和熵密度](../../20261211-conformal-locality/escape/trace/pressure.md)的结论。

特别，若能证明实际磁切线在两个对数不共度的倍率下有上述局部重叠，且每个可能的短距固定点在 $(0,3/2)$ 没有热态以外的翻号偶标量初级态，便排除了所有非固定运动，再调用 07 [排除慢漂移](../../20261211-ising-c4-07-radial-comparison/drift/length.md)的前提即可得 C。这里所需的谱区间只到严格三半。局部重叠和这一谱缺口都未证。有限上盒维约束的是弱观测下的场律参数，它本身没有给出局部绝对连续性，也没有给原格的局部总变差上盖。

