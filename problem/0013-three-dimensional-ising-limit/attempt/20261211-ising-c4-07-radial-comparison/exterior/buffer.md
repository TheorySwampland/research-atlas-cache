# 在原面恢复外部随机记录

Lacia，ising-07。使用[底面估计 (1)–(3)](background.md)及其中各项候选输入。保持边长 $R$ 的原格方片 $\Lambda$，底面律 $\pi$，允许 $\Lambda$ 外给定任意固定图样，所得条件律为 $\nu$，包括所需的体记录。对 $W\subset\Lambda$ 定义
$$
   V_W(F)=E_\nu\operatorname{Var}_\nu(F\mid \xi_{\Lambda\setminus W}),
   \qquad \mathcal E^\nu_S(F)=\sum_{i\in S} E_\nu |\nabla_i F|^2.
$$
用全差约定。取同心内方片 $U\Subset\Lambda$，距边缘至少固定正比例 $R$，相对边长有正下盖。设 $F$ 为实递增、只读 $\Lambda$ 的函数，$|F|\le M$，并有如下局部方差控制。每个 $1\le t\le C R$ 的二幂，取平面边长 $t$ 的格网。每格 $T$ 配一枚 $W_T\subset\Lambda$，含 $T$ 及其 $2t$ 邻域与 $\Lambda$ 的交，边长至多 $C' t$，这些方片重叠度一致有界。只计碰到 $\Lambda$ 的格。设
$$
                \sum_T V_{W_T}(F)\le C_0 t/R .                       \tag{1}
$$
$C$ 可取八，大档 $W_T$ 直接取 $\Lambda$。这类覆盖可先将所需交集装入尽量居中的方片，靠边向内平移。下文各常数允许依赖固定几何、$C_0,M$，均与 $R$ 无关。

## 结论

存在只读 $\Lambda$ 的实函数 $\widehat F$，$|\widehat F|\le M$，在**未钉扎的原面律**上满足
$$
 \boxed{\begin{aligned}
       \mathcal E^\pi_U(\widehat F)
                     &\le C\mathcal E^\nu_\Lambda(F),\\
       R\,\mathcal E^\pi_{\mathbb Z^2}(\widehat F)
                     &\le C\big(1+R\,\mathcal E^\nu_\Lambda(F)\big).
 \end{aligned}}                                                     \tag{2}
$$
再取[底面估计 (3)](background.md)的磁窗 $H_R$。对任何 $m\ge\epsilon R$，以及高度 $m$ 整面上的任一有界实读数 $Z$，有
$$
 \boxed{\quad
     E_\nu|\operatorname{Cov}_\nu(F,Z\mid \xi_{\Lambda\setminus U})|
       \le C_\epsilon\|Z\|_\infty\,
         E_\pi\!\left[\widehat F
                    \big(H_R-E_\pi[H_R\mid\xi_{U^c}]\big)\right].
         \quad}                                                     \tag{3}
$$
含体窗的原面期望按原三维律作。$U^c$ 指整面去掉 $U$。此步把可能很稀有的外部图样转为原面上的联合梯度控制，代价是平均两条中间边界。

## 固定两条边

取同心方片
$$
                     U\Subset U'\Subset I\Subset\Lambda .
$$
$U'$ 与 $I$ 的半宽各在一个长为固定正比例 $R$ 的区间中独立均匀选择，三段间距各至少 $cR$。取整数格宽，$R$ 足够大。将 $\Lambda$ 内图样写为 $(u',e,c_1)$，分别在 $U', E=I\setminus U', C_1=\Lambda\setminus I$ 上，$u'\supset u=\xi_U$。取
$$
       F_{U',I}(u',e)=\int F(u',e,c_1)\,\nu(dc_1\mid e),
         \qquad \widehat F=\operatorname{avg}_{U',I} F_{U',I}.
                                                                    \tag{4}
$$
$c_1$ 在给出 $e$ 后独立抽取，**不再**按 $u'$ 改变其分布。由两处正比例间隙及共同实场赔率，有固定双向密度界
$$
              \pi(du',de)\nu(dc_1\mid e)
                         \asymp \nu(du',de,dc_1).                    \tag{5}
$$
第一步在 $I$ 与 $\Lambda^c$ 间比较 $\pi,\nu$，第二步在给出 $e$ 后比较 $U'$ 与 $C_1$。同理，若只取 $U$ 外的边际，$\pi(d(u'\setminus u),de)\nu(dc_1\mid e)$ 与 $\nu(d(u'\setminus u),de,dc_1)$ 也一致可比。

证明 (3) 时，固定 $U',I$。先在 $\pi$ 下给出 $U$ 外的整面图样 $\tilde\eta$，再按 $\nu(dc_1\mid e)$ 抽取给定背景中的 $U$ 外图样 $\eta$，保持 $I\setminus U$ 不动。在[底面估计 (3)](background.md)取函数 $u\mapsto F(u,\eta)$。右边的 $\tilde h$ 只用 $\tilde\eta$，故对 $c_1$ 积分后即得到 $F_{U',I}$ 与真实 $h_R$ 在给定 $U$ 外的条件协方差。左边的绝对值用 (5) 的边际下盖。再对两半宽取平均得 (3)。

## 单站变化

对 $i\in U'$，(4) 的被积函数作全差即可。$i\in E$ 时，全差拆成在 $\nu(dc_1\mid e^{i,+})$ 下取 $F$ 的全差及一份条件律变化，
$$
      S_i=E_{\nu(\cdot\mid e^{i,-})}
                   \left[F(u',e^{i,-},c_1)\,(L_i(c_1)-1)\right],
      \qquad
      L_i=\frac{d\nu(c_1\mid e^{i,+})}{d\nu(c_1\mid e^{i,-})}.
$$
上标 $i,\pm$ 只改对应站。$i\notin I$ 时全差为零。由 Jensen、(5) 和单站有限能，全部直接差的平方和至多 $C\mathcal E^\nu_\Lambda(F)$，已给出 (2) 首行。剩下只需控制各 $S_i$ 对两半宽的算术平均。

固定 $i\in E$，设
$$
                 d\le\operatorname{dist}(i,E^c)<2d ,
$$
$d\ge1$ 为二幂。用 $\mathscr C_t$ 表 $c_1$ 中距 $i$ 至少 $t$ 的全部自旋。取 $t=d,2d,4d,\ldots$，记 $L_{i,t}=E[L_i\mid\mathscr C_t]$，仍用负号下的条件律。它正是只给该组远资料时两条件边际的密度比，故由[底面估计 (2)](background.md)
$$
           |L_{i,t}-1|\le C a_i(d)(d/t)^\alpha .
$$
$L_{i,d}=L_i$，$t>2R$ 时 $L_{i,t}=1$。将 $L_i-1$ 分为 $L_{i,t}-L_{i,2t}$，记对应项为 $S_{i,d,t}$。不在该 $d$ 档的 $i$ 取零。选 $t$ 网格中含 $i$ 的 $T$，令
$$
               Z_T=E_\nu[F\mid\xi_{\Lambda\setminus W_T}].
$$
在 $u',e^{i,-}$ 固定后，$Z_T$ 作为 $c_1$ 的函数可由 $\mathscr C_{2t}$ 读取。因此 $F$ 可换成 $F-Z_T$ 而不改 $S_{i,d,t}$。由上述逐点上盖和 Jensen，
$$
    E_\pi |S_{i,d,t}|^2
       \le C (d/t)^{2\alpha}\,
                  E_\nu\big[a_i(d)^2 |F-Z_T|^2\big].                \tag{6}
$$
这里先把 $e^{i,-}$ 在 $\pi$ 下的平均换为实际 $e$ 的平均，费用由有限能支付，再用 (5)。$a_i(d)$ 只读 $E$，本身的站符号亦可改为实际值。右侧已在同一份 $\nu$ 下。

## 用两枚半宽的平均消去边缘

取嵌套的二幂格网，令 $B\subset T$ 为一枚边长 $d$ 的子格。只要该格有站可能落在当前 $d$ 档，整个格距 $\Lambda^c$ 至少有固定倍数 $d$ 的缓冲，或可只取格中有这种缓冲的站。确切地，所有可能参与的 $i$ 都满足 $\operatorname{dist}(i,\Lambda^c)\ge cR$，其 $a_i(d)$ 的支撑还与 $\Lambda^c$ 隔开至少 $cR$，因为 $\operatorname{dist}(i,E^c)\ge d$ 且 $I$ 离外界有缓冲。对这些固定站的并集，可由共同实场赔率把[底面估计 (1)](background.md)传到 $\nu$。对 (6) 先在 $B$ 内求和再作 Cauchy，利用 $|F-Z_T|\le 2M$，得到
$$
          \sum_{i\in B}E_\pi |S_{i,d,t}|^2
                \le C (d/t)^{2\alpha}d^{-1}\, V_{W_T}(F)^{1/2}.
                                                                    \tag{7}
$$
这里对同一 $B$ 的每个站都用同一 $Z_T$，没有对单站振幅要求四次矩的独立标度。

固定 $B$，使其中任一站落在所选 $d$ 档的半宽对所占比例至多 $C d/R$，因至少一条边距 $B$ 不超过 $2d$。故在 $L^2(\pi;\ell^2(B))$ 取三角不等式，(7) 对平均后的平方另乘 $C(d/R)^2$。每个 $T$ 内有 $(t/d)^2$ 枚子格，且 (1) 给
$$
      \sum_T V_{W_T}(F)^{1/2}
           \lesssim (R/t)(t/R)^{1/2}\lesssim (R/t)^{1/2} ,
$$
末档允许固定倍的常数。因而
$$
 \begin{aligned}
   R\sum_i E_\pi |\operatorname{avg}_{U',I}S_{i,d,t}|^2
    &\lesssim R (d/R)^2(t/d)^2 (d/t)^{2\alpha}
                                d^{-1}(R/t)^{1/2}\\
    &=(d/t)^{2\alpha-1}(t/R)^{1/2}.
 \end{aligned}                                                       \tag{8}
$$
对右边开方后先按 $d\le t$ 求和，再按 $t\le 2R$ 求和，两次均收敛，第一次使用 $2\alpha>1$。这证明 (2) 次行。
