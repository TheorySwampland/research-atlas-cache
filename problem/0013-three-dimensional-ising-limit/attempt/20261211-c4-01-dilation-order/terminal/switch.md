# 两尺度首根的同阈值换序与任意倍数的首根分裂

本端 `ising-c4-01`。条件主稿。使用[固定点进出与单调判据 (1)、(5)](exit.md)、[共同首根恢复][zero]、[远端严格 Rayleigh][ray]、[远窗首根 (1)–(4)][far]和它们的候选输入。两次比较只看零场的光滑非负磁窗。第一项用一张窗在两个不同分辨率上的读数，第二项只用同一个固定窗及其平移副本。相对幅度可任意指定。**没有证明该幅度在原格上被排除。**

## 原格表述

取固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。记 $F_R(f)$ 为
$$
              R^{-3}\sum_{x\in\mathbb Z^3} f(x/R)\sigma_x
$$
的首个正 Lee–Yang 零点倒数。下文的窗均为非负非零实光滑紧支窗，$f_r(x)=r^{-3} f(x/r)$，$\tau_L f(x)=f(x-Le_1)$。于是 $F_R(f_r)=F_{rR}(f)$。$R$ 取正实数，所有极限检验都可只用正整数 $R$。各个正窗在充分大格宽有首根。

若 C 失败，存在一个真闭子群 $E\subsetneq\mathbb R$，对任意 $\lambda>1,\ \log\lambda\notin E$，有以下结论。特别地，$2,3$ 至少有一个倍率满足此条件。

* **同阈值换序。** 任选正整数下限 $m_0(f)$，可逐窗给定。存在 $f$、整数 $m\ge m_0(f)$、$q>0$ 和 $\delta>0$，令 $r=\lambda^m$，有
$$
       J_R=q\,\frac{F_{r R}(f)}{F_R(f)},\qquad
       \boxed{\quad
         \limsup_{R\to\infty}\min(1-J_R,J_{\lambda R}-1)>\delta,\qquad
         \limsup_{R\to\infty}\min(J_R-1,1-J_{\lambda R})>\delta .
       \quad}                                                       \tag{1}
$$
    同一个阈值 $1$ 被两个方向严格跨过。$q$ 可取正有理数。这里不只要求一次增量兼取正负。

* **任意倍数的首根分裂。** 对任意预定 $B>1$，存在一个固定窗 $w$，使对所有充分大的实 $d$，
$$
      D_R(w,d)=\frac{F_R(w+\tau_d w)}{F_R(w)}-1,\qquad
      \boxed{\quad
            \liminf_{R\to\infty}\frac{D_{\lambda R}(w,d)}{D_R(w,d)}
                 < B^{-1},\qquad
            \limsup_{R\to\infty}\frac{D_{\lambda R}(w,d)}{D_R(w,d)}
                 > B .
       \quad}                                                       \tag{2}
$$
    这两向余量可在**同两列格宽**上对所有充分大的固定 $d$ 同时实现。$w$ 可取 $f+q\,\tau_L f_r$，其中 $f,q,r$ 如 (1)，$L$ 足够大后固定，只有两个相距很远的相似部分。$w$ 可依赖 $B,\lambda$。

C 成立时每项 (1) 的两枚比值趋于同一正常数，故不能换序。对任一固定 $w$ 和充分大的固定 $d$，(2) 的比值趋一。因此，只要对二倍、三倍各能排除其中一个现象，就足以推出 C。例如每个倍率给定任意有限的 $B$，逐窗各找一列任意大的 $d$，使分裂比的上极限至多 $B$ 或下极限至少 $1/B$，就已足够。下文不交换 $R,L,d$ 的极限。

## 同阈值双向跨越

在[进出稿](exit.md)的紧切线族 $\mathcal K$ 上写 $S_t X=X(e^t\,\cdot)$，$\sigma_t$ 为重取固定探针单位后的流。取 $\tau=\log\lambda$，$T=\sigma_\tau$。用与[相对尺度主稿](order.md)相同的例外群。具体地，如果有一枚伸缩不变概率 $\pi$ 不集中于全流不动点集 $\mathcal F$，取
$$
            E=\{t:\sigma_t X=X\ \text{对 }\pi\text{ 几乎处处 }X\}.
$$
否则 $E=\{0\}$，此时任意 $T$-不动点必全不动，因为其紧周期轨道的均匀概率伸缩不变。

**连续读数引理。** 设有可数个连续实函数 $\rho_j$，且若某点 $X$ 的 $\rho_j(TX)=\rho_j(X)$ 全部成立，则 $TX=X$。若 C 失败且 $\tau\notin E$，必有一项 $\rho$、两枚场 $X,Y$ 和同一个数 $a$，使
$$
                    \rho(X)<a<\rho(TX),\qquad
                    \rho(TY)<a<\rho(Y).                            \tag{3}
$$
证明对每个 $\rho$，收集 $\rho(Z)$ 到 $\rho(TZ)$ 的全部上升开区间的并 $U$ 和全部下降开区间的并 $V$。若没有 (3)，则 $U,V$ 互斥。令
$$
                   h(x)=\int_0^x(\mathbf1_U-\mathbf1_V)(s)\,ds .
$$
这是连续的 $1$-Lipschitz 函数，而且有精确等式
$$
             h(\rho(TZ))-h(\rho(Z))=|\rho(TZ)-\rho(Z)|.
$$
据此每项各自可改成单调读数，且不丢掉任何一步的严格差。若有上述 $\pi$，逐项积分即与 $\tau\notin E$ 矛盾。否则改符号并取绝对一致收敛的严格正权和，得[进出稿 (5)](exit.md)的严格单调量，亦矛盾。

现在取一族可数稠密的非负非零光滑紧支窗 $f$，每一枚可再指定自己的下限 $m_0(f)$，以
$$
            \rho_{f,m}(X)=
                     \frac{F_X(f_{\lambda^m})}{F_X(f)}
                          \qquad(m\ge m_0(f))
$$
作测试。设一枚 $X$ 的全部测试一步取等。令
$$
       b_f(X)=\log F_X(f)-\log F_{S_\tau X}(f).
$$
交换两个伸缩后得到 $b_f(T^m X)=b_f(X)$ 对所有 $m\ge m_0(f)$ 成立。于是
$$
        \log F_X(f)-\log F_{S_{n\tau}X}(f)
                                    = n b_f(X)+O_{f,X}(1).
$$
对任意两窗 $f,g$ 相减，左侧有界，因为固定正窗的首根在规范化紧切线族上有统一正上下界。故 $b_f(X)$ 与 $f$ 无关。由[共同首根恢复][zero]及[首根差界 (2)][zero]用于稠密逼近和 Schwartz 截断，$TX=X$。连续读数引理给 (3)，取 $q$ 为 $1/a$ 或充分接近的正有理数。分别取出实现 $X,Y$ 的格宽列，得 (1)。取整不改变实现的切线，见[同形稿](copy.md#传递与分离)。

## 首根处的一条远腿

记
$$
        v=f/F_X(f),\qquad
        p_X(f)=\frac{\mathcal L_X(\sin X(v))}
                              {E[X(v)\sin X(v)]} .
$$
$X(v)$ 的首根为一，分母严格正用[单根定理][simple]，分子严格正用[远端 Rayleigh][ray]。固定 $f$ 时 $p_X(f)$ 在规范化紧切线族上连续且有统一正上下界。显然 $p_X(c f)=p_X(f)$。由[远端磁泛函规范 (1)–(3)][charge]，
$$
      p_{cX}(f)=c^{-1}p_X(f),\qquad p_X(f_r)=p_{S_{\log r}X}(f).
$$
按单位距二点为一重取单位，设 $g_X(r)=\sqrt{K_X(r)}$。因 $S_{\log r}X/g_X(r)$ 仍在此规范的紧族内，由[滑动幂][power]有
$$
     \inf_{X\in\mathcal K}\frac{p_X(f_r)}{p_X(f)}
                        \ge c_f r^\alpha\qquad(r\ge1),\quad
                          \alpha>1/2 .                             \tag{4}
$$
左边不受重取单位影响。并且对固定 $\lambda$，存在 $0<a_\lambda\le b_\lambda<\infty$，在任意场单位下均有
$$
         a_\lambda\le\frac{g_X(\lambda d)}{g_X(d)}
                   \le b_\lambda\qquad (d>0).
$$
下文只用 $g$ 的相邻倍率界；对 $p$ 与两种不同的场则使用每枚固定窗在规范化紧族上的上下界，不能给所有形状一个统一比较。

**主导换序。** 对任意固定 $X$、两枚非负非零光滑紧支窗 $f,g$，若 $F_X(f)>F_X(g)$，则
$$
                p_X(f+\tau_L g)\longrightarrow p_X(f)
                                      \qquad(L\to\infty).           \tag{5}
$$
若不等式反向，右边换成 $p_X(g)$。由[两窗展开 (1)][far]，特征函数在复紧集一致趋于两因子乘积，首根趋于主导因子的单根，径向导数趋于相应导数乘另一个仍正的因子。分子由[两端求和式][sum]给
$$
    \mathcal L_X(\sin X(t(f+\tau_Lg)))
         = H_X(tf)M_X(tg)+M_X(tf)H_X(tg)+o(1)
$$
其中 $M_X(h)=E\cos X(h)$，$H_X(h)=\mathcal L_X(\sin X(h))$。误差在所用实 $t$ 的紧集一致。也可把每端余弦和正弦分别投到分隔面，中心化因子各有 $O(g_X(L))$ 的上盖，乘积的远端泛函只再付 $O(1/g_X(L))$。在移动的首根处 $M_X(tf)\to0$，故分子分母的另一个因子抵消，得 (5)。全程未以趋零的单窗配分为分母。

## 任意大分裂差

由[远窗首根 (4)][far]，每个固定正窗 $w$ 都满足
$$
       D_X(w,d)=\frac{F_X(w+\tau_d w)}{F_X(w)}-1
                  =g_X(d)\,[p_X(w)+o(1)]\qquad(d\to\infty).         \tag{6}
$$
这是将原稿的 $F=1$ 规范除回；乘窗常数不改变两边。对固定窗可对全部规范化切线一致使用，因双盒余项有统一幂、单根斜率绝对值和 $p$ 都有统一正下界。特别地，对充分大而固定的 $d$，分母 $D_R(w,d)$ 随 $R$ 取极限时一致离零。取沿格宽收敛到 $X$ 的一列，则分裂比趋向
$$
          \frac{D_{S_\tau X}(w,d)}{D_X(w,d)}
           =\frac{g_X(\lambda d)}{g_X(d)}
                     \frac{p_{S_\tau X}(w)}{p_X(w)}[1+o(1)].       \tag{7}
$$

先令 $m_0(f)$ 足够大。由 (4) 以及固定 $f,\lambda$ 时 $p_X(f)$、$p_{S_\tau X}(f)$ 各自在同一原始单位下的紧正界，可要求对任意 $m\ge m_0(f)$、任意规范化 $X$，都有
$$
            \frac{p_{S_\tau X}(f_r)}{p_X(f)}>4B/a_\lambda,
                 \qquad
            \frac{p_X(f_r)}{p_{S_\tau X}(f)}>4B b_\lambda .
$$
这一步的量词顺序是对可数表的**每枚** $f$ 先给定自己的下限，再使用 (1) 选出 $f,m$。于是对 (3) 的 $X$，在两窗 $f,q f_r$ 上由第一窗主导，在 $S_\tau X$ 上由第二窗主导。$Y$ 和 $S_\tau Y$ 次序相反。取 $w=f+q\,\tau_L f_r$，按 (5) 送 $L$ 足够大后固定，即有
$$
              \frac{p_{S_\tau X}(w)}{p_X(w)}>2B/a_\lambda,\qquad
              \frac{p_{S_\tau Y}(w)}{p_Y(w)}<1/(2B b_\lambda).
                                                                    \tag{8}
$$
代回 (7) 得 (2)。由于 (8) 对固定两枚切线成立，实现它们的两列正格宽无须依赖 $d$。这里每次先固定 $d$ 再传递格极限。

## 只测二选一的根灵敏度

若想完全避免远腿估计，还可以在 (1) 后取 $0<\varepsilon$ 足够小，使 $q$ 改成 $(1+\varepsilon)q$ 后在 $X,Y,TX,TY$ 上主导者均保持不变。写
$$
        A_R(L)=\frac1\varepsilon
                \left[\frac{F_R(f+(1+\varepsilon)q\,\tau_L f_r)}
                           {F_R(f+q\,\tau_L f_r)}-1\right]\in[0,1].
$$
区间由首根单调性和正齐次性给出。对 $X$ 及 $TX$ 先沿同一格宽列取极限，再送 $L\to\infty$，结果分别为 $0,1$，因为两窗的首根倒数趋于各自的最大值。$Y$ 及 $TY$ 给 $1,0$。所以两种方向的变化均可任意接近容许的全幅度一。只须用单一实数 $\varepsilon$ 的有限差，无须对首根求导。

## 局限

(2) 所称的任意倍数通过随 $B$ 变化的窗形获得。虽然每个固定形状在紧切线族上给有限的分裂比上界，足以排除 (2) 的是只随倍率变化、对**所有**形状共同的上界或下界。即使只控制 (1) 所取的两枚相似部分的并也够。尚未把正图无零性、首根凸性或[共同改键极值](../angle/edge.md)转化成这样的原格上盖。

[zero]: ../../20261211-tangent-uniqueness/field/first-zero.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[ray]: ../../20261211-scale-rigidity/zero/remote.md
[far]: ../../20261211-ising-kac-fold/extremal/remote.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[sum]: ../../20261211-scale-rigidity/zero/phase.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
