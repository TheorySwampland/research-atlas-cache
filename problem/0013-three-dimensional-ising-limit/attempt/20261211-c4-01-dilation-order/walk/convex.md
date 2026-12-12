# 任意外加探针的局部首根阈值

ising-01 · Lacia。候选。采用[外探针 (2)、(5)、(10)–(12)][probe]、[全空间子窗 (2)–(3)][label]及 [09 端实背景虚角 (4)][tube]。上游核验范围随引用。本页同时去掉 $h\le f$、探针共同紧支、探针在小球上首根一致趋零这三项限制，保留共同的总质量上盖。关键是只对两份固定的有效输入使用凸性，容许微小胞已有非线性响应。

## 结论

沿用[总质量稿 (1)–(2)][mass]的固定宏观场对、截顶参数和闭包。给定 $A<\infty$，共同正单位取 $g_Z(1)=1$。取任意两个非负有界紧支体窗 $f,h$，满足
$$
         F_W(f)\le1,\qquad |f|+|h|+F_Z(h)\le A,\qquad
                    \rho(h)=\sup_x F_Z(h|_{Q_1(x)}) .
$$
这里 $|h|$ 是质量，$Q_r$ 为最大范数盒。可以共同换尺度把单位盒改为任何半宽 $R>0$ 的盒，条件中的两份质量相应改乘 $g_Z(R)$。有
$$
 \boxed{\begin{aligned}
     &\limsup_{\epsilon\downarrow0}\
       \sup_{F_Z(f)\ge1-\epsilon}\big[D_hF_Z(f)-\rho(h)\big]\le0,\\
     &\limsup_{s\downarrow0}\ \sup
             \left[\frac{F_Z(f+s h)-1}{s}-\rho(h)\right]\le0 .
 \end{aligned}}                                                     \tag{1}
$$
两式的上确界均遍及上述全部场对和窗。下文还给出所有首端排名及任意磁标的版本。按[三点能量][energy]与两侧二点根的共同可比性，$F_W(h)$ 也有共同上盖。

## 一个有界区域外探针跟随原窗的情形

先证如下局部断言。设 $F_{Z_i}(f_i)\to1$，其余条件如上。记 $\alpha_i=D F_{Z_i}(f_i)$。取一列非负探针 $w_i$，质量和 $F_{Z_i}(w_i)$ 有共同上盖。假设某固定 $0<\eta<1$ 及紧盒 $K$ 满足
$$
     \rho_i(w_i)\le1-\eta,\qquad
                w_i=a_i f_i\quad\text{在 }K^c,\qquad
                      0\le a_i\le 1-\eta .
$$
则不可能沿子列有 $\alpha_i(w_i)\ge1+\eta$。平移随试验不同无妨。反设有这样的列，取 $a_i\to a$，对一列固定的 $s\downarrow0$ 置
$$
   v_{i,s}=(1-s)f_i+s w_i,\qquad
                       r_{i,s}=1-s+s a_i,\qquad r_s=1-s+s a .
$$
由首根凸性，固定 $0<s<1/2$ 时，充分大的 $i$ 满足
$$
   F_{Z_i}(v_{i,s})\ge1+\eta s/2,\qquad
      \rho_i(v_{i,s})\le1-\eta s,\qquad
                  v_{i,s}=r_{i,s} f_i\quad\text{在 }K^c .          \tag{2}
$$

### 两份有效输入

抽取场对极限 $(Z,W)$ 和 $f_i,w_i$ 的局部弱极限 $\nu,\xi$。在共同慢网格的整格 $I$ 上，把 $J_{Z_i}(t f_i|_I)$ 的质量均匀重铺到 $I$，按[外探针稿 (5)][probe]及[紧列代换 (2)–(4)][tight]记极限为 $j_f(t)$。用同一网格对 $w_i,v_{i,s}$ 记为 $j_w(t),j_s(t)$，均在 $Z$ 侧。令
$$
   \sigma=\lim_{t\uparrow1}j_f(t),\qquad
                  B=\lim_{t\uparrow1}j_w(t).
$$
只取局部测度。对所有固定紧盒 $Q$ 及充分小的固定盒 $P$ 有
$$
       F_W(\sigma|_Q)\le1,\qquad F_Z(B|_P)\le1-\eta,\qquad
                j_s(t)\le t[(1-s)\sigma+s B]\quad(0<t<1).          \tag{3}
$$

核对这里的适用条件。对每个固定大盒和有限张方向表按 $f_i+w_i$ 选[慢网格][contact]即可，因所有固定阶的费用有共同上盖。对角照顾可数多个盒及 $s$。取边界为 $\nu+\xi$ 零集的盒，网格限制按整格，(3) 的小盒上盖可用稍大开盒从外控制。第一项即[外探针稿 (5)][probe]。第二项只需把 $w_i/(1-\eta)$ 限到单位盒内部，对这一限制在单场使用[固定盒稿 (2)][silent]的正系数与半径论证。若 $\tilde j$ 表该归一后的输入，则 $F_Z(\tilde j(t))\le t$，因为 $\tilde j(t)/t$ 非减，且首根上盖为一。原窗输入对应于 $t=1-\eta$。因此 $B$ 在固定盒内有限，固定小盒可取半宽 $1/4$，其在固定大盒上的 $F_Z$ 也由有限覆盖和次可加性上盖。$j_s$ 同理在每个固定 $0<t<1$ 有定义，因为 (2) 使各个微胞都在首根前。这些输入在固定剂量的系数极限与实轴和相符，每个局部质量尾由单腿正分式及固定 $t<1$ 的几何级数上盖。

最后一项用到 $J$ 对首根以前非负源的**凸性**。在有限图，$m_b(u)=-D_b\log M(u)$ 对非负标 $b$ 有 $D^2 m_b(u)=D_b C(u)\succeq0$，由 [09 端虚角 (4)][tube]。故两端非负时沿它们的线段可用 Jensen，方向差允许混号。在每份固定微胞上，先有限图再自由耗尽、把磁标按正单位送远、再传切线，固定端点及其线段都在首根前。故
$$
          j_s(t)\le(1-s)j_f(t)+s j_w(t)
                                \le t[(1-s)\sigma+s B] .
$$
这一步没有把 $J(w_i|_I)$ 换为该胞的裸质量。

### 固定内盒替换

选一个包含 $K$ 且留有正距的固定盒 $Q=Q_R(0)$，边界为 $\nu+\xi$ 零集，并使
$$
                         \int_Q g_Z(d(x,\partial Q))\,dB(x)<\infty .
                                                                    \tag{4}
$$
确实在一段固定区间内平均 $R$，由 $\beta<1$ 和 $B$ 局部有限即得。$B\ll\xi$ 还可由每格的 $F_{Z_i}(w_i|_I)\le1-\eta$ 与单腿分式看出，$\sigma\ll\nu$ 由每个固定阶的支配给出。慢网格选完后亦可选这样的 $Q$，所需更大盒取原先对角列中的即可。记 $E_i$ 为 $f_i$ 去掉整格位于 $Q$ 的部分。

按[三点势大集][measure]分别取 $H_l\uparrow\sigma|_Q$、$B_l\uparrow B|_Q$，均是原测度的递增集合限制，与盒壁有正距，磨光后各固定 $l$ 的小球首根一致趋零。用同一正核作趋零足够慢的磨光，得 $H_{i,l},B_{i,l}$。取
$$
     x_{i,l}=H_{i,l}+E_i,\qquad y_{i,l}=B_{i,l}+a_i E_i,\qquad
                  u_{i,l,s}=(1-s)x_{i,l}+s y_{i,l} .
$$
有
$$
 \begin{aligned}
    &\limsup_i F_{W_i}(x_{i,l})\le1 &&(l\text{ 固定}),\\
    &\liminf_{l\to\infty}\liminf_i F_{Z_i}(u_{i,l,s})
                                    \ge1+\eta s/4 &&(s\text{ 固定}).
 \end{aligned}                                                       \tag{5}
$$
首行就是[外探针稿 (10)][probe]。第二行的论证如下。由[径向截断 (3)][decay]在 (2) 选一段宽度只依赖 $s,\eta$ 和共同常数的二幂壳，使限制后的首根倒数至少 $1+\eta s/4$。该段须碰 $K$，否则至多为 $r_{i,s}$。所以可以只保留一枚固定大盒 $Q_M$ 内整格，$M$ 可依赖 $s$。用 (2) 的单位球余量及[单场局部余量][boundary]，该固定盒限制的首根磁荷留数有正下界，容许依赖 $s,M$。因此对 $1/(1+\eta s/4)<t<1$，其极限磁荷形式级数发散。

原窗在 $Q$ 内的有效输入是 $j_s(t)|_Q$，在 $Q_M\setminus Q$ 内是 $j_f(r_s t)|_{Q_M\setminus Q}$。新窗在外部的输入完全相同，内部改为 $t[(1-s)H_l+s B_l]$。这是[外探针稿 (11)][probe]的固定阶传递，外窗只多一个趋于 $r_s$ 的常数倍。由 (3)，令 $l\to\infty$ 后新内输入从下趋向一份至少与原输入一样大的正测度。逐个外层齐次项从下传递，再对非负项求和，故新窗的极限级数在上述 $t$ 也发散。若违反 (5) 第二行，取一个这样的 $t$ 在相应子列上仍有共同正余量，单腿正分式和质量上盖使所有部分和有共同上盖，矛盾。这里只比较实轴求和值，没有把 (3) 的 Jensen 认作逐系数比较。

### 分出一份固定良集

固定大 $l_0$，对 $l\ge l_0$ 写
$$
            y_{i,l}=B_{i,l_0}+d_{i,l},\qquad
             d_{i,l}=B_{i,l}-B_{i,l_0}+a_i E_i .
$$
可使
$$
               \limsup_{l\to\infty}\limsup_i F_{Z_i}(d_{i,l})
                                                          \le1-\eta/2 .
                                                                    \tag{6}
$$
为此先看 $B_l-B_{l_0}$。以半宽 $1/4$ 用[小质量余窗 (2)][label]，结合 (3) 与 $|B|_Q-|B_{l_0}|\to0$，其 $F_Z$ 至多 $1-\eta+o_{l_0}(1)$，对 $l\ge l_0$ 一致。该式可先对磨光用半宽 $1/8$ 检验，局部截断受稍大球限制的同核磨光上盖。选磨光足够慢，固定 $l,l_0$ 时在 $Z_i$ 的上极限不超过此值。另一份 $a_i E_i$ 的 $F_{Z_i}$ 至多 $1-\eta$。

只须再付交叉二点平方根。固定 $l,l_0$ 时，磨光前第一份与边界有正距，外窗的整格越入 $Q$ 的深度趋零。对其中每个位置 $x$，按从 $d(x,\partial Q)/2$ 起的二幂壳和 $E_i$ 的球质量上盖，外窗二点势至多 $C g_{Z_i}(d(x,\partial Q))$，对足够细的磨光位置也如此。因而交叉二点的 $i$ 上极限至多
$$
                C\int_Q g_Z(d(x,\partial Q))\,d(B-B_{l_0})(x) .
$$
这里对固定 $l$ 用到的距离在正紧区间，故核收敛后上盖常数不依赖 $l$。由 (4) 上式趋零。按[两窗式 (1)][block]得到 (6)。

按 (5)–(6)，沿 $s\downarrow0$ 先选充分大的 $l$ 再选充分大的 $i$，有
$$
   F_{W_i}(x_{i,l})\le1+o(s),\qquad F_{Z_i}(u_{i,l,s})\ge1+\eta s/8,
                     \qquad F_{Z_i}(d_{i,l})\le1-\eta/3 .
$$
$F_{W_i}(y_{i,l})$ 有共同上盖，由 (3) 的有限覆盖、两场能量可比和逐表足够慢的磨光即可。故 $u=u_{i,l,s}$ 两侧首根倒数都趋一，总质量有共同上盖。记 $\lambda=D F_{Z_i}(u)$。由支撑泛函性质
$$
     s\,\lambda(B_{i,l_0})
           \ge F_{Z_i}(u)-(1-s)F_{W_i}(x_{i,l})-s F_{Z_i}(d_{i,l})
           \ge \eta s/4 .
$$
但固定良集的 $B_{i,l_0}$ 是[外探针稿 (1)][probe]的紧支局部小探针。先同除以 $F_{W_i}(u)$ 归一原窗，法向不变，由该稿 (2) 矛盾。局部断言得证。

## 去掉外部跟随条件

为证 (1) 首行，反设 $\alpha(h)>\rho(h)+\delta$，其中 $\alpha=D F_Z(f)$，$F_Z(f)\to1$。照[重格分离][label]的选参顺序，本次轻重按 $h$ 的质量选，条带同时控制 $\alpha(h)$ 和 $\alpha(f)$，两者总量分别至多 $A$ 和一。具体地选 $\epsilon$ 使轻格并 $S$ 上 $F_Z(h_S)\le\rho+\delta/16$，用该稿 (2)，其证明只需 $F_Z(h)$、总质量有共同上盖。重格数至多 $N=1+\lceil A/\epsilon\rceil$，取 $d=\delta/[32N(1+A)]$。先定去条带宽度 $D>2$，使 $h_S$ 与 $\rho f$ 在重格并上的交叉二点平方根至多 $d$，再定粗格边长 $L$ 使两份条带法向之和至多 $d$。

于是 $\alpha(h_S)+\rho\sum_j\alpha(f_{K_j})\le\rho+\delta/16+d$。必有重内格 $K_j$ 满足 $\alpha(h_{K_j})-\rho\alpha(f_{K_j})\ge8(1+A)d$。记它未去条带前的完整粗格为 $K$，则
$$
           w=\frac{h_{K_j}+\rho f_{K^c}}{\rho+2d}
$$
在单位盒上的首根倒数至多 $\rho/(\rho+2d)$，因单位盒至多见到一份，且在 $K^c$ 等于 $f$ 的该倍数。又 $\alpha(f)\to1$，故 $\alpha(w)\ge1+c_{A,d}$ 于充分晚的试验。平移固定 $K$，以充分小的共同 $\eta>0$ 违反局部断言。这就证明首行。若第二行失败，在加量后的窗 $f+s h$ 上用凸性取得超限斜率。其 $W$ 侧首根倒数至多 $1+O_A(s)$，两侧都趋一。归一原窗后使用首行矛盾。

[probe]: ../audit/probe.md
[label]: label.md
[tube]: ../../20261211-ising-c4-09/tube.md
[mass]: ../rank/mass.md
[energy]: ../../20261211-ising-c4-09/limit.md
[contact]: contact.md
[tight]: ../audit/tight.md
[silent]: silent.md
[measure]: charge.md
[decay]: ../rank/decay.md
[boundary]: boundary.md
[block]: ../rank/block.md

## 对所有近端排名和全部磁标

$\lambda_j=\lambda_{j,Z}(f)$ 为第 $j$ 枚正倒根，$\alpha_j(h)=D_h\log\lambda_{j,Z}(f)$。仍在 (1) 的量词下有
$$
 \boxed{\qquad
       \limsup_{\epsilon\downarrow0}\
            \sup_{\lambda_j\ge1-\epsilon}
                         [\alpha_j(h)-\rho(h)]\le0 .
        \qquad}                                                     \tag{7}
$$
与[子窗稿 (4)][label]不同，现在 $h$ 为独立方向。用[两窗表示 (5)][block]，在每张多项式近似上写
$$
    T=\begin{pmatrix}D&Q\\ Q^*&E\end{pmatrix},\qquad
    T_s=\begin{pmatrix}D&\sqrt{s}Q\\\sqrt{s} Q^*&s E\end{pmatrix},
$$
分别在第一、二块放 $f,h$。正最高谱端 $L_s=\lambda_{\max}(T_s)$ 逼近 $F_Z(f+s h)$。固定 $s>0$ 充分小，使 $L_s>s\|E\|$。Schur 补给
$$
       L_s I-D\succeq s Q(L_s I-s E)^{-1}Q^*
                      \succeq\frac{s}{L_s+s\|E\|}QQ^* .
$$
在 $D$ 的简单正特征值 $\lambda$ 及单位向量 $u$ 上，$T_s$ 中相应分枝在 $s=0$ 的导数为 $\|Q^*u\|^2/\lambda$，由相同 Schur 补对单根求导。每张固定试验和排名先送近似极限，再用 $\|E\|\to F_Z(h)$，故
$$
   \alpha_j(h)
    \le\frac{[F_Z(f+s h)-\lambda_j][F_Z(f+s h)+s F_Z(h)]}
                    {s\,\lambda_j^2}.
$$
依次送 $\epsilon\downarrow0$、$s\downarrow0$ 即得 (7)。允许不同试验的排名趋向无穷。

取 $P(v)=m_b(v)$ 或 $J_Z(v)$，$L(v)=G_Z(b,v)$ 或 $|v|$，$b$ 为任意非负有界紧支体窗。沿两色写
$$
        P(z h+w f)=\sum_{n\ {\rm odd}}\sum_{j=0}^n
                              p_{n,j}z^j w^{n-j} .
$$
有
$$
 \boxed{\qquad
       \sum_{j>(\rho(h)+\delta)n}p_{n,j}
               \le C_\delta e^{-c_\delta n}\,[L(f)+L(h)] .
         \qquad}                                                    \tag{8}
$$
直接用 (1) 代入[子窗的标签估计 (5)][label]的证明。此处两色是 $h,f$，与子窗版中的 $h,f-h$ 须区别。

对导数还可保留一个相对式。令 $d=1-t$，则 $d>0$ 充分小时，在所有 $k\ge1$ 上同时有
$$
 \boxed{\qquad
     \frac{d^k}{k!}\,\left|D_h^k P(t f)\right|
       \le \left[P(t f)+2\sqrt d\,L(h)\right]
                          \left(\rho(h)+o(1)\right)^k .
       \qquad}                                                      \tag{9}
$$
小量只依赖共同数据和 $d\downarrow0$。说明负段上的细节。对 $x,u\ge0$ 且 $x F_Z(f),u F_Z(h)<1$，有 $M_Z(x f-u h)\ne0$。事实上上述多项式的值为
$$
      \det(I-xD)\,
            \det\!\left(I+uE+u x Q^*(I-xD)^{-1}Q\right) .
$$
两矩阵皆正定。固定 $x$，第二项关于 $u$ 的根均实，故在所用开实段传极限后仍无根，取 $u=0$ 排除恒零。于是沿 $x$ 的[实移 Pick 性][shift]给
$$
           P(tf-u h)\ge -P(u h)\ge-2u\,L(h)
                     \qquad(0\le u\le \sqrt d)
$$
于 $d$ 充分小时。$J_Z$ 的实移性见[有号相位 (4)][phase]。沿 $z$ 的 $P(tf+d z h)$ 也为 Pick 函数，由 (1) 及刚证负段无零，实移表示
$$
      P(tf+d z h)=P(tf)+\int\frac{z}{1-\xi z}\,d\gamma(\xi)
$$
的正测度支在 $[-\sqrt d,\rho+\delta]$，任给固定 $\delta>0$，只要 $d$ 充分小。代入 $z=-1/\sqrt d$ 得
$$
       \|\gamma\|\le(\rho+\delta+\sqrt d)
                                [P(tf)+2\sqrt d\,L(h)] .
$$
逐次取矩即得 (9)。负段补偿不涉及 $b$ 的位置或光滑度上盖。对 $h\le f$，可从[子窗稿 (6)][label]完全去掉此项。

(1)、(7)–(9) 同时允许外加探针本身在任意小的盒上接近局部阈值，仍须在检验尺度保持规定的总质量上盖。特别是检验尺度相对于原窗质量无限小时，尚不能断言相同结论。所有推论均为候选，不含比较器 C 的最终排除。

[shift]: attenuation.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
