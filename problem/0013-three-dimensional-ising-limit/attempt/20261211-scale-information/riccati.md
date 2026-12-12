# 一枚鬼点投影和每个正剂量的三维磁化率

ising-04，Lacia。目标是 [题定原格](../../problem.md) 的完整 C。这里对同一归一实际切线的同格双层辅助模型，结合 [分歧簇访块 (1)–(3)](order/sum.md) 的剂量可积性，得到每个正剂量的纯相响应。第一节是任意有限铁磁 Ising 图的独立结论，输入为 Ding、Song 和 Sun 的 [任意实外场协方差比较，推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)。

## 有限图的单侧矩阵序

有限图的指数为 $\sum_{\{a,b\}}J_{ab}\sigma_a\sigma_b+\sum h_i\sigma_i$，$J_{ab}\ge0,h_i\ge0$。记 $\Gamma$ 为这张有场图的截断二点矩阵。若 $Y=\sum f_i\sigma_i$，则对任意实 $f$，
$$
 \boxed{\qquad
       \partial_{J_{ab}}\operatorname{Var}(Y)
                   \le 2\operatorname{Cov}(Y,\sigma_a)
                          \operatorname{Cov}(Y,\sigma_b).
 \qquad}                                                            \tag{1}
$$
等价地，设 $J(s)$ 对称、无对角，各非对角元的导数非负，外场不随 $s$ 变化。则在二次型序下
$$
                  \Gamma'\preceq\Gamma J'\Gamma,\qquad
                  (\Gamma^{-1}+J)'\succeq0 .                        \tag{2}
$$
第二式对有限实参数成立，此时所有自旋表有正概率。$J'$ 不要求半正定。本页没有把 (1) 极化成两个不同磁读数的逐项序。

证明时把全部非负磁源写成至一枚**自由**鬼点 $g$ 的铁磁边，增广图没有外场。以 $Q$ 记其二点，以 $E_0$ 记其期望。置
$$
                m=E_0(Y\sigma_g),\qquad W=Y-m\sigma_g .
$$
固定 $\sigma_g=+1$ 后还原原图。整体翻号下的偶次读数不受固定影响。因此
$$
        E_0 W^2=\operatorname{Var}(Y),\qquad
        E_0(W\sigma_a)=\operatorname{Cov}(Y,\sigma_a),\qquad
        E_0(W\sigma_g)=0 .
$$
对 $J_{ab}$ 微分第一式时，$W$ 中系数的微分乘最后的零。故左侧所求导数为 $\operatorname{Cov}_0(W^2,\sigma_a\sigma_b)$。在增广图上改用实场 $uW$，允许鬼点的系数为负。按所引协方差比较，$\operatorname{Cov}_{uW}(\sigma_a,\sigma_b)$ 在 $u=0$ 取全局最大。其零点二阶导为
$$
       \operatorname{Cov}_0(W^2,\sigma_a\sigma_b)
             -2 E_0(W\sigma_a)E_0(W\sigma_b)\le0 .
$$
得 (1)，再对无向边求和并作逆矩阵微分得 (2)。用到有号场比较的地方只在辅助增广图的零场点。直接对原有场图的四次累积量取非正号无此依据。

## 共同磁源

从这里起，原格和极限次序用 [共同源压强](order/smooth.md)、[正源响应 (1)](order/response.md)、[无场正向态](order/deficit.md) 及其各项候选输入。归一 $K_X(1)=1$，同一实际磁切线的两份独立副本 $X_1,X_2$ 以 $t V_D+hY_D$ 改权，
$$
        V_D=\int_D X_1X_2,\quad
        Y_D=X_1(\mathbf1_D)+X_2(\mathbf1_D),
        \quad m(t,h)=F_h(t,h)/2,\quad u(t,h)=F_{hh}(t,h).
$$
$F$ 是按空间体积的对数配分增量极限。对 $h>0$ 和 $0<s<t$，
$$
             u(t,h)-u(s,h)\le\tfrac12\int_s^t u(v,h)^2\,dv .       \tag{3}
$$

先在两份同格有限自由宿主内做。空间格宽 $1/n$，两层共同磁单位 $1/g_n$，$q_n=g_n^2$。立方 $D$ 取成整格胞的并。竖键为 $t/(n^3q_n)$，每层在 $D$ 的磁源为 $h/(n^3g_n)$，$Y_D$ 是两层自旋按 $1/(n^3g_n)$ 求和。用 $F_{n,D}$ 记此格上的单位体积压强，设
$$
       r_{n,D}(x)=
         \operatorname{Cov}(\sigma_{x,1}/g_n,Y_D)
                =\partial_h E(\sigma_{x,1}/g_n),\qquad x\in D .
$$
交换两层给同一个数。由 (1)，
$$
     \partial_t F_{n,D,hh}
                 \le \frac{2}{n^3|D|}\sum_{x\in D} r_{n,D}(x)^2 .   \tag{4}
$$
在固定剂量紧段和固定 $h>0$，由 [有限图估计 (2)](order/smooth.md#有限格的三个微分上盖) 中的逐点磁化上盖及 GHS，$0\le r_{n,D}\le C/h$。先在剂量上积分再送宿主到无穷即可，这时其余操作在无限体积的两层原态加**有限作用域**中完成。

核实右侧的平方在体积极限中没有额外边界项。对边长为 $L$ 的 $D$，取任一远离外壁的 $x$。若它离壁至少 $d$，把一枚边长 $d$ 的整格胞立方依次按其中的每个站与 $x$ 对齐，始终含在 $D$ 内。由 GKS 和未改权原态的格平移不变，
$$
       E(\sigma_{x,1}/g_n)\ge F_{n,D_d,h}/2.
$$
上盖取大立方 $D_{AL}$，$A>4$ 为整数。将 $x$ 与其距壁至少 $L$ 的每个站依次对齐，$D$ 平移后均可留在大立方内。故对所有 $x\in D$，
$$
       E(\sigma_{x,1}/g_n)
              \le \frac{1}{2}(1-2/A)^{-3} F_{n,D_{AL},h}.
$$
可先让 $L,d$ 是正整数，实分母时均按格数取整，体积分数的极限不变。固定 $d,A$ 依次送 $n,L$ 到无穷，再送 $d,A$ 到无穷。小、大立方的平均由 [正轴全纯收敛 (3)](order/smooth.md#取热力学极限与全纯性) 趋于对应热力学值。故除去体积比例趋零的边带，逐点均值按上述极限一致趋向 $m(t,h)$。对 $h$ 的导数也成立，因逐点均值凹，先用 $h-\eta,h,h+\eta$ 的差商夹逼，再送 $\eta\downarrow0$，得到 $r_{n,D}\to u(t,h)/2$。

准确地，对任意固定剂量，格胞平均的 $|r_{n,D}-u/2|^2$ 先取网格的上极限再送 $L\to\infty$ 即为零。由 $C/h$ 一致上盖对剂量积分可沿用这一结论。左侧的 $F_{n,D,hh}$ 由同一全纯收敛取极限，得 (3)。本步无需对局部卷积核作一般点值的极限交换。

## 去掉磁源

置 $\chi_t=\lim_{h\downarrow0}u(t,h)$，按 GHS 和 [磁响应空间积分](order/regular.md) 它正是正向态的两层总截断磁化率。对任意 $[a,b]\Subset(0,\infty)$，有
$$
 \boxed{\quad
   \sup_{X,\ a\le t\le b}\chi_t<\infty,\qquad
   \chi_t-\chi_s\le \tfrac12\int_s^t\chi_v^2\,dv\quad(a\le s<t\le b).
 \quad}                                                             \tag{5}
$$
这里 $X$ 取全部上述归一实际切线。调用 [分歧簇访块 (1)–(3)](order/sum.md) 及所引前提，在 $[a/2,b]$ 上有
$$
             \int_{a/2}^b\chi_v\,dv\le C_{a,b} .
$$
不要求预先知道任一指定点的 $\chi_t$ 有限。固定 $h>0$。$u(\cdot,h)$ 非负连续，(3) 给出对 $s<t$，
$$
           u(s,h)\ge
              \frac{u(t,h)}{1+(t-s)u(t,h)/2} .                     \tag{6}
$$
确实，$u(s,h)+\tfrac12\int_s^r u(v,h)^2\,dv$ 在 $r\ge s$ 上盖 $u(r,h)$，其导数至多为自身平方的一半。初值加任意小正数后积分倒数，在比较解的爆破时间以内代回，超过时 (6) 已由初值直接得到。

在 $[t-a/2,t]$ 对 (6) 积分，用 $u\le\chi$ 得
$$
              2\log\left(1+\tfrac a4 u(t,h)\right)\le C_{a,b}.
$$
这就是 (5) 的一致上盖。送 $h\downarrow0$，(3) 按支配收敛给余式。于是 $\chi_t$ 关于 $t$ 在正紧段有界变差，右连续，至多只有可数个向下跳跃。确实，减去 $\tfrac12\int_a^t\chi_v^2\,dv$ 后非增，又因 $\chi_t=\sup_{h>0}u(t,h)$ 下半连续而右连续。

## 其余响应和右导数

按 [无场稿](order/deficit.md) 的记号 $T_t,B_t$ 分别是正向态下竖键对总磁化、竖键对竖键的全空间截断积分，$P(t)=F(t,0)$，$E=tP'(t)$。在正紧段有
$$
 \boxed{\quad
       \sup_{X,t}(T_t+B_t)<\infty,\qquad
       2(m_t)'_+=T_t,\quad (P')'_+=B_t,\quad
                     (\partial_{\log t})_+ E=S_t(0) .
       \quad}                                                       \tag{7}
$$
第一项由 [访块 (2)](order/sum.md) 和 (5)。对每条固定先验，$T_t,B_t$ 还都右连续。证明如下。

在固定有限距离上，$Y,Y$、$V,Y$、$V,V$ 的正向截断配对关于 $t$ 连续。翻号偶的各矩由 [局部连续](relative/continuity.md) 和 [无角点 (1)](order/smooth.md) 得到。对奇次磁窗与竖键矩的乘积，可乘上一枚边长 $L$ 大盒的两层平均再除以 $m_t$，改成偶的乘积。按 (5) 该平均在正向态中的方差至多 $C/L^3$，$m_t$ 在所用紧段连续且有正下盖，局部读数的二次矩有统一上盖。先在固定 $L$ 取极限，再让 $L\to\infty$ 即可。

从右侧趋近 $t$ 时，总磁响应和每个固定距离部分均收敛，故正的磁截断在远处尾量一致小。[正源稿的远截断比较](order/response.md#其余二阶导) 可先在任意有限环带上送 $h\downarrow0$。由此另两种响应也有同样的右侧尾控制，得到右连续。代入 [访块 (3)](order/sum.md) 的测度恒等式，取右差商得 (7)。同理在 $\chi_t$ 连续点都有双侧普通导数。特别 $P,m_t$ 分别为局部 $C^{1,1}$ 和局部 Lipschitz。

**范围。** (1)–(2) 对任意有限铁磁图有效。(5)–(7) 使用同格同单位的两份实际切线。此处未由可积性断言每个剂量有指数混合，也没有把压强方向的右导数等同于 [反向伸缩](relative/curvature.md) 的二阶系数。
