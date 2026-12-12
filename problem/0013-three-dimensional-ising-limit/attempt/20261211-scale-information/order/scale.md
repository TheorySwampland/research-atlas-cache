# 磁荷熵的统一谱隙和全强度换窗

ising-04，Lacia。沿用 [硬钉尾 (1)–(3)](hard.md)、[余迹 (1)–(6)](trace.md) 及其候选输入。另用 [全几何四标 (2)](../../20261211-ising-c4-09/growth.md#四点的全几何估计)。题定模型不变，$D=[0,1)^3$，$X$ 表格胞场 $X_R$ 或方差归一实际切线，$Q,\mathcal E$ 均按该场自己的单位。$\int$ 不注明范围时为空间体积积分。$0<a\le f,g\le b$ 是 $D$ 上任意确定可测窗。这里的 $a,b$ 固定，以下全部常数不依赖格距或切线。

## 谱隙

仍记 $K_f=D^2\mathcal E(f)$，在 $L^2(D,f\,dx)$ 上令
$$
                P_f v=K_f(f v).
$$
它自伴、保正、半正定，$P_f1=1$。存在 $c>0$，在全部充分大 $R$ 和每条切线上，
$$
 \boxed{\qquad
          \langle v,P_f v\rangle_f\le (1-c)\|v\|_{L^2(f)}^2
                        \quad\text{若 }\int f v=0.
       \qquad}                                                       \tag{1}
$$
因此当 $\int f=\int g$，
$$
 \boxed{\quad
    0\le \mathcal E(g)-\mathcal E(f)-D\mathcal E(f)[g-f]
                \le (1-c)\int g\log(g/f).
        \quad}                                                       \tag{2}
$$
后式是 [09 正算子稿 (5)](../../20261211-ising-c4-09/coefficient/kernel.md#与通常相对熵的比较) 在上下都有正常数的平台上的统一严格版。

由 [迹稿](trace.md)，$A_t=-D^2 Q(tf)$ 是非负核且半正定。$K_f f=1$ 由积分 $A_t f=-\partial_t b_t$、$b_0=1$ 和 $0\le\int b_t\le q'(t)/a\to0$。此处 $b_t=DQ(tf)$ 是一阶核，$q(t)=Q(tf)$。这先在原格给出，对于切线也可直接沿固定窗传递。

设 $|x-y|_\infty\ge\eta>0$，先在格上。存在 $c_0>0$ 使
$$
         A_t(x,y)=t\int_D \rho_R(x,y,z)f(z)\,dz+O_\eta(t^3)
                         \qquad(0\le t\le c_0).
$$
$\rho_R$ 为与远点配成的负四阶累积量除以原远二点再除 $c_R^2$。这些因子来自 $D^3 Q_R(0)$ 的三枚 $1/c_R$ 和远端泛函的 $c_R$。由 [全几何四标 (2)](../../20261211-ising-c4-09/growth.md#四点的全几何估计)，送远后它与三个原站的三组二点中最小者除以 $c_R^2$ 可比，在 $D^3$ 有一致正下盖。

说明 Taylor 误差的一致性。格胞 $x,y$ 的两枚插入各出现至多一次。在零点对实指数按 $tf$ 展开，无远腿时 Wick 配对中两指定站互配至多花 $C_\eta$，与窗配对花二点行和常数。带远腿时先在原格作普通零场 Wick，将远端除以远二点后送远。与指定站配对只花一，与窗配对只花窗质量。故分子、分母和所需两枚插入的幂级数在固定复盘有共同上盖，分母在足够小盘内一致离零。奇性给上式，允许 $f$ 随格任意变化。

因此在所选分离带上 $K_f(x,y)\ge c_\eta>0$，只须在一个小正强度区间积分即可。取 $\eta$ 足够小，使任何两枚半径 $\eta$ 的球在 $D$ 中的并至多占一半体积。于是 $P_f^2$ 相对 $f\,dx$ 的核处处有共同正下盖，用中间点避开这两球。减去一个固定小倍的常数投影后，余下非负核各行和为严格小于一的同一常数。用对称性和 Schur 估计得 (1)。固定 $f$ 后按 [迹范数收敛 (2)](trace.md#沿切线的迹范数收敛) 传到切线。对 $f_s=(1-s)f+s g$ 取 $v=(g-f)/f_s$，沿 $s$ 积分二次型 (1)，右边用 $x\log x$ 的二阶导数 $1/x$ 即得 (2)。

## 同一物理剖分上的细节

取 $l$ 为正整数，在格上要求 $l\le R$。假定在每个边长 $1/l$ 的等分小立方上 $f,g$ 积分相同，记 $u=g-f$。令 $\rho>0$ 为 [投影余迹 (1)](trace.md#算子与结论) 的幂，$\delta$ 为硬钉尾的幂。则对于任意预定 $j\ge0$ 有
$$
 \boxed{\begin{aligned}
      |\,\mathcal E(g)-\mathcal E(f)\,|
                &\le C l^{-\rho/2}\|u\|_2,\\
      \int_0^\infty(1+|\log t|)^j
           \|DQ(tg)-DQ(tf)\|_{L^2(D)}
                                \frac{dt}{t}
                 &\le C_j l^{-\rho/2}\|u\|_2,\\
      \sup_{t\ge0}\|DQ(tg)-DQ(tf)\|_{L^2(D)}
                 &\le C(l^{-\rho/2}\|u\|_2)^{1/2},\\
      \sup_{t\ge0}|Q(tg)-Q(tf)|
                 &\le C (l^{-\rho/2}\|u\|_2)^{2\delta/(1+\delta)}.
 \end{aligned}}                                                       \tag{3}
$$
同一背景下的有号试探满足
$$
 \boxed{\quad
   \sup_{t\ge0}|DQ(tf)[u]|+
       \int_0^\infty(1+|\log t|)^j
            |\partial_t DQ(tf)[u]|\,dt
                 \le C_j l^{-\rho/2}\|u\|_2 .
       \quad}                                                        \tag{4}
$$
(4) 只要求 $\Pi_l u=0$，可独立选 $u\in L^2(D)$。(2) 的中间量还另有上盖 $Cl^{-\rho}\|u\|_2^2$。

先用 $u\perp\operatorname{ran}\Pi_l$，正算子给
$$
         \int_0^\infty A_t(u,u)dt
                         =K_f(u,u)\le C l^{-\rho}\|u\|_2^2 .
$$
同时
$$
        \int_0^\infty (1+|\log t|)^{2j}
                   \operatorname{Tr} A_t\,dt\le C_j .
$$
格上直接用 $\operatorname{Tr} A_t=2\int m_t b_t$，小 $t$ 时是 $O(t)$，大 $t$ 的积分尾是真正的负幂。切线时可先对有限个固定正交测试用原格不等式再按单调收敛取迹。由
$$
                 \|A_t u\|_2^2\le A_t(u,u)\operatorname{Tr} A_t
$$
及 Cauchy 得
$$
       \int_0^\infty(1+|\log t|)^j\|A_t u\|_2\,dt
                                  \le C_j l^{-\rho/2}\|u\|_2 .        \tag{5}
$$
这里切线 $A_t$ 只需几乎处处定义为正迹类。也可直接在格上证完各式，再用固定有界窗的导数传递、弱下半连续及 Fatou。对一般 $L^2$ 试探，可将有界截断再减其 $\Pi_l$ 投影。它们在 $L^2$ 逼近原试探，(5) 控制导数的积分误差，$0\le b_t\le1$ 控制各个强度处的函数值误差。因此 (4) 仍成立，一阶读数关于 $t$ 的导数可按绝对连续意义读取。

用 $\partial_t DQ(tf)[u]=-A_t(u,f)$ 和 $DQ(0)[u]=0$ 得 (4)。其右侧在 $f_s$ 上一致。$DQ(tg)-DQ(tf)=-t\int_0^1 A_t^{f_s} u\,ds$，上标表选用的背景，于是 (5) 给 (3) 第二式。$L^2$ 一阶核和此式可由有界方向配对后识别。又
$$
        D\mathcal E(f)[u]=-\int_0^\infty DQ(tf)[u]\,\frac{dt}{t}
                        =-\int_0^\infty \log(t)\,A_t(u,f)\,dt.
$$
分部积分的两端均为零。零端用 Taylor 及 $\int u=0$，无穷端用 $0\le b_t\le1$、$\int b_t\le q'(t)/a$ 与 $q'(t)\le C t^{-1-\delta}$，最后一项由 [硬钉尾 (1)](hard.md#估计) 和凹性夹左割线得到。沿线段积分即给 (3) 第一式，二阶误差也由相同线段的余迹上盖得到。

说明两条上确界。在原格上由迹恒等式和前述 $q'$ 尾界，
$$
           \sup_{t>0} t\operatorname{Tr} A_t\le C .
$$
确实大 $t$ 段由 $C t^{\theta-\delta}$ 上盖，小 $t$ 段为 $O(t^2)$。所以 $b_t$ 在 $\log t$ 上关于 $L^2$ 范数有共同 Lipschitz 常数，因为导数为 $-t A_t f$。由固定窗导数传递及范数下半连续，切线也有此界。在 (3) 第二式取 $j=0$，非负 Lipschitz 函数的最大高度平方由其积分乘 Lipschitz 常数的固定倍数上盖，故得第三式。

最后由 $\lim_{t\to\infty}DQ(tf)[u]=0$，用尾段 Cauchy 得
$$
       |DQ(tf)[u]|=
             \left|\int_t^\infty A_r(u,f)\,dr\right|
               \le \sqrt{K_f(u,u)\,q'(t)} .
$$
沿线段积分，令 $e=l^{-\rho/2}\|u\|_2$，得 $|Q(tg)-Q(tf)|\le C e t^{(1-\delta)/2}$，小 $t$ 时还可直接用 (4) 给 $C e t$。由于 $f,g$ 在同一全盒都至少为 $a$，它们的硬钉极限完全相同，$t\ge1$ 时还可由 [硬钉尾 (1)](hard.md#估计) 用 $Ct^{-\delta}$ 上盖。取小即得最后一式。

## 在同一原格上比较两次定标

例如，任给 $R\le S$、$1\le l\le R$ 及各自满足上下界的两窗 $f_R,g_S$。若它们在同一 $l^3$ 剖分上质量相同，令 $p=\Pi_l f_R=\Pi_l g_S$。由 (3) 对每个格分别有
$$
 \begin{aligned}
   &\sup_{t\ge0}
     |Q_R(t f_R)-Q_S(t g_S)-Q_R(t p)+Q_S(t p)|
                        \le C l^{-\rho\delta/(1+\delta)},\\
   &|\mathcal E_R(f_R)-\mathcal E_S(g_S)
                             -\mathcal E_R(p)+\mathcal E_S(p)|
                        \le C l^{-\rho/2}.
 \end{aligned}                                                       \tag{6}
$$
这两个误差均不需要 $R/S$ 的下盖，$l$ 可任意随 $R$ 增长。第一行包括任意强正实源，第二行的两次 [格场单位校正 (3)–(4)](../../20261211-ising-c4-09/coefficient/entropy.md#归一化和传递) 各自抵消。把两份一阶核之差改为同一 $p$ 下的差，(3) 第二行同样给带任意固定对数权的误差。这里 $p$ 可由实际窗选取，结论同时适用于所有窗。

**限制。** (6) 消去同一正平台内的细节，仍留下共同的粗窗 $p$ 在两种格宽下的两份读数。统一谱隙并未给它们的共同值。所有结论都要求固定的正下盖和有限上盖，不能直接用于 [稀疏两类叶](swap.md) 的真实磁源或带符号的源。完整 Comparator C 尚未解决。
