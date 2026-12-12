# 双无源删簇的双层表示与磁腿波动

有限零场铁磁 Ising 图 $H$ 上，给定非负站权 $\mu_i$。在一对独立无源电流的并图中，每个站按速率 $\mu_i$ 独立打 Poisson 标。每枚完整分量首次被标中时整枚删去，包含孤立站。记 $D_t$ 为时刻 $t$ 的余图，
$$
 Q_t=G_{D_t},\qquad Y_t=\mu(H\setminus D_t),\qquad
 L_t=\exp\left(\int_0^t Y_s\,ds\right) .
$$
余图二点在缺失处补零。给定已披露的完整分量、零出边和此前的标点，未揭两色仍为余图中的独立双无源。因此只须在每次有效标记时，在当前图抽取一次被标站的普通双无源分量。

本页先给三个结论。首先 $L_t$ 直接给出层间键为 $t\mu$ 的双层模型，并给出反对称磁场的完整混合律。其次，在临界三维原格，余图磁腿的均值与仅保留均值的矩阵演化相差严格的宏观量。第三，只用一枚固定盒、一次固定剂量的标记，命中分量的带权空间分布若在全网格收敛，就能选定整个磁场律。

## 由首次标记时间读取双层

两份独立原自旋写作 $\sigma,\tau$。置
$$
 Z(t)=E_{\rm spin}\exp\left(t\sum_i\mu_i\sigma_i\tau_i\right).
$$
给层间键后的期望记为 $\langle\cdot\rangle_t$。有
$$
 \boxed{\quad E L_t=Z(t),\qquad E L_t^p\le Z(pt)\quad(p\ge1).\quad}       \tag{1}
$$
并且，先以 $L_t/Z(t)$ 加权抽取余图，再于 $D_t$ 中取独立自由零场自旋 $\sigma',\tau'$，将差场在外延零。所得 $(\sigma'-\tau')/\sqrt2$ 的律恰是 $\langle\cdot\rangle_t$ 下 $(\sigma-\tau)/\sqrt2$ 的律。尤其
$$
       \langle \sigma_i\sigma_j-\sigma_i\tau_j\rangle_t
                         = Z(t)^{-1} E[L_t Q_t(i,j)].                \tag{2}
$$

确实，给每枚无源并图分量独立赋公平符号，得到的站符号场与 $\eta_i=\sigma_i\tau_i$ 同律。任意站集 $A$ 上符号乘积的期望等于每枚分量与 $A$ 有偶数个公共站的概率，按[换源](../../20261211-critical-magnetic-path/paper/reflection.tex)正是 $\langle\sigma_A\rangle_0^2$。对每枚分量 $C$，写 $a=\mu(C)$，首标时间 $T_C$ 条件独立，服从参数 $a$ 的指数律，$a=0$ 时为无穷。直接积分得
$$
 E\left[e^{p a(t-T_C)_+}\mid C\right]
       = e^{-ta}+\int_0^t a e^{-s a}e^{p a(t-s)}ds
       =\frac{e^{pta}+p e^{-ta}}{p+1}.
$$
$p=1$ 时等于 $\cosh(ta)$。对 $p\ge1$，由凸性将 $e^{-ta}$ 上盖为 $e^{pta},e^{-pta}$ 按权 $(p-1)/(2p),(p+1)/(2p)$ 的平均，得上界 $\cosh(pta)$。逐分量相乘即 (1)。

在 $L_t$ 加权后，给定原并图，每枚分量已删的概率为 $1-e^{-ta}/\cosh(ta)=\tanh(ta)$。强制已删分量为正，余下分量独立赋公平符号，正好得到受 $t\mu$ 倾斜的 $\eta$。又 $L_t$ 只依赖已揭记录，因此未揭部分仍可在 $D_t$ 上用两份自由自旋之积赋号。给定整张 $\eta$，第一层自旋的键强是 $J_{ij}(1+\eta_i\eta_j)$，故不同号区域之间没有相互作用。差场只用负号区域上的第一层自旋，该区域全在 $D_t$，其条件律与只在 $D_t$ 上取两份自由自旋完全一致。这证明混合律与 (2)。

## 两个精确漂移

写 $M=\operatorname{diag}(\mu_i)$、$K_t=M^{1/2} Q_t M^{1/2}$、$A_t=E K_t$。在任一当前图 $D$ 上，令 $C_w$ 为站 $w$ 的双无源完整分量，$Q=G_D$，写
$$
      \Delta_w(a,b)=Q(a,b)-G_{D-C_w}(a,b).
$$
当 $w$ 已删，令 $C_w=\varnothing$。一次标记的平均损失为 $E\Delta_w(a,b)=Q(a,w)Q(w,b)$，是[一访恒等式](../../20261211-critical-magnetic-path/paper/reflection.tex)。并且 $\Pr(x\in C_w)=Q(w,x)^2$。故 $K_t,Y_t$ 的条件漂移分别为 $-K_t^2,\operatorname{tr}K_t^2$。特别地
$$
 \begin{aligned}
         A_t'&=-A_t^2-V_t,\qquad V_t=E(K_t-A_t)^2\succeq0,\\
  (\log Z)''(t)&= E_t^* \operatorname{tr}K_t^2
                      +\operatorname{Var}_t^*(Y_t),                 \tag{3}
 \end{aligned}
$$
星号表示按 $L_t/Z(t)$ 加权。第二行用 $L_t'=Y_t L_t$ 于跳时以外及条件漂移。各有限图上的跳率有界，可以取期望后微分。

仅让均值按 $-A^2$ 演化会给出 $P_t=K_0(I+tK_0)^{-1}$。写 $B_t=P_t-A_t,\ F_t=I+tK_0$。由第一行直接求导，
$$
              F_t B_t F_t
            = \int_0^t F_s(V_s+B_s^2)F_s\,ds\succeq0 .               \tag{4}
$$
这里 $B_s^2$ 是矩阵乘积。该式不需要两份不同时刻的余图矩阵交换。

## 单跳的四点检验

令 $U_D(a,b,w,x)=-\kappa_{4,D}(a,b,w,x)/2\ge0$，含已删标签的项取零。本节以不带下标的 $K$ 表示 $ab,0$ 试验的完整源分量。则
$$
 \begin{aligned}
 E^{0,0}_D[\Delta_w(a,b)\mathbf1_{\{x\in C_w\}}]
    &= Q(a,b)\left[Q(w,x)^2-E_D^{ab,0} G_{D-K}(w,x)^2\right]\\
    &\ge Q(w,x)U_D(a,b,w,x).                                      \tag{5}
 \end{aligned}
$$
若 $Q(a,b)=0$ 两边均为零。其余情形，在 $x\in C_w$ 的双无源权中乘 $G_{D-C_w}(a,b)$，等价于把 $ab$ 加到第一色，且要求源根与 $C_w$ 不交。改为先揭源根，$w,x$ 在余图双无源中相通的概率就是该余图二点平方。相减给首式。用 $0\le G_{D-K}(w,x)\le Q(w,x)$，再用[源分量分离式](../higher/fusion.md)的
$$
     Q(a,b)\,[Q(w,x)- E_D^{ab,0}G_{D-K}(w,x)] = U_D(a,b,w,x)
$$
得到末步。

## 宏观均值的严格缺口

现在令 $H$ 为三维临界最近邻格上包含充分大固定倍完整自由内盒的原格子图，$V=B_R(o)$，$N=|V|$，$q=q(R)$，取 $\mu_w=\mathbf1_V(w)/(Nq)$，矩阵只写 $V$ 部分。令 $\phi=N^{-1/2}\mathbf1_V$，$X_t=\langle\phi,K_t\phi\rangle$。存在统一 $c,t_0>0$，使
$$
 \boxed{\quad
     \operatorname{Var}X_t\ge c t\quad(0\le t\le t_0),\qquad
     \langle F_t\phi,(P_t-A_t)F_t\phi\rangle
                       \ge c\min(t,t_0)^2\quad(t\ge0).
 \quad}                                                            \tag{6}
$$
其中 $\|F_t\phi\|\le 1+C t$。这些界对每个 $R$ 取自由耗尽仍成立。用到的原格输入是[全尺度平方泡](../higher/bootstrap.md)、[六面内点比较](local.md)与[有限图四阶缺口](../../20261211-critical-magnetic-path/paper/fourth.tex)。

原格行和及平方行和分别至多为 $C N q,C N q^2$。故对任何余图，$\|K_t\|\le C$、$\operatorname{tr}K_t^2\le C$；初始 $X_0\ge c_0>0$。从 (3) 得 $E(X_0-X_t)\le Ct$，且 $X_t$ 逐路径非增。取 $t_0$ 充分小，则 $t\le t_0$ 时当前图有至少一半概率满足 $X_t\ge c_0/2$。

固定任一满足此条件的余图 $D$。下以横线表示对所列站在 $V$ 中独立均匀取平均。四阶缺口用均匀站权 $f=u=N^{-1}\mathbf1_V$，已删处取零。分子中的 $\sum_z u_z(Q f)_z^2$ 至少为 $(qX_t)^2$，分母 $\sum_{z,v}u_zu_v Q(z,v)^2\le C q^2$，所以
$$
             \overline{U_D(a,b,w,x)}^{\,a,b,w,x}\ge c q^2 .
$$
在 $Q(w,x)<\delta q$ 的项上，$U_D(a,b,w,x)\le Q(a,b)Q(w,x)$ 使其对均值的贡献至多 $C\delta q^2$。取固定小 $\delta>0$，余下各项可再乘 $Q(w,x)\ge\delta q$。令
$$
       D_w=\frac1{N^2 q}\sum_{a,b\in V}\Delta_w(a,b),\qquad
       Z_w=|C_w\cap V|/N .
$$
由 (5) 得 $\overline{E[D_w Z_w]}^{\,w}\ge c q^2$。在 $w,w$ 重合源处用[二访上盖](../../20261211-critical-magnetic-path/paper/annulus.tex)，
$$
       E Z_w^2
          \le\frac{2}{N^2}\sum_{x,y\in V} Q(w,x)Q(x,y)Q(y,w)
          \le C q^3 .
$$
末步用 $Q$ 在 $V$ 上的算子范数与第 $w$ 行平方和。因此 $\overline{E D_w^2}^{\,w}\ge c q$。以标记速率求和，得到 $X_t$ 的条件平方跳量率至少为 $c$。由于好余图概率至少一半，无条件的平均平方跳量率也至少为固定正数。

对固定 $u\ge0$，记 $X_s^{(u)}=\langle F_u\phi,K_s\phi\rangle$。因 $F_u\phi\ge\phi$ 逐项成立，每次下降量至少为 $X_s$ 的下降量。逐路径累计下降量的平方至少为各次下降量的平方和，而 $E[X_0^{(u)}-X_s^{(u)}]\le C(1+u)s$。故 $0\le u\le t_0,\ 0\le s\le t_0$ 时
$$
               \operatorname{Var} X_s^{(u)}
                   \ge c s-C(1+t_0)^2s^2\ge c' s
$$
最后再缩小 $t_0$。取 $u=0$ 得 (6) 第一项。取 $u=s$，由 Cauchy 得 $\langle F_s\phi,V_s F_s\phi\rangle\ge \operatorname{Var} X_s^{(s)}$。代入 (4) 即给第二项。固定 $R$ 时仅标记有限个站，可按[完整分量耗尽](../../20261211-critical-magnetic-path/paper/reflection.tex)将这些有限图结论传到全格。

## 一次均匀标记的选择充分条件

回到临界全格。按[方差归一约定](../entropy/mismatch.md)，写 $b_R$ 为题面高斯窗的格点和标准差的倒数，$X_R(f)=b_R\sum_x f(x/R)\sigma_x$。此处 $R$ 只取正整数。取固定物理立方 $D=[-1,1]^3$，站权
$$
                 \mu_x=R^3 b_R^2\,\mathbf1_{\{x/R\in D\}}
                   \asymp \frac{\mathbf1_{\{x/R\in D\}}}{R^3 q(R)}.
$$
以此速率只标到时刻一。对每枚被标中的完整分量 $C$，记录总权 $a_C=\mu(C)$ 及归一空间位置 $\pi_C=a_C^{-1}\sum_{x\in C}\mu_x\delta_{x/R}$。考虑正测度
$$
             \mathcal M_R=\sum_{C\ {\rm hit}} a_C\,\delta_{(a_C,\pi_C)}
           \quad\text{于}\quad [0,\infty]\times\mathcal P(D).
$$
给 $\mathcal P(D)$ 及正测度空间取弱拓扑，第一坐标用单点紧化。

**充分条件。** $\mathcal M_R$ 的律紧。若它沿全部正整数有唯一极限律，则原格方差归一磁场沿全部正实宽有唯一极限律。该条件只读命中的分量及其在一枚盒内的质量位置。没有用不同格距的耦合，也不要求构造连续极限的簇间连通关系。

由 $\|\mathcal M_R\|=Y_1\le\int_0^2Y_s\,ds$ 与 (1)，任意 $p\ge1$ 有
$$
         E e^{p\|\mathcal M_R\|}\le Z(2p)\le C_p .
$$
末项由[双层临界压强](../core/bilayer.md)和全尺度泡界给出，亦见[固定盒上界 (4)](../entropy/mismatch.md)。底空间紧，故有紧性。

对连续 $f\ge0$，定义
$$
 H_f(a,\pi)=\frac1a\log\left(1+
                 \frac{\cosh(a\pi(f))-1}{1-e^{-a}}\right).
$$
在 $a=0,\infty$ 处分别取 $\pi(f)^2/2$ 和 $\pi(f)$。这是有界连续函数。零端由 Taylor 公式，无穷端可用 $\log\cosh u\in[u-\log2,u]$（$u\ge0$）及分母趋一，两端对 $\pi$ 一致。每枚分量独立地以概率 $1-e^{-a_C}$ 命中，因此
$$
 \boxed{\quad
 E e^{\langle H_f,\mathcal M_R\rangle}
     =E\prod_C\cosh\left(\sum_{x\in C}\mu_x f(x/R)\right)
     =E_{\rm spin}\exp\left(\sum_x\mu_x f(x/R)\sigma_x\tau_x\right).
 \quad}                                                             \tag{7}
$$
首式由逐簇逆推标中概率，末式用同一份双无源的独立赋号。全格公式也可按有限盒耗尽，固定 $R$ 时涉及有限站的分量划分。

若 $\mathcal M_R$ 收敛，则 (7) 左侧对每个 $f\ge0$ 收敛，由指数矩上盖可去掉截断。在 $f$ 前乘任意非负标量，右侧便给出对应双层标量的全部矩极限，因该变量关于零对称且实指数矩在任意固定区间上一致有界。对非负窗之和极化，可确定每一阶 $n$ 的正测度
$$
   R^{-3n}\sum_{x_1/R,\ldots,x_n/R\in D}
       \left[(R^3b_R)^n E_{\rm spin}\prod_{i=1}^n\sigma_{x_i}\right]^2
                   \delta_{(x_1/R,\ldots,x_n/R)}
$$
的弱极限。这里的平方来自两份独立自旋，重复站照常计数。

在任意磁场收敛子列上，格胞全矩核在 $L^2(D^n)$ 强收敛，见[密度稿](../entropy/density.md)与[全泡下的全矩核](../entropy/mismatch.md)。因此上述测度在 $D$ 内部的密度极限正是该磁切线全矩核的平方。具体地对紧支于内部的连续测试，点质量换成格胞平均的误差由测试连续模乘测度总量控制，后者已有界。所有全矩核非负，故开方唯一；由 Wick 上盖和矩确定性，全部子列在 $D^\circ$ 内有同一场律。

最后任取非零非负小窗 $g\in C_c^\infty(D^\circ)$。对任一固定正整数 $k$，由
$$
           X_R(g)=\frac{b_R}{b_{kR}}X_{kR}(g(k\cdot))
$$
两侧方差均由同一局部场律确定且为正，故 $b_R/b_{kR}$ 有极限。任何紧支测试 $f$ 可选 $k$ 使 $f(k\cdot)$ 落在 $D^\circ$ 内，代回同一等式即得全空间整数半径极限。由[题面场的紧性及连续伸缩](../../20261211-critical-magnetic-path/paper/field.tex)，Schwartz 测试和实宽也成立。事实上只需 (7) 左侧的这组平均收敛。本文未证明不同宏观宽度的这些平均相同。

## 反对称场的磁化率

记 $\mathcal D_t=E_t^* Q_t$，就是 (2) 的反对称场二点。对任一有限图与任意非负 $\mu$，有逐项比较
$$
          -\mathcal D_t'(a,b)\ge E_t^*(Q_t M Q_t)(a,b),\qquad
          0\preceq M^{1/2}\mathcal D_t M^{1/2}\preceq t^{-1}I
                             \quad(t>0).                            \tag{8}
$$
第二个比较是二次型意义的，允许 $\mu$ 在部分站为零。

为证首式，令 $U=H\setminus D_t$。按 (1) 的计算，倾斜后某个 $w$ 被删的概率恰为 $\langle\sigma_w\tau_w\rangle_t$，因为两者给定原并图后都等于相应分量的 $\tanh(t a)$。再在余图双无源权中乘 $Q_t(a,b)$，即在第一色加源 $ab$。揭出该源的完整分量 $K$，它必须未被标中。余下图为 $H-K$，剩余记录按这个图和原速率的限制取同样的倾斜律。确实，首标过程在 $K$ 上只贡献未标概率 $e^{-t\mu(K)}$，且时间积分中该分量的贡献为零，余下所有内外配分正是新图的配分。这也适用于 $a=b$ 的指定根。由 GKS，该图的竖键二点不超过原双层图相应的竖键二点。于是
$$
          E_t^*[Q_t(a,b)\mathbf1_{\{w\in U\}}]
           \le \mathcal D_t(a,b)\Pr_t^*(w\in U).
$$
对 $w$ 乘 $\mu_w$ 求和，得到 $\operatorname{Cov}_t^*(Q_t(a,b),Y_t)\le0$。微分 (2) 的右侧并用未倾斜删簇的条件漂移，即得 (8) 首式。上述揭根还给出精确表达
$$
 \mathcal D_t(a,b)=G_H(a,b)E_H^{ab,0}
            \left[e^{-t\mu(K)}\frac{Z_{H-K}(t)}{Z_H(t)}\right],       \tag{9}
$$
这里 $Z$ 均指相对双层配分比，$Z_{H-K}(t)\le Z_H(t)$ 由对竖键强度积分及 GKS。比如最近邻格上 $\mu\equiv1$ 时有 $\mathcal D_t(a,b)\le G_H(a,b)e^{-t(1+|a-b|_1)}$。

对任意非负单位向量 $v$，写 $d_t=\langle v,M^{1/2}\mathcal D_t M^{1/2}v\rangle$。利用 (8) 第一式和 Jensen，
$$
             -d_t'\ge E_t^*\|K_tv\|^2\ge d_t^2 .
$$
积分得 $d_t\le d_0/(1+t d_0)\le1/t$。二点逐项非负使任意单位向量的二次型不超过其绝对值对应的二次型，这证明第二式。此处只在非负向量上使用逐项比较。

三维临界原格双层取均匀竖键 $t$。两层的同侧及异侧二点分别作自由耗尽，差仍为逐项非负、平移不变核。则充分小 $t>0$ 满足
$$
                    \frac{c}{t}\le
      \chi_-(t):=\sum_x\mathcal D_t(0,x)\le\frac1t .                \tag{10}
$$
上界先对固定有限支撑向量取 (8) 的自由极限，再取越来越大立方的归一常向量，逐位移用 Fatou。下界取 $R$ 使 $t\chi_R\asymp1$，$\chi_R=\sum_{x\in B_R}G(0,x)$。由[双层的异层二点上界](../core/bilayer.md)与[全尺度泡界](../higher/bootstrap.md)，$\langle\sigma_0\tau_x\rangle_t\le C B_R/\chi_R\le C' q(R)$。同层二点由 GKS 至少为 $G(0,x)$。取小固定 $\theta>0$，在 $B_{\theta R}$ 内原格二点下界至少 $2 C'q(R)$，这是 $q(R)/q(\theta R)\lesssim\theta$ 和固定倍径比较的结果。故 $\chi_-(t)\gtrsim\chi_{\lfloor\theta R\rfloor}\asymp1/t$。

(9) 的指数上界只给出 $1/t$ 的长度上界。(10) 比较的是行和，未把指数衰减长度压到 $t\chi_R\asymp1$ 的 $R$。

事实上，任意两个同分布独立副本都有更强的浓缩界。令 $B=M^{1/2}(\sigma-\tau)/\sqrt2$，任取实向量 $v$。同格双层倾斜的密度正比于 $e^{-t\|B\|^2}$，于是
$$
   \left\langle e^{\langle v,B\rangle}\right\rangle_t
       \le e^{\|v\|^2/(4t)},\qquad
       M^{1/2}\mathcal D_t M^{1/2}\preceq (2t)^{-1}I .              \tag{11}
$$
确实，$B$ 在倾斜前的特征函数是单份特征函数的模平方。由高斯核的 Fourier 表示，$E_{\rm spin} e^{-t\|B-h\|^2}\le E_{\rm spin} e^{-t\|B\|^2}$ 对所有实平移 $h$ 成立。配方取 $h=v/(2t)$ 给第一式，在零点取二阶导数给第二式。故 (10) 上界亦可减半。这个证明只给二次型序，逐项导数及有源根表示另由 (8)–(9) 得到。

## 均匀层间键的逐点上界

在 (10) 的无限格上，$d(x)=\mathcal D_t(0,x)$，$\rho(n)=d(ne_1)$。对任意 $t>0$ 有
$$
          c\sum_{n\ge1,\ n\ {\rm dyadic}} n^3\rho(n)
                     \le \chi_-(t),\qquad
          0\le d(x)\le \min\left\{G(0,x),\frac{C}{t|x|_\infty^3}\right\}
                  \quad(x\ne0).                                     \tag{12}
$$
常数独立于 $t$。这里只用非负性、(10) 的上界和空间反射正性。

令 $u=e_1,e_1+e_2,e_1+e_3$ 之一，$\rho_u(l)=d(lu)$。关于 $z\cdot u=p$ 的格反射正性直接适用于差场。整数 $p$ 时固定面上两层的自旋即可分开两侧，无跨面键。轴向还可取半整数 $p$，逐条跨面键按常数与正系数的镜像自旋积展开。先取对称自由宿主再耗尽。两项 Cauchy 比较给 $\rho_u(l)^2\le\rho_u(l-1)\rho_u(l+1)$，因为相邻两个反射距离的中点可取该格面。于是 $\rho_u$ 非增且凸，所用序列皆有界非负。关于轴向中面再作 Cauchy，得 $d(v)\le\rho(|v|_\infty)$，特别 $\rho_u(l)\le\rho(l)$。

设 $x\cdot u\asymp n$，取整数 $p$ 为 $x\cdot u/2$ 附近的格层，写 $l_0=2p/|u|^2,\ l=2(x\cdot u-p)/|u|^2$，二者均为与 $n$ 同阶的整数。对 $0\le h\le n$ 的整数，由反射正性，
$$
 \begin{aligned}
 |d(x+hu)-d(x)|^2
   &\le \rho_u(l_0)
            [\rho_u(l)+\rho_u(l+2h)-2\rho_u(l+h)]\\
   &\le C(h/n)\rho(\lfloor c_1 n\rfloor)^2 .
 \end{aligned}
$$
末步将方括号上盖于 $\rho_u(l)-\rho_u(l+h)$，再用从 $\lfloor l/2\rfloor$ 出发的割线；$n$ 取充分大。

从 $n e_1$ 依次沿上述三个方向各走 $0,\ldots,\lfloor\epsilon n\rfloor$ 步，得到至少 $(\epsilon n)^3$ 个不同终点，全在最大范数 $[n,3n/2)$ 的环内，$\epsilon>0$ 取小。三步比较给
$$
       (\epsilon n)^3\rho(n)
            \le \sum_{n\le |x|_\infty<3n/2} d(x)
                   + C\epsilon^{7/2} n^3\rho(\lfloor c_1 n\rfloor).
$$
这里终点数多于 $(\epsilon n)^3$ 时可直接用均值上盖 $\rho(n)$ 后再乘 $(\epsilon n)^3$。取固定整数 $j$ 使 $2^{-j}\le c_1/2$，把末项中半径换成 $2^{-j}n$。除以 $\epsilon^3$ 后对二幂 $n$ 作有上截断求和，固定充分小 $\epsilon$ 使 $C\sqrt\epsilon\,2^{3j}<1/2$ 以吸收移位项。有限首段由逐点非负和 $\chi_-(t)$ 控制。令截断趋无穷即证 (12)。

再取 $t\chi_R\asymp1$ 的 $R$，$t$ 充分小。核在 $|x|_\infty\le c_2R$ 与原格 $G$ 可比，见 (10) 的下界证明。以 $m=\lfloor c_2 R/2\rfloor$，有 $\rho(2m)/\rho(m)\ge c$。由轴向对数凸性与 (9)，指数衰减率存在，且
$$
   t\le -\lim_{n\to\infty} n^{-1}\log\rho(n)\le C/R .
$$
本节两端仍有间隔。

指数衰减率的匹配下界见[反对称厚壳](antisymmetric.md)，那里还使用了另一端的严格幂和分歧薄簇估计。
