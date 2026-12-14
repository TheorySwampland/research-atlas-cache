# 真面热浴的时空二点与物理层传递的全时比较

## 1　结论

沿用[平方交叉比稿第 1、3、6 节](cap.md)的原格、候选前提、真实面边际 $\mu$ 和整面转移 $T$。另用[磁二点与滑动幂][input]。记 $G(x)=E\sigma_0\sigma_x$，$g(r)=\sqrt{G(\lfloor r\rfloor e_3)}$，于是 $G(x)\asymp g(|x|)^2$，$g(0)=1$，且
$$
 c(s/r)^\beta\le g(r)/g(s)\le C(s/r)^\alpha,
           \qquad 1\le s\le r,\qquad 1/2<\alpha\le\beta<3/4 .
$$
下文为纸面候选。动力学始终在真实零面边际上，整面以外的原格变量都已积分掉。这里没有给出三维体自旋的局部 Glauber 动力学结论。

记 $E_B$ 为给定平面片 $B$ 外的其余整面后重抽片内，视为 $L^2(\mu)$ 上的条件期望。$h\ge1$ 取整数。用上述平方交叉比稿 (6) 的 $W_i^+$，即按边长 $h$ 分格，每格加周围固定 $K$ 圈，$K$ 足够大。令
$$
       L_h=\sum_i (I-E_{W_i^+}),\qquad U_t=e^{-tL_h}.
$$
取非负最大闭型。$h=1$ 时也可直接用普通单站热浴 $L_1=\sum_x(I-E_{\{x\}})$。每片速率取一，或各取固定正上下界间的任意常数，后者不要求空间平移不变。$h$ 方格的任意平移平均也可用。以下常数可依赖 $K$ 和速率上下界，一致于 $h$。

**定理。** 有全时二次型比较
$$
 \boxed{\quad c(I-T^{\lfloor th\rfloor})\le I-U_t
               \le C(I-T^{\lfloor th\rfloor}),\qquad t\ge1 .\quad}       \tag{1}
$$
进一步，任意两个面站 $x,y$、$d=|x-y|$、$t\ge0$，有逐点双侧估计
$$
 \boxed{\begin{aligned}
 c\big[g(d+th)^2+e^{-Ct}g(d)^2\big]
       &\le \langle\sigma_x,U_t\sigma_y\rangle\\
       &\le C\big[g(d+th)^2+e^{-ct}g(d)^2\big] .
 \end{aligned}}                                                        \tag{2}
$$
特别，真实面**单站**重抽的时空二点满足
$$
      \langle\sigma_x,U_t\sigma_y\rangle\asymp g(d+t)^2
                                  \qquad(t\ge0).                      \tag{3}
$$
对一般 $h$，$t\ge C_0\log(2h)$ 时也可去掉 (2) 两边的指数项。固定正时间让片宽趋无穷时，单站有正概率未经更新，指数项必须保留。

(1) 中两侧半群一般不交换，也没有从对角型上盖推出混合配对的逐项上盖。证明 (2) 另用一个序关系。相隔任意正整数高度的整面往返传递和热浴，都只能降低任意两个递增读数之间的配对。这个关系允许在下界中把两端同时放到低能区，在上界中则能把任意晚时刻的物理层预测换回初始预测。

## 2　两种二次型

记 $\mathcal D_h(f)=\|L_h^{1/2}f\|_2^2$，定义域为各片重抽的均方损失可和的 $L^2$ 函数。有限部分和为有界型，极限型闭，面柱稠密于二次空间。令 $A_h=I-T^{2h}$。有
$$
  \langle f,A_h f\rangle\le C\mathcal D_h(f),\qquad
  \mathcal D_h(T^h f)\le C\langle f,A_h f\rangle .                    \tag{4}
$$
第一式左侧正是给定下方相距 $h$ 的整面后的期望条件方差。由[平方交叉比稿 (6)](cap.md)，再把每片重抽时额外给定的下面撤掉即得。对无界读数先作截断，截断不增各片型。普通单站版本用该稿第 4 节末的有限能比较。第二式从同稿 (10) 得到，每一片的条件方差由该片振荡的平方控制，积分右端用全方差公式。速率改变以及平移平均在 (4) 中均直接成立。

有
$$
      c A_h\le L_h(I+L_h)^{-1}\le C A_h .                           \tag{5}
$$
事实上中间的二次型是 $\inf_v(\|f-v\|_2^2+\mathcal D_h(v))$，由谱定理或配方即知。用 $0\le A_h\le I$ 和 (4) 第一式给下盖。取 $v=T^h f$，因 $0\le T\le I$ 有 $(I-T^h)^2\le A_h$，再用 (4) 第二式即得上盖。这里 $T$ 非负来自最近邻键面的反射正性，也可在有限对称自由盒中将每条跨面权 $e^{\beta_c ss'}$ 写成 $\cosh\beta_c+ss'\sinh\beta_c$ 后展开，再取极限。站面分隔使各正整数层的传递恰为 $T$ 的幂。

对 (5) 用保序函数 $q_t(a)=ta/(1+ta)$，其保序性由逆算子反序即得。常数乘子穿过此函数只改共同常数。标量比较
$$
 q_t\big(\lambda/(1+\lambda)\big)\asymp1-e^{-t\lambda},\qquad
 q_t(1-z^{2h})\asymp 1-z^{\lfloor th\rfloor}
$$
对 $\lambda\ge0$、$0\le z\le1$、$t\ge1$ 一致成立。第一式两侧同阶于 $\min(1,t\lambda)$，第二式可写 $z=e^{-u}$ 后比较 $\min(1,thu)$。这证明 (1)。

## 3　递增配对的序

以下 $F,G$ 为有界递增面柱及其 $L^2$ 闭包中的读数。$E_B,T^m$ 均保持该锥，并且
$$
 \langle F,(I-E_B)G\rangle\ge0,\qquad
 \langle F,(I-T^{2m})G\rangle\ge0 .                                  \tag{6}
$$
第一式是给定片外后的平均条件协方差。第二式由反射和平面分隔，恰等于给定距离 $m$ 的下面后的平均条件协方差。两种条件律均满足 FKG，给定值增加时递增读数的条件均值不减。可以先只给定有限图样，由有限体积铁磁性和耗尽得到，再按鞅收敛给定无限面。因而保锥和两式均可在上述闭包中使用。

$U_t$ 也保持该锥，且
$$
                    0\le \langle F,(I-U_t)G\rangle .              \tag{7}
$$
先只对有限片求和，指数展开为各重抽投影的随机乘积，保锥。对时间求导，每项用 (6) 即得配对不增。按递增闭型的强预解收敛，半群在每个正时间强收敛到最大型的半群，故得 (7)。也可对任意 $t>0$ 用型导数
$$
 -\partial_t\langle F,U_tG\rangle=\mathcal D_h(F,U_tG)
$$
当 $F$ 属于型域时成立，各片项非负，使用 Cauchy 可和。$F,G$ 如分别中心化，所有这些配对本身非负，由 FKG 和保锥得到。

## 4　下盖

两次用 (6) 及保锥，对任意 $r\ge h$，
$$
 \langle\sigma_x,U_t\sigma_y\rangle
         \ge\langle T^{2r}\sigma_x,U_t T^{2r}\sigma_y\rangle .
$$
右端在 $t=0$ 是原格两点，$r\ge d$ 时至少 $c g(r)^2$。由 (4) 和谱演算，
$$
 \begin{split}
 \mathcal D_h(T^{2r}\sigma_x)
 &\le C\langle\sigma_x,T^{4r-2h}(I-T^{2h})\sigma_x\rangle
     \le C(h/r)g(r)^2 .
 \end{split}                                                       \tag{8}
$$
最后一步在 $0\le z\le1$ 时留出 $z^r$，余下 $z^{3r-2h}(1-z^{2h})\le Ch/r$。用 $0\le I-U_t\le t L_h$ 和 Cauchy，右端的时变误差至多 $C(th/r)g(r)^2$。取 $r$ 为 $d+h(1+t)$ 的充分大固定倍数并取整，得到 $c g(d+th)^2$ 下盖，先限于 $t\ge1$。

另记 $a(t)=\langle\sigma_x,U_t\sigma_y\rangle$。由 (6) 和 FKG，每个包含 $x$ 的片对 $-a'(t)$ 至多贡献本片速率乘 $a(t)$，其它片贡献零。共同总速率有界，故 $a(t)\ge e^{-Ct}a(0)$。这也覆盖 $0\le t\le1$ 时的第一项下盖。(2) 的下半完成。

## 5　上盖

每个 $x$ 均有总速率至少 $c_0>0$ 的片包含以 $x$ 为心的一张小方片 $D_x$，取半宽 $h$，必要时将 $K$ 加一。普通单站链直接取 $D_x=\{x\}$。记
$$
          m_x=E_{D_x}\sigma_x,\qquad
          \|m_x\|_2\le C g(h).
$$
后式可用三维立方内的全正边界单臂上盖，再对面外图样取条件均值。单站情形直接用有界性。

**先对已平滑的自旋作时间估计。** 写 $v=U_s m_x$、$b(s)=\|v\|_2^2$。对每个整数 $r\ge h$ 有
$$
 \begin{aligned}
 b(s)&\le \|T^r v\|_2^2+C(r/h)\mathcal D_h(v),\\
 \|T^r v\|_2^2
   &\le\langle m_x,T^{2r}m_x\rangle
    \le\langle\sigma_x,T^{2r}\sigma_x\rangle=g(r\cdot 2)^2 .
 \end{aligned}                                                       \tag{9}
$$
第一行用 $I-T^{2r}\le C(r/h) A_h$ 和 (4)。第二行对 $\langle v,T^{2r}v\rangle$ 的两端先后撤去 $U_s$，每次用 (7)；再用 (6) 撤去两端的 $E_{D_x}$。这里没有把热浴与层传递交换次序。

因 $b'(s)=-2\mathcal D_h(v)$，(9) 给出
$$
                       b(s)\le C g(h(1+s))^2 .                     \tag{10}
$$
具体地，固定 $A>2\beta$，取 $\delta>0$ 充分小，对 $s\ge 1/\delta$ 用 $r=h\lceil\delta s\rceil$。由 $b'\le0$ 和 (9)，可取 $\delta$ 使
$$
           b'(s)+(A/s)b(s)\le (C_\delta/s) g(hs)^2 .
$$
乘 $s^A$ 积分，用 $g(hu)/g(hs)\le C(s/u)^\beta$ 及 $b(0)\le C g(h)^2$。有界时间由收缩性即得 (10)。这一步之所以先平滑，是为了初值上盖与 $h$ 一致。

**撤去平滑。** 对中心化的递增读数 $G$ 置 $a_G(t)=\langle\sigma_x,U_t G\rangle$。在包含 $D_x$ 的每个片 $B$ 上有
$$
   \langle E_B\sigma_x,U_t G\rangle\le\langle m_x,U_t G\rangle ,
$$
因为 $E_B E_{D_x}=E_B$，对 $m_x$ 用 (6) 即可。其它片按 (6) 仍有非负耗散。因而
$$
    a'_G(t)\le -c_0 a_G(t)+c_0\langle m_x,U_t G\rangle .
$$
最后一个配对随 $t$ 不增，在 $[t/2,t]$ 积分得到
$$
 a_G(t)\le e^{-c_0t/2}\langle\sigma_x,G\rangle
                       +\langle m_x,U_{t/2}G\rangle .              \tag{11}
$$
先取 $G=\sigma_y$，再对第二项交换两端，初始读数取 $m_x$。用 (6) 和 (10) 得
$$
 \begin{aligned}
 a(t)&\le 2 e^{-c_0t/4}G((x-y,0))+\langle m_x,U_{t/4}m_y\rangle\\
     &\le C e^{-ct}g(d)^2+C g(h(1+t))^2 .
 \end{aligned}
$$
这里最后用 $U_{t/8}$ 分到两端。又 $a(t)\le a(0)$。若 $d\ge th$ 直接用后一项空间界，否则用前一显示式，给 (2)。用磁滑动幂，$t\ge C_0\log(2h)$ 时指数项被第一项吸收，$h=1$ 时剩余有界时间扩大常数即得 (3)。

## 6　磁窗相关时间与单自旋谱

令 $M_R$ 为边长 $R\ge1$ 方片上的自旋平均。由 (2) 在两端求和，
$$
  \begin{split}
 c\big[g(R+ht)^2+e^{-Ct}g(R)^2\big]
    &\le\langle M_R,U_t M_R\rangle\\
    &\le C\big[g(R+ht)^2+e^{-ct}g(R)^2\big],\\
   \int_0^\infty\frac{\langle M_R,U_t M_R\rangle}
                    {\|M_R\|_2^2}\,dt&\asymp 1+R/h .              \tag{12}
  \end{split}
$$
求和上盖用 $2\beta<2$，时间积分上盖用 $2\alpha>1$。因此以这个相关时间定义的单站热浴磁窗动力学指数恰为一。

取单站热浴，$\nu_x$ 为 $L_1$ 在 $\sigma_x$ 上的谱测度。存在 $0<a<A<\infty$ 使
$$
             \nu_x([a/t,A/t])\asymp g(t)^2
                         \qquad(t\ge1).                           \tag{13}
$$
上盖用 (3) 在 $d=0$ 的 Laplace 变换。下盖中，低于 $a/t$ 的质量至多 $e\langle\sigma_x,U_{t/a}\sigma_x\rangle\le C a^{2\alpha}g(t)^2$。高于 $A/t$ 的谱对时间 $t$ 的贡献至多 $e^{-A/2}\langle\sigma_x,U_{t/2}\sigma_x\rangle\le C e^{-A/2}g(t)^2$。两头同时取小即得。

这些比较与[位置时钟稿][count]的沿磁子列谱收敛问题互补。这里使用常速或有界速率的平面重抽，直接在原格对每个时间估计，既未取磁子列也未识别时间归一常数。由于 (6)–(7) 的混合配对估计使用递增性，尚不能用于翻号偶的中心化剪切，(1) 也没有给出系数为一的反向预测等号。本稿未证唯一性。

[input]: ../../20261212-ising-cft-independent/input.md
[count]: ../../20261213-single-source-dynamics/work/counting.md

## 7　把普通热浴的时间标定提高到单个原格磁点的精度

本节只取速率一的普通单站热浴，另采用 07 [普通热浴 (1)][time] 及其候选上游。该文给出常数 $\gamma_*>0$，对任一半宽 $R$ 片上的任意一致有界读数，在时间 $\gamma_* tR/2$ 和真实层数 $\lfloor tR\rfloor$ 间有 $o(1)$ 的二次误差。单站磁预测本身已趋零，直接代入不足以识别其振幅。记 $\kappa=\gamma_*/2$。

**定理。** 对 $0<a<b<\infty$ 以及任意固定 $M<\infty$，
$$
 \boxed{\quad
  \lim_{R\to\infty}\;
  \sup_{a\le t\le b}
  \sup_{\substack{F\text{ 只读半宽 }MR\text{ 的面片}\\
                 \sum_i\operatorname{osc}_i F\le1}}
    \frac{\|(U_{\kappa tR}-T^{\lfloor tR\rfloor})F\|_2}{g(R)}=0 .
           \quad}                                                    \tag{14}
$$
这里 $\operatorname{osc}_i F$ 是只翻站 $i$ 时的最大绝对差，对所有其它图样取上确界。面片中心任意。特别，
$$
 \sup_{a\le t\le b}\sup_{x,y\in\mathbb Z^2}
  \frac{\big|\langle\sigma_x,U_{\kappa tR}\sigma_y\rangle
                  -G((x-y,\lfloor tR\rfloor))\big|}{g(R)^2}
              \longrightarrow 0 .                                  \tag{15}
$$
故在 $|x-y|\le MR$ 时相对误差趋零。仍无需固定切线。沿磁切线，热浴的分离单自旋二点因此和物理点二点有同一极限。

### 7.1　先平滑哪一个时间

中心化 $F$ 并置 $S=\sum_i(\operatorname{osc}_i F)\sigma_i$。$F_\pm=(S\pm F)/2$ 均递增，$F=F_+-F_-$，$S=F_++F_-$。由 (3)、磁滑动及 Cauchy，
$$
                   \|U_u S\|_2+\|T^{\lfloor u\rfloor}S\|_2
                         \le C g(u)\qquad (u\ge1).
$$
$F$ 也有同样估计，例如 $\|U_u F\|_2^2\le\|U_u S\|_2^2$，由 $F_+,F_-$ 的交叉项非负。

取 $s=\kappa tR$，另取整数层数 $1\le r\le R$。对递增读数 $V$，由 (6)
$$
 \begin{aligned}
 \|U_s(I-T^{2r})V\|_2^2
    &=\langle V,(I-T^{2r})U_{2s}V\rangle
      -\langle V,(I-T^{2r})U_{2s}T^{2r}V\rangle\\
    &\le \langle V,(I-T^{2r})U_{2s}V\rangle .
 \end{aligned}
$$
应用于 $F_\pm$ 再相加，右侧交叉项均非负，得到
$$
  \|U_s(I-T^{2r})F\|_2^2\le
                     2\langle S,(I-T^{2r})U_{2s}S\rangle .            \tag{16}
$$
直接对右侧用 Cauchy 会丢失一个磁振幅。取中间时间 $1\le l\le R$，用 (7) 给
$$
 \begin{aligned}
 \langle S,(I-T^{2r})U_{2s}S\rangle
 &\le \langle S-U_l S,U_{2s}S\rangle
         +\langle U_l S,(I-T^{2r})U_{2s}S\rangle\\
 &\le C(l/R)g(R)^2+C g(l)\sqrt{r/R}\,g(R) .                        \tag{17}
 \end{aligned}
$$
第一步只在被减的 $\langle S,T^{2r}U_{2s}S\rangle$ 上加一次热浴。第二步中，第一项用谱上盖 $(1-e^{-l\lambda})e^{-2s\lambda}\le C(l/R)e^{-s\lambda}$。第二项对第一向量用热浴磁衰减，另一向量用
$$
  \|(I-T^{2r})U_{2s}S\|_2^2\le Cr\mathcal D_1(U_{2s}S)
                   \le C(r/R)\|U_s S\|_2^2
$$
即 (4) 和谱演算。选 $l=R(r/R)^{1/(2+2\beta)}$，于是有
$$
           \|U_s(I-T^{2r})F\|_2
                \le C (r/R)^{1/(4+4\beta)}g(R) .                    \tag{18}
$$
物理层这一侧用谱演算也有 $\|T^{\lfloor tR\rfloor}(I-T^{2r})F\|_2\le C(r/R)g(R)$，留出约一半层数先对 $F$ 作磁平滑。

### 7.2　有界图样的时间标定

固定 $0<\epsilon<1$，取 $r=\lfloor\epsilon R\rfloor$，则
$$
  \|T^{2r}F\|_\infty\le Cg(r),\qquad
  \|T^{2r}F-E[T^{2r}F\mid P_0|_{D_{KR}}]\|_\infty\le Cg(KR)
                           \quad(K\ge 4(M+2)).
                                                                    \tag{19}
$$
第一式由单调耦合，对任意底面图样，所有目标站的条件均值夹在全正底和全负底之间，单站振幅至多 $C g(r)$。单调比较时 $F$ 的均值差绝对值至多 $S$ 的均值差，因为 $S\pm F$ 递增。将两份图样夹在共同的上下极值之间即可，最后用中心化。

第二式给定 $D_{KR}$ 上的共同图样，只改动片外底面。每个目标站到改动处的距离至少 $cKR$。对单站概率用[共同实场赔率][cross2]，共同底面给出删点和实场，撤去后填回到整格，改动处由半宽 $c'KR$ 的全正壁替代，故单站振幅至多 $C g(KR)$。同样用 $S\pm F$ 即得。也可先在大有限盒中完成这些比较再撤远壁。

将 (19) 第二式中的条件均值除以 $C g(r)$，在半宽 $KR$ 的面片应用 [07 普通热浴 (1)][time]，相对时间改为 $tR/\lceil KR\rceil$。先固定 $\epsilon,K$，所得二次误差乘回 $C g(r)$ 为 $o_{\epsilon,K}(g(R))$。两边撤片各付 $C g(KR)$，再用 (18) 和其物理层版本撤去 $T^{2r}$。除以 $g(R)$ 后，上极限至多
$$
               C\big[K^{-\alpha}+\epsilon^{1/(4+4\beta)}\big].
$$
取 $K\to\infty$、$\epsilon\downarrow0$，证 (14)。

(15) 对两个单站分别应用 (14)，每端时间减半。另一端范数由 (3) 或物理二点均为 $O(g(R))$。若物理总层数为奇数，补一层的误差由 $\|(I-T)T^{\lfloor tR/2\rfloor}\sigma_x\|_2\le C g(R)/R$ 给出，方法同 (18) 后的物理层估计。单站估计可逐端平移，故不限制两站间距。

(14) 已经消除了单磁点本身随格距消失带来的误差。对一枚固定的去热剪切，它仍只有 $o(g(R))$ 精度，而所求的应力尺度是 $R^{-3}$。在 (16) 中把这类带符号读数用 $S$ 的两份磁响应控制，恰好会失去所需的抵消。

[time]: ../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md
[cross2]: ../../20261211-tangent-uniqueness/box/posterior.md

## 8　相隔正物理时间的任意多枚原格磁点

继续使用第 7 节的单站热浴和 $\kappa$，另用 07 [方片条件熵 (1)][entropy]、[超压缩 (2)][ultra] 及其候选上游。$\eta_s$ 表从真实面边际平衡出发的热浴，有限时刻的联合读数按 $U$ 解释。$k$ 为任意固定正整数。设 $|x_i|\le MR$，$n_i$ 是依次增加的整层，$aR\le n_{i+1}-n_i\le bR$，$0<a<b<\infty$。则
$$
 \boxed{\quad
  E\prod_{i=1}^k\eta_{\kappa n_i}(x_i)
        = E\prod_{i=1}^k\sigma_{(x_i,n_i)}
                             +o(g(R)^k) .
       \quad}                                                        \tag{20}
$$
可将首时刻移至零。误差对所给范围一致，不需要先知道 $R$ 列的标度极限。$k$ 偶时，由 GKS 任取两两配对即得右侧主项至少 $c_{a,b,k,M}g(R)^k$，故为相对误差。此处要求相继时间分离，未覆盖只在空间上分离的同一时刻多点插入。

### 8.1　从热浴的二次磁衰减到上确界磁衰减

先证明
$$
                       \|U_s\sigma_x\|_\infty\le Cg(s)
                                          \qquad(s\ge1).          \tag{21}
$$
取以 $x$ 为心、半宽 $N=\lceil 2s\rceil$ 的方片 $B$，固定面外图样，$V_u$ 为只重抽 $B$ 内单站的热浴，$\nu$ 是片内条件平衡律。该有限链的型记为 $\mathcal E_B$。所有估计一致于外图样。对 $D_r$ 为同心半宽 $r\le N$ 的小片，条件熵 (1) 线性化于常数给
$$
      \|v\|_{2,\nu}^2\le\|E_{D_r}v\|_{2,\nu}^2+C r\mathcal E_B(v).
$$
具体是再给定 $B\setminus D_r$ 后使用该片的条件方差界，再取平均。取 $v=V_u\sigma_x$。如第 3 节，由铁磁性，$V_u,E_{D_r}$ 保递增，撤去递增配对一端的 $V_u$ 不减配对，外图样破坏翻号对称对此无碍。因此
$$
     \|E_{D_r}v\|_{2,\nu}^2
         \le \langle\sigma_x,E_{D_r}\sigma_x\rangle_\nu
         \le Cg(r)^2 .
$$
最后一式只用第 5 节同一全正立方壁。按 (9)–(10) 的微分积分法取 $h=1$，只须用到 $u\le s/2$ 及 $r\le N$，有 $\|V_{s/2}\sigma_x\|_{2,\nu}\le Cg(s)$。

还需 $\|V_{s/2}\|_{2\to\infty}\le C$。记 $l$ 为 $B$ 的边长，由[超压缩 (2)][ultra]
$$
    \operatorname{Ent}_\nu(F^2)\le v\mathcal E_B(F)+
                              C(l/v)^2\|F\|_{2,\nu}^2
                         \qquad(0<v\le c l).
$$
确实按该稿的方片高度取 $m$ 为 $v/C_1$ 的整数部，$v$ 有界时由每个图样概率至少 $e^{-Cl^2}$ 直接成立。令 $T_0=s/2$，对正输入取 $p(u)=2(T_0/(T_0-u))^3$。对 $\log\|V_u F\|_{p(u)}$ 求导，熵项系数为 $p'/p^2$，由
$(a^{p-1}-b^{p-1})(a-b)\ge4(p-1)(a^{p/2}-b^{p/2})^2/p^2$
可用 $v=c'(T_0-u)\le4(p-1)/p'$ 抵销能量项。余项至多
$C(p'/p^2)(l/(T_0-u))^2\le C l^2/T_0^3$。积分给出所需共同常数。由半群性质得 $\|V_s\sigma_x\|_\infty\le Cg(s)$。

最后在整面律中比较这两份热浴。对非负递增面柱 $F$，
$$
             \langle F,U_s\sigma_x\rangle\le
                        \langle F,V_s\sigma_x\rangle .
$$
右边按面外记录分解。在比 $B$ 更大的有限片内将 $U$ 暂截断，考察 $\langle U_u F,V_{s-u}\sigma_x\rangle$，导数是 $B$ 外各站的负型配对，按 (6) 非正。撤去截断即得。因 $U_s\sigma_x$ 为递增柱的二次极限，取 $F=(U_s\sigma_x-Cg(s))_+$（可用非负递增柱逼近）得上盖。整面律的翻号对称给下盖，证明 (21)。

### 8.2　将乘法放在两个长时间演化之间

记 $M_f$ 为乘以面读数 $f$。以下分别对 $P_u=U_{\kappa u}$ 和 $P_u=T^u$ 工作，后一种只取整数时间。若 $m,n\ge cR$，$1\le r\le R$ 为整数，则
$$
 \begin{split}
 \|P_m M_{\sigma_x-P_r\sigma_x} P_n\|_{2\to2}
            &\le C_c (r/R)^{1-\beta}g(R),\\
 \|P_m M_{\sigma_x} P_n\|_{2\to2}
            &\le C_c g(R).
 \end{split}                                                        \tag{22}
$$
证明使用一个乘积估计。令 $Q=P_1$，$A=P_m f,B'=P_n f'$，输入均为二次单位向量。由平衡 Markov 核，
$$
 \begin{split}
 \|(I-Q)(AB')\|_1\le&
   \|(I-Q)A\|_2\|B'\|_2+\|(I-Q)B'\|_2\|A\|_2\\
 &+2\sqrt{\langle A,(I-Q)A\rangle\langle B',(I-Q)B'\rangle}
 \le C_c/R .
 \end{split}
$$
将乘积差展开为两个一次项和一个增量乘积即可，增量平方的平衡期望等于两倍对应型。最后一步用谱演算。于是真实一步和热浴一步都可按整数望远镜，
$$
 |\langle AB',\sigma_x-P_r\sigma_x\rangle|
    \le (C_c/R)\sum_{j=0}^{r-1}\|P_j\sigma_x\|_\infty
    \le C_c(r/R)^{1-\beta}g(R).
$$
物理层用 (19) 的全正壁上盖，热浴用 (21)。这给出 (22) 第一式。取 $r=R$ 再加回平滑项即得第二式。两端取实向量足够，因核为实。

### 8.3　替换全部插入

在每个相邻时间段中间分割，将至少 $aR/3$ 的层数分给每端，取整余量仍可留在中间。两个最外端可各补 $R$，因为外测试是常数一。令 $r=\lfloor\epsilon R\rfloor$。对两种 $P$，在时序乘积中把所有 $\sigma_{x_i}$ 依次换成 $P_r\sigma_{x_i}$，由 (22) 和望远镜总误差至多
$$
                         C_{k,a}\epsilon^{1-\beta}g(R)^k .
$$
这里其它已替换的夹心算子也按 (22) 两式之和控制，因此常数不随 $\epsilon$ 增长。

固定 $\epsilon$，将每个平滑项除以 $g(R)$。两种平滑后的乘法函数均一致有界，常数可依赖 $\epsilon$，且由 (14) 它们在二次范数中相差 $o(1)$。在时序配对中都改为 $T^r\sigma_{x_i}/g(R)$，其它读数和演化只需上确界收缩，故代价 $o(1)$。

现在逐个时间段从右至左把热浴换为物理传递。每次所作用的右侧向量均由有限个物理传递、上述有界乘法及常数一得到，可在任意预定二次精度下用只读 $D_{KR}$ 的一致有界面柱逼近，$K$ 只依赖精度及各固定参数。乘法函数用 (19) 即可。若输入只读 $D_{K_1R}$，向上物理传递不超过 $bR$，则底面上 $D_{KR}$ 以外的改动对其影响至多
$$
                    C\|f\|_\infty ((K_1+b+1)/K)^\alpha
                          \quad(K\gg K_1+b+1).
$$
这是[共同实场赔率][cross2]的近远比较，把上片用半宽 $O((K_1+b+1)R)$ 的盒包住，其余底面作共同钉扎。每步传递为二次收缩，有限次逐步扩大 $K$ 即可。于是对每次替换均可用 [07 普通热浴 (1)][time]，先固定近似精度，取 $R\to\infty$ 后撤精度。全部替换的归一代价为 $o_\epsilon(1)$。送 $\epsilon\downarrow0$ 证明 (20)。

(20) 使同一真实面上的随机热浴在点态精度重现任意多层物理磁矩。时间常数取自原格。它尚未将两种不同空间格距的面边际联系起来，也没有从多点逐项的相对误差得到相近磁对相减后的剪切相对误差。

[entropy]: ../../20261211-ising-c4-07-radial-comparison/exterior/entropy.md
[ultra]: ../../20261211-ising-c4-07-radial-comparison/exterior/ultracontract.md
