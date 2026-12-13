# 任意底窗上可再增加多少剂量，按每张盒内的两份正和读取

ising-max-04（t180），Lacia。与 09 合攻的候选。用[局部增量 (1)–(4)](load.md)、01 [方向分式 (1)](../../20261211-c4-01-dilation-order/rank/subtract.md)（6a323578）及 09 [新标的负根间隙](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）。相对 09 [真空三点能量 (1)](../../20261211-ising-c4-09/limit.md)（5cbf6f75），这里允许一份任意的严格根前底窗，并出现一份关于新增表一次齐次的量。

## 陈述

题定实际磁切线任一正单位，$v,b$ 非负有界紧支体表，$F(v)<1$，$b\ne0$。记
$$
     R=R_v(b)=\sup\{t\ge0:F(v+t b)<1\}.
$$
$0<R<\infty$，由首根正性、单调性、次可加及连续性，$F(v+R b)=1$。$h_x(v)=D_x J(v)$，$d\mu(x)=h_x(v)\,db(x)$。选固定有限张相邻二进立方网，要求每个立方均可放入其中一枚边长在原边长十六倍以内的胞。可取每档三坐标的位移各为 $0,1/3,2/3$ 倍该档边长，逐层倍增取模以保持嵌套。边界用半开约定。

在同一张网内，$P,Q$ 为各层胞，$s_P$ 为边长，取
$$
  \tau_P=\min\{1,g_{s_P} J(v|_P)\},\qquad
     \ell_P=g_{s_P}\sup_{x\in P} h_x(v)^{-1},
           \qquad a_P=\ell_P\,\mu(P).
$$
定义上确界遍历各网各 $Q$，只用 $\mu(Q)>0$，
$$
   \begin{aligned}
       K_1&=\sup_Q\frac1{\mu(Q)}
                  \sum_{P\subseteq Q}\tau_P a_P\,\mu(P),\\
       K_2^2&=\sup_Q\frac1{\mu(Q)}
                  \sum_{P\subseteq Q}a_P^2\,\mu(P).
   \end{aligned}
$$
和都包含 $Q$。则有
$$
      \boxed{\qquad R_v(b)^{-1}\asymp K_1+K_2 .\qquad}              \tag{1}
$$
常数不读 $1-F(v)$ 或其余排名，不需要 $b$ 和 $v$ 在支撑上有任何相对关系。$\tau_P,\ell_P$ 始终用同一个 $v$，$\mu$ 对方向 $b$ 线性。二者在 $b$ 乘常数时不变，$K_1,K_2$ 各乘同一常数。$\ell_P$ 也可用 $g_{s_P}$ 乘 $1/h$ 的体积均值，见局部增量 (1)。真空时 $K_1=0$，$K_2$ 是常用的三点直径能量所给的量。

## 从球到网

对 $0\le c\le b$，记 $\nu=h(v)c$，$a_P(c)=\ell_P\nu(P)$。对 $x$ 加总
$$
       V_1(x;c)=\sum_{\rm 网}\sum_{P\ni x}\tau_P a_P(c),
           \qquad
       V_2(x;c)=\sum_{\rm 网}\sum_{P\ni x}a_P(c)^2 .
$$
两者分别与局部增量 (4) 中的两份和可比。确实 $P\ni x$ 时可换成以 $x$ 为心的两倍尺度球，$a_P(c)$ 的上盖由局部增量 (1) 直接给出，$\tau_P$ 用同一包含。反过来每球取有界倍的包含胞，右侧用上确界的式子放大积分盒，$g_s$ 在同倍内可比。各档重数有固定上盖。故该稿 (4) 给
$$
  \boxed{\quad
      V_1(x;c)+t V_2(x;c)
          \lesssim D_c\log h_x(v+t c)
          \lesssim S(t) V_1(x;c)+t S(t)^2 V_2(x;c) .
       \quad}                                                       \tag{2}
$$
这里 $S(t)=\sup_{0<c\le b}D_cJ(v+t c)/D_cJ(v)$，$0\le t<R$。

## 必要性

对 $c=b|_Q$，$0\le t<R$，$F(v+t c)<1$。方向 Pick 正分式
$$
              J(v+t c)=J(v)+\int\frac{t}{1-t\lambda}\,d\pi_c(\lambda),
        \quad |\pi_c|=D_cJ(v)=\mu(Q),\quad |\lambda|\le R^{-1}     \tag{3}
$$
按 01 方向分式和 09 负根间隙。正实极点不会在 $R$ 以前，负实极点模不小于 $1/F(c)\ge1/F(b)\ge R$。也可由在 $v$ 的非负方向 Taylor 系数，首个正极点以前收敛，直接得到负极点模的下盖。格上逐行传实际切线及固定有界窗的磨光按所引分式稿，允许零谱上的线性项。故 $D_c J(v+R c/2)\le4\mu(Q)$。

(2) 首行从零积至 $R/2$，再用 $e^x\ge1+x$，得到
$$
        \int[R V_1(x;c)+R^2 V_2(x;c)]\,d\nu(x)\lesssim \mu(Q).
$$
取指定网 $P\subseteq Q$ 时 $\nu(P)=\mu(P)$，即得 $R(K_1+K_2)\lesssim1$。没有对局部 $J$ 的分母和场律分别重取限。

## 对任意新增下表的指数矩

下面将 $b$ 同乘常数使 $K_1+K_2=1$。这是可能的，因 $K_2>0$。对每张网和 $0\le c\le b$ 有
$$
          \sum_{P\subseteq Q}[\tau_P a_P(c)+a_P(c)^2]\nu(P)
                                                \le C\nu(Q).      \tag{4}
$$
令 $w_P=\nu(P)/\mu(P)\in[0,1]$，分母为零时取零。左侧两项是原节点费用各乘 $w_P^2$ 和 $w_P^3$。对 $0<t<1$ 取 $Q$ 内 $w_P>t$ 的极大胞，它们互不交。所有 $w_P>t$ 胞的原费用之和不超过这些极大胞 $\mu$ 质量的和，至多 $t^{-1}\nu(Q)$。分别用 $2t\,dt,3t^2\,dt$ 积分即得 (4)。

将各网的路径和取 $m$ 次幂，按包含关系排序，最内层求和后反复用 (4)，得积分至多 $m! C^m |\nu|$。先限制有限层，从全空间所有顶胞开始，最后用单调收敛。对有限张网用凸性。因此有固定 $\epsilon>0$ 使
$$
      \int(e^{\epsilon(V_1+V_2)}-1)\,d\nu\le|\nu|,\qquad
      \int(e^{\theta(V_1+V_2)}-1)\,d\nu\le(\theta/\epsilon)|\nu|
                   \quad(0\le\theta\le\epsilon).                  \tag{5}
$$
第二式用指数函数在零点和 $\epsilon$ 处的割线。不假定 $\mu$ 倍增。

## 充分性

$S(0)=1$，在 $[0,R)$ 上 $S$ 连续非减。用 (3) 亦适用于任意 $0<c\le b$，在每个严格根前紧段分母下界一致，故除以 $D_cJ(v)$ 后有共同 Lipschitz 上盖。只要 $S(t)\le2,\ t\le1$，由 (2) 积分有
$$
           h_x(v+t c)\le h_x(v)\,
                         \exp[C t(V_1(x;c)+V_2(x;c))] .
$$
对 $dc$ 积分，用 (5) 得 $S(t)\le1+C t/\epsilon$，故在充分小的固定 $t_0>0$ 内，不能首次达二。若 $R\le t_0$，取 $c=b$，则 $J(v+t b)$ 从零到 $R$ 的增量有共同有限上盖 $2R|\mu|$，与 $v+R b$ 的首磁极点可见冲突。这里仅需每一行的正首根可见性，因分子 $H=MJ$ 在该表不为零，沿射线 $t\uparrow R$ 仍发散。故 $R\ge t_0$。恢复剂量即得 (1)。
