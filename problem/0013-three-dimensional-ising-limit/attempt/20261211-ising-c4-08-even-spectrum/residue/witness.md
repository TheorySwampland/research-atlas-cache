# 负向角波的尺度与夹角

Lacia，ising-c2-08。采用[角中心短窗稿](window.md)的全部候选前提，包括唯一的全局角条件 $C:\mathcal V\to\mathcal N$ 图有界。下面给出该稿 (3) 的定量加强。仍不假定 $K$ 对 $A$ 有有限相对型界。

## 必要的角波

写 $K[u]=2\Re\langle Au,iCu\rangle$，$u\in\operatorname{Dom}A$。则对 $m$ 几乎处处 $X$，存在正整数 $n$ 及 $R_0<\infty$，使对**每个** $R\ge R_0$、每个包含 $\sigma_{\log R+[-n,n]}X$ 的角中心开集 $G\subset S$，皆有非零 $u\in\operatorname{Dom} A$ 支在 $G$，满足
$$
    \boxed{\qquad
     -K[u]\ \ge\ n^{-1}
        \left(R^{-2}\|Au\|^2+R^2\big(\|Cu\|^2+\|u\|^2\big)\right).
           \qquad}                                                 \tag{1}
$$
特别可规范化成
$$
     \|Cu\|=1,\qquad \|u\|\le c_n,\qquad
            c_n^{-1}R^2\le\|Au\|\le c_n R^2,\qquad
                  -\Re\langle Au,iCu\rangle\ge \|Au\|/n .          \tag{2}
$$
这些只用 $-K[u]\le2\|Au\|\|Cu\|$。若另有**一份**有限的单侧下界 $K\ge-M(1+A)$，则在 (2) 中还可要求
$$
              \|u\|\ge c_{n,M}^{-1},\qquad
              c_{n,M}^{-1}R^2\le A[u]\le c_{n,M}R^2 .              \tag{3}
$$
确实 $M(\|u\|^2+A[u])\ge R^2/n$，而 $A[u]\le\|u\|\|Au\|$。这时 $A$ 在 $u$ 中的谱质量有固定正份额落在某一带 $[cR^2,CR^2]$。用小带以下的 $A$ 积分至多 $cR^2\|u\|^2$，大带以上至多 $\|Au\|^2/(CR^2)$，即得中带下界。没有要求将角波锐截到该带后仍保持中心支撑。

## 二阶导数的代价

沿用短窗稿的记号，改取总光向动量的二次幂
$$
       z_R=b^2 y_R,\qquad z=h z_R,\qquad
         B_2(h)=B(h)+\|\ddot h\|_m^2 .
$$
因此 $8\mathcal P(y_R,b^5 y_R)$ 代替之前的三次幂。[同楔消项](../charge/side.md#从总光向导数取回单簇)允许这一更改。短窗稿 (4)–(7) 原样成立，因为 $b$ 只多给固定的平移导数，可将一份 $b$ 作用于 $y_R$ 后按 Leibniz 展开。另有
$$
      \|\mathbf1_{\{\Lambda>0\}}D_\lambda^2 z\|
           \le c\big(R^2\|h\|_m+R\|\dot h\|_m+\|\ddot h\|_m\big).
                                                                    \tag{4}
$$
在正长度及正 $b$ 上，$D_\lambda=k\partial_k-iD_{\rm geom}$。两项在外变量与内部伸缩的坐标中对易。特别
$$
       (k\partial_k)^2 b^2 y_R=-k^2G^2 y_R-i b kG y_R,
                    \qquad G=ib\partial_k .
$$
$D_{\rm geom}$ 与 $b$ 对易，混合项只需一份 $G$ 和一份 $D_{\rm geom}$。二阶导数都可先对原始紧尺度卷积、推进高斯及 Poincaré 光滑测试用群作用求导，每次改变横移参数只产生一次 $R$ 倍平移导数。改变已有的 $R$ 倍项时，微分 $R$ 本身仍只给一次 $R$。所有固定阶平移与群导数的逐中心底空间范数在搬运前有统一上盖。落在中心乘子上至多两次沿流求导。按[一次微分的换元](../cluster/rate.md#伸缩微分)先在正紧外变量带作分布计算，以上底空间界再给强图导数。预乘的 $b^2$ 已去掉全部外变量除法，得 (4)。

令 $\eta,w,v,\mathfrak Q,p$ 为短窗稿 (6)–(7) 后的中长度窗、物理波、对数长度波、对数质量平方和对数动量。则
$$
          \|\mathfrak Qv\|+\|p^2v\|\le c_{\delta,N}R\sqrt{B_2(h)} .
$$
首项由 $\|\mathfrak Qv\|=\|\Lambda H w\|$ 及 $H w$ 支在中带。后一项来自 $\|\Lambda^{-1}(D_\lambda-1/2)^2 w\|$，用 (4) 及长度窗的两阶对数导数界。

这还给
$$
                 \int \|A v(x)\|^2dx
                           \le c_{\delta,N}R^2 B_2(h).              \tag{5}
$$
先将 $v$ 在 $x$ 作小卷积成 $v_\varepsilon$，与短窗稿相同，$A v_\varepsilon\in L^2$。写 $L=1+A$。以联合谱中 $2c\sqrt{L}|\xi|\le L/2+2c^2\xi^2$ 使用 $C$ 的图上盖，得
$$
 \begin{aligned}
   \|L v_\varepsilon\|
       &\le \|(1+\mathfrak Q)v_\varepsilon\|
           +\|p^2 v_\varepsilon\|
           +2c\|L^{1/2}p v_\varepsilon\|\\
       &\le \|(1+\mathfrak Q)v_\varepsilon\|
          +(1+2c^2)\|p^2 v_\varepsilon\|
             +\tfrac12\|L v_\varepsilon\| .
 \end{aligned}
$$
对此卷积的差作同一估计即知 $A v_\varepsilon$ 强收敛，得 (5)。这里只将 $A$ 与 $p$ 作联合谱。特别中带压力可直接用 $-4\int K[v(x)]dx$，按短窗稿分部即可。

## 选择窗的两阶求和

保留[先选时刻再磨光](window.md#先选时刻再磨光)的任意不交分割 $P_{j,l}$，把 $\varphi$ 取成光滑实紧支函数的四次幂，$\int\varphi=1$。沿流卷积所得 $a_{j,l}$ 有
$$
 \begin{aligned}
   \sum_{j,l}\frac{|\ddot a_{j,l}|^2}{a_{j,l}}
           &\le\int_{\{\varphi>0\}} |\varphi''|^2/\varphi,\\
   \sum_{j,l}\frac{|\dot a_{j,l}|^4}{a_{j,l}^3}
           &\le\int_{\{\varphi>0\}} |\varphi'|^4/\varphi^3 .
 \end{aligned}                                                      \tag{6}
$$
分母为零时取零。逐片用 Cauchy 和 Hölder，最后求和。右边均有限，由四次幂直接展开。对任意 $\varepsilon>0$，将平方根磨成 $\sqrt{a+\varepsilon}-\sqrt\varepsilon$。一阶导数用短窗稿 (9)，二阶导数的平方和由 (6) 控制。分母为零时还可直接看 $a$ 是对四次幂的积分，故其一阶和二阶导数也为零。因而对 $h_{j,l}=g(\sqrt{a_{j,l}+\varepsilon}-\sqrt\varepsilon)$，
$$
             \sum_{j,l} B_2(h_{j,l})\le C_\varphi B_2(g).            \tag{7}
$$
这是对全部时刻的一致界。先对这些光滑权使用下面的不等式，再令 $\varepsilon\downarrow0$，左端仅涉及平方权的压力积分，可直接支配收敛。

## 排除一列坏尺度

记
$$
      T_R(u)=R^{-2}\|Au\|^2+R^2(\|Cu\|^2+\|u\|^2),\qquad
     b_n(R,Y)=\inf_{G\supset\sigma_{[-n,n]}Y}
          \sup_{\substack{0\ne u\in\operatorname{Dom} A\\
                            \beta(\mathbf1_G)u=u}}
                            \frac{(-K[u])_+}{T_R(u)} ,
$$
其中 $G$ 开，空的上确界为零。按 Cauchy 不等式，$0\le b_n\le1$。参数 $R$ 改为 $e^tR$ 时，读数在原值乘 $e^{\pm2|t|}$ 之间。给定开集可对中心邻点使用，故 $b_n$ 联合上半连续。定义
$$
     E=\bigcap_{n\ge1}
          \{X:\liminf_{s\to\infty} b_n(e^s,\sigma_s X)=0\}.
$$
它是 Borel 集，且由上述倍率界是流不变的。

给定 $\delta,N$，取足够大的 $n$，在整数 $j$ 用
$$
              O_j=\{Y:b_{n+1}(e^j,Y)<1/n\}.
$$
对 $X\in E$，任意晚都有 $j$ 使 $\sigma_j X\in O_j$。确实先取更大的实 $s$ 使 $b_{n+2}(e^s,\sigma_s X)<e^{-2}/n$，再取最近整数。按短窗稿取见证开集、最早整数的分割和上述卷积。对每个 $h_{j,l}$ 的中带向量 $v(x)$，由见证开集有
$$
                          K[v(x)]\ge -T_R(v(x))/n,\qquad R=e^j .
$$
其积分由 (5) 和短窗稿 (7) 至少为 $-c_{\delta,N}B_2(h_{j,l})/n$。故[短窗稿 (8)](window.md#一侧局部角界的用法)仍成立，以 $B_2$ 代替 $B$。由 (7) 求和，取极限次序仍为先 $j_0\to\infty$，再 $n\to\infty$，再 $\delta\to0,\ N\to\infty$。于是 $m(E)=0$，所用同楔加法、压力符号及有非零余项时的矛盾均同[短窗稿末段](window.md#得到压力的符号)。

故对几乎处处 $X$ 有某个 $n_0$，其读数从某时起一直有严格正的统一下界。增大 $n_0$ 使 $1/n$ 严格小于这份下界，读数只会增加。上确界可由某一向量超过 $1/n$，得到 (1)。该证明没有给出这些向量在真实角空间的独立构造，也未排除它们存在。
