# 饱和后逐胞删除的首项与摊开导数一致

Lacia，ising-09。接[原质量上的删除系数 (1)–(8)](loss.md)、[摊开导数 (1)–(9)](../exchange/slope.md)、[重叠比较 (1)–(7)][overlap]、[祖先费用 (2)–(10)][ancestor]、[真探针单胞 (6)][probe]、[固定剂量 (6)](station.md)及各自的候选输入。以下给出另一侧的下盖。在原测度上将删除胞以外的所有点同时饱和，保留每枚胞独删时的最坏外背景。证明不需要把这份背景直接换成另一张表的梯度。

[overlap]: ../../20261211-ising-c4-10-replica-coupling/tilt/overlap.md
[ancestor]: ../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md
[probe]: ../../20261211-ising-c4-10-replica-coupling/tilt/true-probe.md
[deficit]: ../../20261211-ising-kac-fold/response/deficit.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cell.md

## 陈述

用[删除系数稿](loss.md)的全部假设和记号。特别 $0<p<1/3$，$\beta_j=(1+j)^{-p}$，$\mu$ 为同一份非零极限测度，
$$
   U_C=G(\mu)-G(\mu-\nu_C),\qquad
   V_C=\lim_{s\to\infty}\{A(s(\mu-\nu_C))-A(s\mu)\},\quad
   L_C=M_C^3/x_C^2,\qquad p_C=DP(\mu)[\nu_C]/M_C.
$$
$V_C^{\le J}$ 表只将 $A$ 中两种分盒费 $\Lambda$ 截至第 $J$ 层，其余项照旧。固定任意正整数 $k$ 满足 $3p+1/(k+1)<1$，写
$$
     R_J=J^{1/(k+1)}\log(2+J) H_J^\circ+J^{p-k/(k+1)} .
$$
$H_J^\circ$ 取删除系数稿的加宽几何平均，指数可预先减小。对任意 $\xi>0$ 及充分大 $J$，
$$
 \boxed{
 \begin{aligned}
   &0\le V_C^{\le J}\le V_C\le U_C,\\
   &\mathbb E_\sigma\sum_C
       \big(|V_C-c\,p_C L_C|+U_C-V_C^{\le J}
                        +\Lambda_{>J}(\infty\nu_C)-\xi L_C\big)_+
             \le C_{\xi,k} R_J .
 \end{aligned}}                                                     \tag{1}
$$
其中 $\Lambda_{>J}(\infty\nu_C)=\lim_{s\to\infty}\Lambda_{>J}(s\nu_C)$，每层仍对独立平移平均。尤有
$$
 \boxed{\qquad
    \lim_{N\to\infty}\frac1N\sum_{J=N}^{2N-1}
          \mathbb E_\sigma\sum_C
              \left|x_C^{2/3} V_C^{1/3}-M_C(c\,p_C)^{1/3}\right|=0 .
 \qquad}                                                            \tag{2}
$$
$V_C^{\le J}$ 可代替 $V_C$。在 $H_J^\circ\le C J^{p-1}\log(2+J)$ 的选层，(1) 左侧去掉 $-\xi L_C$ 仍为 $o(D_J)$，其中 $D_J=\mathbb E_\sigma\sum_C(M_C-y_C)$。这只断言三份量的差很小，不排除三者共同趋零。

## 在有界体密度上冻结原费用

沿用[自选胞稿 (1)](../exchange/select.md)的 $X$ 侧原表 $h$，只需其局部弱荷上盖与 $\sum_{j\le l} E_j\le C(1+l)^p$（这里的和从 $j=0$ 起）。$E_j=g_j^2\mathbb E\sum_P Q_X(h|_P)^3$。暂令 $x_C=Q_X(h|_C)$，$u_C=x_C\rho_C$，$z=\sum_C u_C$，$\rho_C$ 是该稿允许的重叠体窗。记
$$
  \mathcal F=-A_{\le J},\qquad
  F_0(a)=\epsilon\{Q(a)+m(a)[f]\}-b(a)[f],\qquad Q=Q_X .
$$
对每枚收费胞 $P$ 定义 $q_P(a)=g_i Q(a|_P)$，其中 $i$ 是该胞层号。单胞费对磁荷的导数为
$$
      p_i(q)=q^2\{\lambda_1\eta(q)+3\lambda_2\beta_i\},
                     \qquad\beta_i=0\quad(i<0).
$$
故在容量范围上 $0\le p_i(q)\le C q^2$，$|p_i'(q)|\le C q$，由[价格正则性][cell]。定义冻结读数
$$
       F_h(a)=F_0(a)+\sum_{i\le J}\mathbb E_\tau
                     \sum_{P\in\mathcal P_i^\tau} p_i(q_P(h))Q(a|_P).
$$
有 $D F_h(h)=D\mathcal F(h)$。在本页 $\tau$ 为收费格平移，$\sigma$ 为摊开格平移。设
$$
       H_J=2^{-\gamma J}+\sum_{j\ge0}2^{-\gamma |j-J|}E_j .
$$
以下用 $e=e(\sigma)$ 统称可取共同的非负上盖，$\mathbb E_\sigma e\le C H_J$。每处可加大固定倍，允许有限次相加。

首先，对任意体位置 $x$，有共同上盖
$$
   \sum_{i\le J}\mathbb E_\tau
          [p_i(q_P(h)) b(h|_P;x)]_{P\ni x}\le C .                  \tag{3}
$$
取任意有限段，所有层用同一平移使 $P_i(x)$ 嵌套。对 $l\ge i$，$P_l(x)\subseteq P_i(x)\cap B_{r_l}(x)$，故按[同根下盖的梯度式 (3)][deficit]，
$$
     b(h|_{P_i(x)};x)
              \le \exp\left(-c_0\sum_{l=i}^J q_{P_l(x)}(h)^2\right).
$$
阶梯指数差求和即可。这里及下文只需对体窗几乎处处的 $x$，取平移积分再穷竭有限段。

## 同一份替换费用可用三次

记 $h_C=h|_C$。给任意 $I$，置 $w=\sum_{C\in I} u_C$。对 $0\le d\le1$ 有
$$
 \begin{aligned}
  \sum_C|\mathcal F(h)-\mathcal F(h-h_C+u_C)|&\le e,\\
  |F_h(h+d w)-F_h(z+d w)|+
        |m(h+d w)[f]-m(z+d w)[f]|&\le e,\\
  |DF_h(z)[w]-D\mathcal F(z)[w]|&\le e .                            \tag{4}
 \end{aligned}
$$
同一个 $e$ 对所有选法可用。第一行不沿逐胞次序更新其余背景。核对这种用法如下。

* [重叠稿 (5)–(6)][overlap]、[真探针 (6)][probe]和[祖先稿 (4)–(10)][ancestor]给每个编号单独的替换上盖。其余编号可各留原状态或摊开状态，固定倍局部大盒的磁荷由 $h+2z$ 上盖。对 $i\le J$ 的收费胞，所乘的两端 $q_P^2$ 之和由祖先稿的 $C A_i(C)^2$ 支付，$A_i(C)=g_i Q(h|_{B_{B_0r_i}(o_C)})$，$o_C$ 为胞心，$B_0$ 固定充分大。整枚时用外环指数，切开时用碰壁概率。每个编号的上盖不依赖其余编号的替换顺序，故可逐个以其它编号全部取原状态计，最后仍由同一份可和上盖支付，如[自选胞稿](../exchange/select.md#逐个编号的替换)。单独均只取期望的结论本身不够。
* 第二行逐个把 $h_C$ 换为 $u_C$，公共的 $d w$ 全程保留。这时本编号也可能有一份额外的 $d u_C$。在近邻项里把它和其它未改分量一起归入 $N$。重叠稿 (5) 的首行可把每个摊开分量拆成至多两份，均由自己的质量上盖，故第二行中只要将 $v_*$ 加倍。近邻原场仍只含互异编号，切口仍取原表 $h$。$h+2z$ 支付其余近环与远环上盖，祖先稿 (9) 所需的外环荷下盖因增加非负场而保持。只乘冻结的 $p_i(q_P(h))$ 时，仍由同一个 $C A_i(C)^2$ 支付，在 $i<0$ 则由 $C g_i^2$ 支付。故逐胞绝对费用没有新增层数因子。
* 最后一行按 $0\le w\le z$ 及 GHS，$D Q(z|_P)[w|_P]\le Q(z|_P)$。乘上 $|p_i(q_P(h))-p_i(q_P(z))|$，至多为 $C(q_P(h)^2+q_P(z)^2)|Q(h|_P)-Q(z|_P)|$，按重叠版的祖先稿 (2) 得证。

## 独删时的最坏外背景

有
$$
   \sum_C\big( D\mathcal F(h)[u_C]
                  -\{\mathcal F(h)-\mathcal F(h-h_C)\}\big)_+
                                  \le e .                          \tag{5}
$$
先用 (4) 第一行。余下对每个 $C$ 比较
$$
        a=h-h_C+s u_C,\qquad a'=h+s u_C,\qquad 0\le s\le1 .
$$
$\mathcal F(a)$ 的沿 $u_C$ 导数在 $s$ 上积分即所需替换后增量。对于 $b=DQ,c_f=D(m[f])$，GHS 给 $b(a)\ge b(a'),\ c_f(a)\ge c_f(a')$。对 $\ell=-D(b[f])$ 用[摊开导数 (9) 的删根式](../exchange/slope.md#x-侧只用一个方向的曲率)，得
$$
       \ell(a)\ge \ell(a')-2(m(a')[f]-m(a)[f]) b(a)
                    \ge \ell(a')-C x_C .
$$
末步由 GHS 及[环带磁化 (4)](../annulus.md)。对每一枚收费胞也有 $b(a|_P)\ge b(a'|_P)$。费用系数若下降，按 $Q(h|_P)-Q(a|_P)\le Q(h_C)\le x_C$，其贡献在 $u_C$ 积分后至多
$$
           C x_C^2\sum_{i\le J} g_i^2 M_i(C),\qquad
    M_i(C)=Q(h|_{B_{B_0r_i}(o_C)}) .
$$
这里先在 $i$ 层将每片 $u_C|_P$ 的质量相加，不要求 $u_C$ 与 $h_C$ 有共同支撑。

从 $a'$ 比较回 $h$，只需支付同编号一份体窗的自作用。对 $b,c_f$ 及限制到任意 $P$ 的 $b$，导数从 $h$ 至 $a'$ 的相对下降至多
$$
                 2 m(h+u_C)[u_C] .
$$
确实在原格用双流删根 $0\le-D_v\Gamma(i,j)\le2m[v]\Gamma(i,j)$，见[删根首导 (1)](../polar/contact.md#一阶密度)。沿 $u_C$ 或 $u_C|_P$ 积分，磁化的上盖可取全部 $h+u_C$ 处的读数，协方差上盖取各自初值。远腿和分离探针分别作正权传递即可，本处先固定有界体密度。于是 (3) 给收费项在 $u_C$ 积分后的总下降至多 $C x_C m(h+u_C)[u_C]$。对 $\ell$ 利用[外部费用 (2)](../exchange/response.md#一枚源和一个探针)令其中的 $u$ 为 $\tau' u_C$，$z=s u_C$，除以 $\tau'$ 后取 $\tau'\downarrow0$，得到
$$
        |(\ell(h)-\ell(a'))[u_C]|
           \le C (b(h)-b(a'))[u_C]+C x_C^2 .
$$
以上未将任一删胞后的梯度上盖为完整背景的梯度。

核对剩余总费用。需要
$$
   \sum_C\left(x_C^2+x_C^2\sum_{i\le J} g_i^2 M_i(C)
                     + x_C m(h+u_C)[u_C]\right)\le e .             \tag{6}
$$
首项由 $C T_J/g_J$ 支付，粗于单位的环也被这同一项控制。$0\le i\le J$ 时有
$$
  g_i^2 x_C^2 M_i(C)
     \le (g_i/g_J)x_C\{(g_Jx_C)^2+A_i(C)^2\}.
$$
用[祖先费用 (7)][ancestor]及滑动幂，按 $C,i$ 求和取期望得 $C H_J$。磁化项用[环带 (4)](../annulus.md)，至第 $J$ 层按同一项支付，由[重叠 (4)][overlap]取得局部上盖。第 $i>J$ 层在固定格上取边长 $r_i$ 的胞 $B$，$B^*$ 是固定倍放大，$\bar m(B^*)=Q((h+z)|_{B^*})$。用体密度上盖，该层磁化项求和至多
$$
 \begin{aligned}
   &C\,2^{-3(i-J)}g_i^2
       \sum_C x_C^2\sum_{B:\, B\cap B_{A r_J}(o_C)\ne\varnothing}
                                               \bar m(B^*)\\
    &\qquad \le C\,2^{-(i-J)}(K_i/K_J)^{2/3}
                          E_J^{2/3}\widehat E_i^{1/3},
       \qquad \widehat E_i=E_i+2^{-(6-2\beta)(i-J)}E_J .
 \end{aligned}
$$
每个小盒只配有界枚编号，每枚编号配 $O(2^{3(i-J)})$ 个小盒，使用 Hölder 与重叠稿的局部上盖。$K_i=g_i^2$，滑动上幂 $\beta<3/4$ 给 $1-4\beta/3>0$，故此处仍有几何衰减。这就证得 (6)，进而证得 (5)。

## 共同加入正方向的割线

对任意 $I$ 及 $0<d<1/4$，有
$$
      F_h(h+dw)-F_h(h)\le d(1+C d+C e)\,D\mathcal F(h)[w] .        \tag{7}
$$
对 $F_h$ 中的 $Q,m[f]$ 用 GHS。对 $\ell(h+s w)$，删根式给上盖
$\ell(h)+2(m(h+dw)[f]-m(h)[f]) b(h)$，$0\le s\le d$。括号按 (4) 第二行和 $0\le w\le z$ 至多 $C e+d\,m(z)[f]\le C(e+d)$。因 $D\mathcal F(h)\ge\epsilon b(h)$，积分即得 (7)。无需把 $|w|$ 当成一致有界量。

现在仅在摊开端写
$$
            f_1(s)=\frac{d}{ds}F_h(z+s w),\qquad 0\le s\le1/4 .
$$
对上文固定的 $k$ 有
$$
        0\le f_1(s)\le C f_1(0),\qquad
            \|f_1^{(k)}\|_\infty\le C_k(1+J)^p .                   \tag{8}
$$
首式由 GHS 及 $\ell\le C b$，冻结系数非负。次式对 $F_0$ 用[有界相对方向的导数](../polar/contact.md#非负子源方向的一致导数)。每个 $Q((z+s w)|_P)$ 的相应高阶导数由 $C_k Q(z|_P)$ 支付，因 $0\le w|_P\le z|_P$，使用同一正实部证明。乘 $p_i(q_P(h))$ 后按层求和，$i\ge0$ 时用重叠稿局部上盖，得到 $C_k\sum_{0\le i\le J}E_i$，$i<0$ 时用支撑容量和 $\sum_{i<0}g_i^2$。若 $Q(z|_P)=0$，相应读数恒零。冻结后没有用到 $\eta$ 的高阶光滑性。

对任意给定 $\theta\in(0,1/2)$，$d$ 充分小时，(8) 蕴含
$$
       \frac{F_h(z+dw)-F_h(z)}d
               \ge (1-\theta) f_1(0)-C_{\theta,k} d^k J^p .         \tag{9}
$$
取 $A_0$ 足够大且 $A_0d\le1/4$。在 $[0,A_0d]$ 上用零点的 $k-1$ 次 Taylor 多项式近似 $f_1$，余项至多 $C_k(A_0d)^k J^p$。对这固定次数多项式，导数的上确界至多为函数上确界的 $C_k/(A_0d)$ 倍，由缩放及有限维范数等价。故 $0\le s\le d$ 时，$|f_1(s)-f_1(0)|\le (C'_k/A_0) f_1(0)+C_{k,A_0}d^k J^p$。先选 $A_0$ 再取区间平均得 (9)。短割线只取向上的正方向。

合并 (4)、(5)、(7)、(9)。记 $H(z)=D\mathcal F(z)$，$D_C^{\rm del}(h)=\mathcal F(h)-\mathcal F(h-h_C)$。在 $e\le c_\theta$ 时，取 $c_\theta,d$ 充分小，得到对全部 $I$ 同时成立的
$$
       \sum_{C\in I}D_C^{\rm del}(h)
         \ge (1-2\theta)\sum_{C\in I} H(z)[u_C]
                              - C_{\theta,k}\{e/d+d^k J^p\}.
$$
在 $e>c_\theta$ 时，右端正项有确定上盖 $C(1+J)^p$，不过为保留原误差的阶，可将 $e$ 截回小量的条件去掉。具体由 (7) 和 (4) 得除数 $1+C d+C e$，而 $\sum_C H(z)[u_C]$ 有**常数**上盖。其 $F_0$ 部分由 (8) 的同一相对导数估计，费用部分由 $q\,p_i(q)\le C\int_0^q p_i(u)\,du$ 和 GHS 至多 $C\Lambda_{\le J}(z)$。按[重叠祖先 (2)][ancestor]的逐平移上盖，$\Lambda_{\le J}(z)\le\Lambda_{\le J}(h)+e$。若 $\Lambda(h)$ 一致有界，$e>c_\theta$ 时正项至多 $C_\theta e$，故仍有上式。以下使用这一附加假设，原联合近极大列表及其全部子表均满足。按正部选 $I$，令 $d=J^{-1/(k+1)}$，得到
$$
      \boxed{\quad
      \mathbb E_\sigma\sum_C
          \big((1-2\theta)H(z)[u_C]-D_C^{\rm del}(h)\big)_+
         \le C_{\theta,k}\{J^{1/(k+1)}H_J+J^{p-k/(k+1)}\}.
      \quad}                                                        \tag{10}
$$

## 固定层先让有限剂量逼近饱和

对于与 $\overline D$ 相交的每枚 $C$，先按几何位置固定 $\rho_C$，允许依赖 $\sigma$，不依赖第 $n$ 张原表及剂量。可在离胞心 $C_D r_J$ 内向 $D$ 某一分立方内部移一枚半径为 $c_D r_J$ 的光滑概率体窗，按有限个分立方的预定顺序选择。边界有质量也不影响此选法。于是真正的极限摊开表是
$$
              z=\sum_C x_C\rho_C,\qquad
     m'=\sum_C M_C\rho_C,\qquad x_C=Q_X(\infty\nu_C).
$$
在 (10) 中先取 $h=s\mu_n$，保持 $J,s<\infty$ 固定，$\mu_n$ 为原列的 $Y$ 输入。略去有限项后 $s\mu_n\le\mu_n/t_n$，故所需强表上盖和 $H_J$ 的右端均可直接使用原列的上盖。左端按[固定剂量 (6)](station.md)先送 $n\to\infty$，得到 $\mathcal F(s\mu)-\mathcal F(s(\mu-\nu_C))$，摊开表则暂用 $x_C(s)=Q(s\nu_C)$。随后 $s\to\infty$。左端由单调有穷极限及固定层的有限项连续性传至 $V_C^{\le J}$ 和上述 $z$。因此
$$
   \mathbb E_\sigma\sum_C
      \big((1-2\theta)H(z)[x_C\rho_C]-V_C^{\le J}\big)_+
                   \le C_{\theta,k} R_J .                         \tag{11}
$$
这里按[固定胞荷 (15)](../entropy/root.md)传递原列右端每个固定 $E_l$，几何尾用原列共同多项式上盖。左端只需 Fatou。固定 $J$ 的 $H(z)[x_C\rho_C]$ 连续性也可先按 $z$ 系数的收敛得有界体密度下的梯度传递，对有限个收费层用同一证明，$i\to-\infty$ 由 $C g_i^2$ 的可和上盖消去。此处从未把 $\mathcal F(\mu_n/t_n-\nu_{n,C}/t_n)$ 的极限自动认作 $\mathcal F(\infty(\mu-\nu_C))$。

再对原列本身应用[摊开导数 (1)](../exchange/slope.md)。固定 $J$ 用同一套 $\rho_C$，$x_{n,C}$ 的平均收敛可先取子列为几乎处处的收敛，各固定层同时处理。慢增项 $P'(m')$ 在固定 $J$ 下也连续传递，因有限窗的体密度有只依 $J$ 的上界，细端由滑动幂给几何衰减。合用[原价比较 (8)](loss.md)，对任意 $\xi>0$ 有
$$
   \mathbb E_\sigma\sum_C
      \big(|H(z)[x_C\rho_C]-c\,p_C L_C|-\xi L_C\big)_+
                    \le C_\xi\log(2+J)H_J^\circ .
$$
先取 $\theta$ 足够小，$c\,p_C$ 有共同上界。将此式、(11) 和[删除系数 (1)](loss.md)合并，得到 (1) 中尚未加入 $\Lambda_{>J}(\infty\nu_C)$ 的版本。

## 留下所有独算细费

在固定 $i>J$ 的收费格，若一枚收费胞 $P$ 完全包含于 $C$，则单独删除 $C$ 会节省这枚 $P$ 的全部费用。否则只用费用非负单调。因而
$$
   \Lambda_{>J}(\infty\nu_C)
                 \le V_C-V_C^{\le J}+e_C^{\rm wall},\qquad
             \mathbb E_\sigma\sum_C e_C^{\rm wall}\le C H_J .
$$
确实，先固定 $P$，$\sigma$ 使 $P$ 碰到切分网面的概率至多 $C2^{J-i}$，同时最多触及八枚 $C$。其在任意 $C$ 内的独算费用至多为整胞费用，故把这些碰壁贡献在所有层相加至多 $C\sum_{i>J}2^{J-i}E_i$。对任意有限剂量均可如此计算，再作单调极限。这一误差和 $U_C-V_C^{\le J}\ge V_C-V_C^{\le J}$ 一起给 (1)，用较小的 $\xi$ 吸收固定倍数。

最后使用[删除系数稿末段](loss.md#代回极限驻性)的同一个 Hölder 步骤。$R_J$ 在 $N\le J<2N$ 的平均至多 $C N^{p-1+1/(k+1)}\log^2(2+N)$，乘 $N^{2p}$ 后趋零，故有 (2)。选层的结论用 $L_C\le C d_C$ 及 $D_J\ge c_0(1+J)^{-2p}$。

全部上盖都先对固定层的非零极限测度成立。式 (1) 同时压低了原变分删除不等式的松量和每枚胞内的独算细费，但没有把零松量从层平均提升为对某个固定正直径可测集合的恒等式。
