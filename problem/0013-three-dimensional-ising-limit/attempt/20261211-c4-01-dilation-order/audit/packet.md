# 共同背景中的多枚薄团和活动法向选取

ising-c4-01 · Lacia。条件推导，依赖[分区留数](../rank/local.md)、[跨壳任意两腿](radial.md)、[局部指数势](../../20261211-ising-c4-09/radius.md)及各处上游。任意实际磁切线的任意正单位。全部窗为非负有界紧支密度，允许随试验改变。$K_D(u,v)=-D_uD_v\log M(D)$，$F$ 为首根倒数，$G=K_0$，$g$ 为二点平方根。对有指定排名的 $f$ 取 $\lambda_n(f)=1$，法向 $\alpha(a)=D_a M(f)/D_f M(f)$。最常用的是 $n=1$，此时由首根凸性及正齐次性有 $\alpha(a)\le F(a)$。

## 把每个团的自身作用精确移出

写
$$
     f=D+\sum_{i=1}^m A_i,\qquad a_i=\alpha(A_i),\qquad
     l_i=F(D+A_i),\qquad
     U_{ij}=\begin{cases}
             \sqrt{K_D(A_i,A_j)}, &i\ne j,\\
             0,&i=j .
            \end{cases}
$$
暂时不要求几何位置分开。只要 $F(D)<1$，就有 $\sum_i a_i>0$ 且
$$
 \boxed{\begin{aligned}
     (1-l_i)_+\sqrt{a_i}&\le\sum_j U_{ij}\sqrt{a_j},\\
     \sum_i a_i(1-l_i)_+&\le
             \langle\sqrt a,U\sqrt a\rangle,\qquad
       1-\max_i l_i\le\|U\|_{2\to2}.
 \end{aligned}}                                                    \tag{1}
$$
因此只需估计**共同背景**处的交叉项。背景可包含活动法向的大部分权。$F(D)<1$ 时首根的 $1-\alpha(D)\ge1-F(D)>0$，一般排名用[分区留数 (1)](../rank/local.md)取背景 $D$、试验 $f$ 即得外片法向总和为正。

证明首行。$l_i\ge1$ 时平凡。对 $l_i<1$，以 $B=D+A_i$ 和其余外片 $A_j$ 应用分区留数，试验方向为 $A_i$。对 $j\ne i$ 考察
$$
                 L(z)=-D_{A_j}\log M(D+z A_i).
$$
同留数稿，此为上半平面 Pick 函数，在零和一处实全纯。其正实奇点在 $[1/l_i,\infty)$，因为 $D+tA_i\le \max(1,t)(D+A_i)$ 对 $t\ge0$ 成立。零窗可直接略过。用正测度表示 $L'(x)=b+\int (s-x)^{-2}\,d\nu(s)$，$b\ge0$。负实支撑上 $(s-1)^{-2}\le s^{-2}$，正实支撑上 $(s-1)^{-2}\le (1-l_i)^{-2}s^{-2}$。于是
$$
       K_{D+A_i}(A_i,A_j)=L'(1)
                        \le(1-l_i)^{-2}L'(0)
                        =(1-l_i)^{-2}K_D(A_i,A_j).
$$
代回分区留数即得首行，乘 $\sqrt{a_i}$ 求和即得第二行。可把首行的 $l_i<1$ 换成 $L$ 的首个正极点倒数的统一上盖，例如只用分母 $M(D+tA_i)$ 的首个正根倒数。

## 把相同尺度上的许多团合并计费

固定 $0<\kappa\le1/2$、$H\ge1$，假定
$$
                 F(D)\le1-\kappa,\qquad F(f)\le H .
$$
以下 $C_{\kappa,H}$ 可依赖两参数。先给一条不涉及团数的估计。若 $u,v\le f$ 分别支在以 $x,y$ 为中心的半宽 $s/32$ 盒，$s/2\le|x-y|_\infty\le3s$，则
$$
       \sqrt{K_D(u,v)}\ \le\
                   C_{\kappa,H}
                        [g(s)\sqrt{|u|\,|v|}]^{\gamma} ,           \tag{2}
$$
这里 $|u|=\int u$，$\gamma=\gamma(\kappa,H)>0$。

确实，取 $t_+=1+\kappa/2$。由[两腿估计 (2)](radial.md#结论)，$K_{t_+ D}(u,v)\le C_{\kappa,H}$。在固定小 $\tau=\tau(H)>0$ 处有
$$
                      K_{\tau D}(u,v)
                    \le C_H g(s)\sqrt{|u|\,|v|}.
$$
按[跨壳估计 (4) 的证明](../rank/decay.md#小参数处的幂衰减)，先用正系数把背景换成 $\tau f$，再在实现切线的原格用 [09 端 (6)–(7)](../../20261211-ising-c4-09/radius.md)。两端互距在有限个与 $s$ 可比的层上。各层的核上盖于 $C g_*(s)^2 E_x E_y$，$g_*$ 为格上相同磁单位的二点根，指数势以两端的格点为标。在含两端的固定倍 $s$ 盒上 $\sum f_z E_z^2\le C_H/g_*(s)$。这一步只须在选取 $\tau$ 时留出指数加倍的余量，用[固定窗三点能量传递](../../20261211-ising-c4-09/limit.md#传到切线含质量退化的子窗)及整盒质量上盖。两端分别用 Cauchy 得 $C_H\sqrt{|u|/g_*(s)}$ 和 $C_H\sqrt{|v|/g_*(s)}$，乘回核上盖再取极限。对有界紧支密度先作共同磨光，略放宽几何常数即可。由 $K_{tD}$ 的非负 Taylor 系数在两端用 Hölder，取 $\tau^\theta t_+^{1-\theta}=1$，得 (2)，其中 $\gamma=\theta/2$。$H=1$ 可取 $\gamma=c\kappa$，必要时缩小指数，括号已有共同上盖。

下面给出几何条件。$A_i$ 支在 $Q_{r_i}(o_i)$，并假设
$$
            d_{ij}=|o_i-o_j|_\infty
                     \ge 256\max(r_i,r_j)\quad(i\ne j).
$$
倍数便于固定分格。对 $s\in2^{\mathbb Z}$ 定义
$$
 \begin{aligned}
   b_i(s)&=g(s)\!
        \sum_{\substack{j:\ d_{ij}\le4s\\ r_j\le s/128}} |A_j|,
       & \mathcal S_i&=\{s:\exists j\ne i,\ s\le d_{ij}<2s\},\\
   L_i&=\sum_{s\in\mathcal S_i} b_i(s)^{\gamma}.
 \end{aligned}
$$
则有
$$
 \boxed{\qquad
          \sum_i a_i(1-l_i)_+
                  \le C_{\kappa,H}\sum_i a_i L_i,\qquad
          \|U\|_{2\to2}\le C_{\kappa,H}\max_i L_i .
       \qquad}                                                       \tag{3}
$$
即使许多团同时活动，也只用法向加权的 $L_i$。不在该点发生相互作用的尺度不收费。

**证明。** 按 $s\le d_{ij}<2s$ 分开矩阵。对固定 $s$，只留 $\mathcal S_i$ 含 $s$ 的指标。其 $r_i<s/128$。把中心按边长 $s/128$ 的半开网格分组。同尺度下每组只与固定有限个组有非零配对。对有此配对的两组 $P,Q$，令 $u=\sum_{i\in P}A_i$、$v=\sum_{j\in Q}A_j$。两份的支撑满足 (2) 的条件。对应子矩阵即使只留该距离层，算子范数也至多为它的 Hilbert–Schmidt 范数，故至多
$$
               \sqrt{\sum_{i\in P,\ j\in Q} K_D(A_i,A_j)}
                 =\sqrt{K_D(u,v)}
                 \le C_{\kappa,H}
                           \min_{i\in P\cup Q} b_i(s)^\gamma .
$$
这里最后一步用到对于两组内任一指标，所有两组中心都在它的 $4s$ 邻域内。对非负向量 $x$，两组间配对乘积 $\|x_P\|_2\|x_Q\|_2$ 至多为两组平方和的一半。按每组的有限度数、再按尺度求和，得到
$$
                 |\langle x,Ux\rangle|
                     \le C_{\kappa,H}\sum_i x_i^2 L_i .
$$
对有号向量先取绝对值即可。以 (1) 得 (3)。把每个 $A_i$ 分别作两腿上盖后再逐项求和，会重复支付同一枚远端的质量。

## 选取仍然活动的子窗

考虑首根 $F(f)=1$ 的一列试验。若 $F(D)$ 沿子列趋一，可以直接保留 $D$。若 $F(D)\le1-\kappa$，则 $\sum a_i\ge\kappa$。由 (3)，只要
$$
                \frac{\sum_i a_i L_i}{\sum_i a_i}\longrightarrow0, \tag{4}
$$
对任意固定 $\eta>0$，满足 $l_i\le1-\eta$ 的团所占活动法向比例趋零。可从任何保持正活动法向比例的指定子族中选取 $i$，使 $F(D+A_i)\to1$。如果希望在同一子族中还要 $L_i\to0$，同时对 $L_i$ 作一次 Markov 即可。可以先读法向，再按它指定子族。$n>1$ 时同样给出 $F(D+A_i)\ge1-o(1)$，这里不识别对应排名。

例如共有 $N$ 团，中心位于固定盒且互距至少 $cN^{-1/3}$，各团质量至多 $\epsilon_N/N$，$g(1)=1$，$\epsilon_N\to0$。则 $s\in\mathcal S_i$ 时在 $4s$ 以内至多 $C N s^3$ 枚中心，故
$$
               b_i(s)\le C\epsilon_N s^{3-\beta},\qquad
                 L_i\le C_{\kappa}\epsilon_N^{\gamma}.
$$
这里 $\beta<1$ 为滑动上幂。即使团数任意快地增加，仍有 (4)。更一般，可把 $3$ 换成任意 $d>\beta$，只须相应的计数上盖在各个活动尺度成立。实际使用中也可直接对各尺度检验 (4)，无需求出中心的共同维数。

## 弥散背景和薄团的分离

再假设 $D$ 弥散，即 $\epsilon=b_*(D)=\sup_{x,t}g(t)D(Q_t(x))\to0$。对各团，存在 $t_i\in[2r_i,4r_i]$，使
$$
    h_i=(D+A_i){\bf1}_{Q_{t_i}(o_i)},\qquad
    G(h_i,D+A_i-h_i)\le C\epsilon .
$$
确实，$A_i$ 与外部 $D$ 的交叉项至多 $C |A_i|\epsilon g(r_i)\le C\epsilon$，只须按到团中心的二幂层求和。$D$ 自身按[选壁估计](../rank/local.md#选壁)对 $t_i$ 平均，每处球质量上盖可取 $\epsilon/g(s)$，故贡献至多 $C\epsilon^2$。由[两窗分离 (3)](../rank/block.md)和单调性，
$$
       F(D+A_i)\le \max\{F(h_i),F(D)\}+C\sqrt\epsilon .
$$
于是 $F(D)\le1-\kappa$ 和 (4) 蕴含上述选出的 $i$ 满足 $F(h_i)\to1$。由于几何分离，$h_i=f{\bf1}_{Q_{t_i}(o_i)}$。

将此用于[短距全排名比较](../rank/transfer.md)中 $F_Z(f)=1$、$F_W(f)\to1$ 的首根最优比列，所有法向及门槛在 $Z$ 侧读取，$g_Z,g_W$ 一致可比。对 $D$ 或 $h_i$ 的保留，自动由 $F_Z\le F_W$ 及窗单调性在 $W$ 侧也得首根趋一。若有[弥散比较 (1)](../terminal/diffuse.md)的统一严格三次间隙，则排除保留 $D$ 的一路，得到一个固定 $\kappa>0$。若各足够活跃的 $h_i$ 以团半径重标度后，$W$ 侧仍有[一层局部余量](../walk/boundary.md)的统一常数，则也排除第二路。这里足够活跃指可以选取一族满足该余量，且占活动法向的比例下极限为正。可测子窗先由二点范数逼近作任意精度的正磨光，稍收缩局部检查的半径，并按各枚固定窗选取足够细的磨光尺度。

这一结论禁止一类薄团与弥散背景混合后才达到最优值。对于已选的团仍含更细高首根单元，或者活动尺度上 $b_i(s)$ 虽小而 (4) 的幂和不小，本页没有给出全形状间隙。

## 换成局部背景条件

上段还可去掉弥散背景和三次严格序的全局要求。现假设支撑重标度进单位盒后，$D$ 在某固定半径下的所有球上满足 $Z$ 侧首根倒数至多 $1-\kappa_0$。由[单侧排除 (9)](../walk/budget.md#单侧局部余量给出首根的统一严格性)，沿最优比列必有 $F_Z(D)\le1-\kappa$，否则取 $F_Z(D)\to1$ 的子列便矛盾。也可直接给定这个背景首根间隙，不要求共同支撑。

记 $\pi_i=a_i/\sum_j a_j$，令 $\mathcal I$ 是 $\sum_{i\in\mathcal I}\pi_i$ 有固定正下界的指定团族。假设对某固定 $\rho,\eta>0$ 有
$$
     \sup_{i\in\mathcal I}\sup_x
          F_Z\big((D+A_i){\bf1}_{Q_{\rho r_i}(x)}\big)\le1-\eta .  \tag{5}
$$
这已蕴含两个分开的余量。若对每个固定 $L\ge1$ 有
$$
         \sum_{i\in\mathcal I}\pi_i
                     g_Z(r_i)D(Q_{L r_i}(o_i))\longrightarrow0,   \tag{6}
$$
则 (4) 与 (5) 排除最优比列。这里只约束指定活动族附近的背景，$D$ 在其它位置、尺度都可不弥散。

事实上可以按 (3)–(4)、(6) 同时选出 $i$，使 $F_Z(D+A_i)\to1$ 且每个固定 $L$ 都有 $g(r_i)D(Q_{L r_i}(o_i))\to0$。只须先管有限多个整数 $L$ 再对角。仍对 $[2r_i,4r_i]$ 上的切壁平均。内盒 $D$ 的质量乘 $g(r_i)$ 是小量，近对跨壁平均用整窗球质量给每个内区 $D$ 点至多 $C g(r_i)$，从而内区 $D$ 对全部外区的交叉是小量。具体可固定 $D$ 的第一点在 $Q_{4r_i}$，近对取跨壁概率上盖 $C\min(1,d/r_i)$，远对按距第一点分二幂层。对 $A_i$，外区到它的距离至少 $r_i$，只计 $D$，在 $Q_{Lr_i}$ 内用 (6)，更远部分按整窗球质量上盖至多 $C|A_i|g(Lr_i)\le C'L^{-\alpha_0}$，$\alpha_0>0$ 为滑动下幂。先取试验极限再令 $L\to\infty$。故仍有一张壁的交叉二点趋零。以两窗分离及 $F_Z(D)$ 的余量得 $F_Z(h_i)\to1$。将 $h_i$ 按 $r_i$ 重标度，支撑在固定盒，使用 (5) 和[单侧排除 (9)](../walk/budget.md#单侧局部余量给出首根的统一严格性)，即矛盾。

实际上只要存在一族按 (4) 选出的 $i$ 满足上述每个固定 $L$ 的局部背景小量，即可用同一论证。于是有下列必要条件。若 (4)、(5) 及最优比成立，则存在固定 $L<\infty$、$c>0$，对充分晚试验中的每个 $i\in\mathcal I$，
$$
      F_Z(D+A_i)>1-c
          \quad\Longrightarrow\quad
                  g_Z(r_i)D(Q_{Lr_i}(o_i))\ge c .                 \tag{7}
$$
否则按 $L\to\infty,c\downarrow0$ 选违例即可。由 (3)，(7) 的前件在 $\mathcal I$ 中只漏掉趋零的法向比例。

## 直接按两端的相对尺度求和

对每个 $s\in2^{\mathbb Z}$ 和整数 $k\ge1$，指定 $2^{-k-1}s<r_i\le 2^{-k}s$ 的团为该层的第 $k$ 组。记
$$
  \omega_k=\sup_{s,x}g(s)
       \sum_{\substack{i:\ 2^{-k-1}s<r_i\le2^{-k}s\\
                               o_i\in Q_{4s}(x)}} |A_i|,\qquad
  \Lambda=\min_{i\ne j}\frac{d_{ij}}{\max(r_i,r_j)}\ge256 .
$$
至少两团时，另有
$$
       \boxed{\quad
         \|U\|_{2\to2}
             \le C_{\kappa,H}
                 \left(\sum_{k\ge \lfloor\log_2\Lambda\rfloor-2}
                                 \omega_k^{\gamma/2}\right)^2 .
       \quad}                                                       \tag{8}
$$
$\omega_k$ 中只须计入在该 $s$ 确有距离层邻团的指标。保持 (2) 中的几何分组。再将配对两端按 $k,h$ 二次分组，子块范数至多 $C_{\kappa,H}(\omega_k\omega_h)^{\gamma/2}$。固定 $k,h$ 时，每个行指标只对应唯一的 $s$，每个列指标也只对应唯一的 $s$。不同 $s$ 的子矩阵故有互不交叠的行集和互不交叠的列集，即使 $k\ne h$ 也只须取范数的上确界。网格的两向有限度数控制每层的范数。最后按 $k,h$ 求和，两者均可从所写下限起算，得 (8)。

一个直接推论是 $\Lambda\to\infty$ 且 $\omega_k\le C 2^{-\eta k}$ 对某个固定 $\eta>0$ 成立时，$1-\max_i l_i\le C'\Lambda^{-\eta\gamma}$。由 (1)，任何活动法向占正比的子族也有此类上盖，常数再依赖该比例。这个标准允许半径表跨越任意多层。

## 沿尺度持续有质量的中心群

以下给出用三点能量核准 (8) 前提的一种情形。设有 $d>0$，对于每个至少有一枚邻团落在 $[s,2s)$ 距离层的 $i$，有
$$
                  g(t) f(Q_t(o_i))\ge d
            \qquad(t\in2^{\mathbb Z},\ r_i\le t\le s).             \tag{9}
$$
允许各团靠同一份背景支付。则只计入有邻团的 $\omega_k$ 满足
$$
                 \omega_k\le C_{d,H}\,2^{-\eta k},
                      \qquad \eta=\eta(d,H)>0.                    \tag{10}
$$

固定 $s,x,k$ 的指标群，写 $r=2^{-k}s$，$E_t=\bigcup_i Q_t(o_i)$，$r\le t\le s$。若 $y\in E_t$ 且 $t\le t_0\le s$，至少一枚 $Q_t(o_i)$ 包含 $y$，同时该盒在 $E_{t_0}\cap Q_{2t}(y)$ 中。令 $h=f{\bf1}_{E_{t_0}}$。用 (9)、滑动下幂及[三点能量](../../20261211-ising-c4-09/limit.md#反向与比值)，按二幂求和有
$$
 \begin{aligned}
     d^2\sum_{r\le t\le t_0} f(E_t)
          &\le\int\sum_{r\le t\le t_0}
                       g(t)^2 h(Q_{2t}(y))^2\,dh(y)\\
          &\le C\iiint g(\operatorname{diam}\{y,z,w\})^2\,
                                           dh(y)\,dh(z)\,dh(w)\\
          &\le C H^2 f(E_{t_0}).
 \end{aligned}
$$
第二行中每组三点仅在 $t$ 至少为其直径四分之一时出现，故用几何和。取 $K>2CH^2/d^2$ 为固定整数，因 $f(E_t)$ 随 $t$ 非减，只要 $2^{-K} t_0\ge r$ 就有 $f(E_{2^{-K}t_0})\le f(E_{t_0})/2$。迭代给 $f(E_r)\le C 2^{-\eta k} f(E_s)$。又因为 $\sum_i A_i\le f$ 且这批团均支于 $E_r$，而 $E_s\subset Q_{5s}(x)$，由整盒质量得 (10)。

同证明允许把 (9) 放宽为每个固定长度 $K_0$ 的连续二幂区间只要求每枚团至少有一层满足它，具体层可随中心改变。确实若 $y\in E_t$，选该中心在 $[t,2^{K_0}t]$ 中的厚层 $u$，只在 $2^{K_0}t\le t_0$ 时计费。则 $h(Q_{2^{K_0+1}t}(y))\ge d/g(u)\ge c d/g(t)$。三点和上盖的常数可依赖 $K_0$，只舍弃最后固定若干层，仍能固定一次衰减所需的代数。注意 (7) 只强制每个近最优团附近一次厚层，未推出 (9) 所要求的持续性。
