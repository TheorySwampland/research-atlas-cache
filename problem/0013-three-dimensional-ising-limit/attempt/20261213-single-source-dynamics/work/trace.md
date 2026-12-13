# 双迹表消失时的转动正则性

取题定三维临界 Ising 模型的实际磁切线 $X$，轴距一归一。本文用到的结果均保留原稿的候选性质及上游条件。偶扇区用 02 [双迹表][table]的记号，假定
$$
                      G_X(p,q)=0\qquad(p,q>0).                     \tag{Z}
$$
此条件伸缩不变。只讨论这一分支，假定整张表为零的强度不可换成单条切线上一个有号积分为零。结果库 `double-trace-vanishing-not-single-trace` 给出从回归平均得到此分支的一种方式。下文不对 $X$ 平均。

$\mu$ 为居中横向位置的交换算子值概率，$G_f=\mu(f)$，共同谱上的概率记作 $P$。写
$$
 Q=\Lambda^2=G_{x^2},\quad E_R=G_{\mathbf1_{|x|\ge R}}^{1/2},
 \quad D=(1+M^2)^{1/2},\quad \mathcal J=MS,\qquad
 w_j=J_\ell[M^2/(1+M^2)^{j+1}] .
$$
$M,S$ 为内部质量、静止自旋，$J_\ell$ 为迹谱嵌入，$\mathcal J$ 按正质量空间读。迹谱只有 $\rho_{\ell,X}([0,L])\le CL$ 上盖时也可以做下面的估计。

**结论。** 存在 $s>1/2$ 和有限整数 $j_0$，使每个固定 $j\ge j_0$ 有
$$
             \|(1+|\mathcal J|)^s Q w_j\|\le C_j .                 \tag{1}
$$
此外有第 1 节的严格位置尾，和第 4 节的中心窗上盖。常数均对满足 (Z) 的实际切线一致。$\mathcal J w_j=0$，但 $Q$ 与 $\mathcal J$ 没有假设对易。式 (1) 跨过半阶所需的两个因素分别来自两枚迹点的光轴系数与高质量窄带探测器。

## 1. 严格位置尾

写 $V_t=J_\ell[M^2e^{-tM^2}]$、$L_p=J_\ell[M^2/(M^2+p^2)]$。后者只在正长度外读。存在 $\eta>0$，使
$$
 \begin{aligned}
  \int_b^{2b}\|E_R V_t\|^2dt
   &\le C b^{-3/2}\min\{1,(\sqrt b/R)^{3+\eta}\},\\
  \|E_R(p\partial_p)^l L_p\|^2
   &\le C_l p^{-2-\eta}R^{-3-\eta},
           \qquad b,R,p>0,\quad l=0,1,\ldots .                    \tag{2}
 \end{aligned}
$$

确实，02 [回归迹对][pair] (5) 是平均以前的恒等式。(Z) 令右侧二元 Laplace 变换全零。由同稿 (3)，被变换的 $B_X(u,v)$ 绝对值至多 $C/\sqrt{uv}$。指数加权后用有限测度的 Laplace 唯一性，继以内点连续性，得 $A_X^\Theta(r,w)=0$ 于 $r>0,\,0<w<1$。故由 [两枚迹点][point] (1)，[纵向稿][long] (3) 中的整个内点首项为零，余项仍有其严格幂和统一常数。这一步避开了 [双迹表][table] (1) 只有小 $o$ 的限制。

在纵向稿 (2) 取 $\sigma=\sigma'=d_1=d_2=1$，$y=z=0$。以 $g\ge0$ 为支离原点、在 $1/2\le|x|\le3$ 等于一的光滑紧窗。对 $R\ge4$，截取 $\beta\in[1/4,1/2]$、$|Y|\le1$，Gaussian 权有固定正下界，且 $g((Y+x)/R)$ 盖住 $\mathbf1_{R\le|x|\le2R}$。用对角正性，得该环上热时 $[1,2]$ 积分为 $O(R^{-3-\eta})$。二幂求和，较小 $R$ 直接用谱上盖。换长度单位 $\sqrt b$，向量、横坐标阈值、时间测度分别给 $b^{-5/4},R/\sqrt b,b$，并且 (Z) 仍成立，遂得 (2) 首行。

在热时 $[b,2b]$ 上把 Euler 导数全打到 $e^{-p^2 t}$，由 Cauchy 该段向量范数至多
$$
 C_l e^{-p^2 b/2}\sqrt b\, b^{-3/4}
                  (\sqrt b/R)^{(3+\eta)/2}
 = C_l R^{-(3+\eta)/2} b^{1/2+\eta/4}e^{-p^2 b/2}.
$$
零端为正幂，无穷端在 $p>0$ 指数可和。按 $p^2 b$ 分段得 (2) 次行，与正长度定义的认同沿用纵向稿 (1) 后的下端热时截断。这里也给出正紧 $p$ 段上逐阶求导的公共上盖。完全没有传到 $p=0$。

取正紧区间 $K$，$\omega\in C_c^\infty(\mathring K)$，$\int c^l\omega(c)dc=0$，$0\le l<h$，$h\ge4$，写
$$
 v=w_\omega=\int \omega(c)L_{\sqrt c}\,dc
       =J_\ell\left[M^2\int\frac{\omega(c)}{M^2+c}dc\right].
$$
右侧是真正的 Hilbert 向量，$M^2v=-w_{c\omega}$。若 $\|\omega\|_1\le1$，由 (2) 与正长度上的预解尾，对 $u=v,M^2v$ 有
$$
      \|E_Ru\|\le C R^{-(3+\eta)/2},\qquad
      \|\mathbf1_{\Lambda>l}u\|\le C e^{-a l}\quad(R,l\ge1).      \tag{3}
$$
第二式也可直接用 02 [长度与权重][graph] (3) 的余弦截断证明。因 $\int\omega=0$，只余 $-c/(M^2+c)$ 的积分，余弦权为指数核的积分且总积分零。截到 $|t|<l/2$ 并补回积分零，误差及其变差指数小。由[正长度迹][zero] (1)，截过的波在 $\Lambda>l$ 上全零。同理 $\partial_c^k L_{\sqrt c}$ 在 $k\ge1$ 时是通常向量，任意阶正参数导数有共同的 $Q$ 图上盖，因余弦核只是指数乘多项式且积分零。

## 2. 两个横向环带估计

以 $R\ge1$ 二幂分割 $x^2$，每片为 $g_R(x)=R^2g(x/R)$，$g$ 支在固定光滑环带，$R=1$ 允许中心片。将每片用同一固定、在零邻域等于一的光滑紧 Fourier 乘子低通，记 $\widetilde g_R$，频带取充分小。写 $B_R=G_{\widetilde g_R}$。$R>1$ 时原窗和低通之差连同一阶导数为 $O_N(R^{-N})$。原窗有共同谱上的点态界
$$
      |G_{g_R}|^2\le C R^2 Q E_{c_0R}^2,\qquad
      G_{|g_R'|^2}\le C R^2 E_{c_0R}^2
$$
其中 $c_0>0$ 只依赖环带。对 (3) 两个向量将 $\Lambda$ 截到 $C_0\log(2R)$，其余用指数尾。取 $0<\delta_0<\eta/2$，即得
$$
  \|B_R v\|+\|B_R M^2 v\|\le C R^{-1/2-\delta_0}.
$$
又由 02 [内部型][mass] (1)，对实窗 $f$，
$$
 \|M G_fv\|^2
 =\Re\langle G_f M^2v,G_f v\rangle
          +\langle v,(G_{(f')^2}-G_{f'}^2)v\rangle .
$$
从而 $\|D B_R v\|\le C R^{-1/2-\delta_0}$。令 $\Pi_{A,T}$ 截取 $A\le 1+M^2<2A$ 和 $T\le 1+|\mathcal J|<2T$，$A,T\ge1$ 取二幂。于是
$$
      \|\Pi_{A,T} B_R v\|\le C (AR)^{-1/2}R^{-\delta_0}.           \tag{4}
$$

所需第二式为
$$
 \|\Pi_{A,T} B_R v\|\le C_\epsilon (ART)^\epsilon (AR)^{-1/2}
        \min\{1,(R/A)^{1/3}\}\,t_*^{-1},\qquad
          t_*=\max\{1,T/(AR)\}.                                   \tag{5}
$$
其中 $\epsilon>0$ 可任意小，$h,m$ 随之取充分大，$\|\omega\|_{C^m}\le1$。02 [横向环带][ring] (2) 的原陈述用于磁窗。下面说明取迹窗时需要变动的全部输入。

* 按 02 [迹列缩窗][window]“有限窗上的有界近似”，在 $X_t=\sigma_tX,\ 0<t<1$ 上保留中心积分。以 $a,b,k$ 为动量，$2ab=M^2+k^2$。取[对楔窗][aperture] (2) 的同一对 $F_\pm$，取 $\chi$ 在 $k=0$ 附近有平台，支在 $k^2<\min K/2$。实点换成 $-\Theta$，得 $x=-\Theta(F_\pm)\Omega=\chi(k)B_+(b)v$。差卷积 $D_n$ 杀真空，正 $b$ 时其转移仍限于 $2ab=k^2-c$，$c\in K$。取 $n=(2ART)^\nu$。迹列缩窗稿的谱截断 $n^4$、齐次 Lorentz 群磨光、平移卷积给出同样的有界算子及两阶群导数代价 $C n^C$。平移导数由 $F_\pm$ 支付。真空误差在每个预定能量图可取 $(2ART)^{-N}$，只须提高矩阶及测试半范数阶。变动的固定幂 $C$ 与 $\nu$、误差阶无关。
* [有界点稿][tally] (4) 及 [远横环带稿][feedback] (2)–(4) 所用的楔边截断，在 $R<n^4$ 时取 $\ell=c_1/n$，在 $R\ge n^4$ 时取 $\ell=R^2/n$ 并换回真环带 $g_R$。后一种的误差由低通差的任意幂支付。阶跃导数项与留下的楔内支撑类空，所用余量、卷积尾、应力锐面配对与磁窗情形相同。此步以有界局域近似作交换，故点场的阶数只改变 $n$ 的固定幂和所需矩数。窄带费用 $d_{A,R}=\min(1,\sqrt{A/R})$ 的证明只用上述转移、局域性与有界算子及其导数。两次守恒分部以后，输入波仍为横窗二阶导数所乘的 $T_{yy}$ 真空波，偏振、质量及移频差波的估计均不变。
* 远横环带稿 (3) 中的向量估计另需核对。取其移频 $P_0'\in[n,\sqrt A]$ 及 $f_+$。有 $|f_+|\le C R^2/(P_0')^2$，$|f_+'|\le CR/P_0'$。对外横坐标 $|Y|\le c_2R$ 用 (3) 与 (4) 前的乘子界，对其余用 $\check\chi(Y)$ 快降。于是 $\|\sqrt a H_{f_+}x\|\le C n^C (P_0')^{-1} R^{-1/2}$，其中 $H_f=b\int f(Y+x')\mu(dx')$。这里 $ax$ 所需的内部向量恰是 $v,M^2v$。小 $R<n^4$ 的固定 $R$ 幂吸收到 $n^C$。由此已补足该稿中用磁窗位置尾与长度矩的地方。
* 因而在 $A\ge n^8$ 可按横向环带稿 (4)–(6) 同时取两界，略去公共 $C n^C$ 和可略误差，分别为
$$
 A^{-3/4}d_{A,R}t_*^{-2},\qquad
 \frac{(AR)^{-1/2}}{P_0'}+
     A^{-1}d_{A,R}\sqrt{P_0'}\,t_*^{-2}+A^{-5/4}d_{A,R}.
$$
首界对 $A<n^8$ 也成立。令 $P_0=\max(1,(A/R)^{1/3})$，取 $P_0'=\max(n,P_0t_*^{4/3})$。若在允许范围，第二界前两项至多 $C n^C (AR)^{-1/2}P_0^{-1} t_*^{-4/3}$，末项与首界几何平均至多 $A^{-1}d_{A,R}t_*^{-1}$。若超出范围或 $A<n^8$，首界已经够用，因其对 (5) 目标的比为 $A^{1/4}P_0^{-1/2}t_*^{-1}$，至多 $C n^C$。取 $\nu$ 充分小。
* 在 $1<b<2, |k|\le\delta$ 的平台用对楔窗 (5) 剥掉外变量。回到指定切线时按迹列缩窗稿 (6) 之后的换元，取 $\omega_t(c)=e^{-2t}\omega(e^{-2t}c)$、剖面 $\widetilde g_R(e^t\,\cdot)$。前者保留消矩，后者可写成伸缩后的环带加伸缩后的低通，低通支撑预先留余量。关于 $t$ 的固定阶导数均有同样估计。乘中心平台作 Fourier 展开，系数按所需有限半范数绝对可和。由于 $M_t=e^t M,\ \mathcal J_t=e^t\mathcal J$，谱带只需常数倍放宽。由此得 (5) 的逐切线版本。

## 3. 跨过半阶

取 (5) 的 $3/4$ 次幂乘 (4) 的 $1/4$ 次幂。利用 $\min(1,(R/A)^{1/4})\le(R/A)^\kappa$，其中 $0<\kappa<\min(1/4,\delta_0/8)$，以及 $T\le AR t_*$，再将 $\epsilon$ 取充分小，得某 $\gamma>0$ 下
$$
      \|\Pi_{A,T} B_R v\|
          \le C (AR)^{-1/2-\gamma} t_*^{-2/3}.                    \tag{6}
$$
乘 $T^{s_1}$ 在三枚二幂参数上绝对可和，其中 $1/2<s_1<\min(1/2+\gamma,2/3)$。低通片的绝对和受 $C(1+x^2)$ 控制，求和还原 $x^2$，因低通核的零阶矩为一、一次二次矩为零。由 (3) 与闭性，得 (1) 对 $w_\omega$ 取 $s_1$ 的版本，代价 $C\|\omega\|_{C^m}$。

固定上述 $h,m$，令 $j\ge\max(h,4)$。以宽 $\lambda$、积分一、消去一次至 $N$ 次矩的光滑紧核逼近 $c=1$ 的点质量，再作 $j$ 次分布导数并除以 $j!$。所得 $\omega_\lambda$ 保留前 $h$ 个消矩，$\|\omega_\lambda\|_{C^m}\le C_N\lambda^{-m-j-1}$。由 (3) 后的参数导数上盖，
$$
       \|(1+Q)(w_{\omega_\lambda}-w_j)\|\le C_N\lambda^N .
$$
对 $1+|\mathcal J|\asymp T$ 取 $\lambda=c_3T^{-\alpha}$，$\alpha>0$ 充分小使 $s_1-\alpha(m+j+1)>s>1/2$，再取 $N\alpha>s$。普通范数误差先作谱投影，完全不对它求转动导数，即得 (1)。$s$ 可预先固定在 $(1/2,s_1)$。

## 4. 一次抽样的中心窗

写 $v=w_j$，$j$ 充分大，$\mathbb E_v$ 为不除以 $\|v\|^2$ 的谱积分。把 $\eta$ 与 $s-1/2$ 适当减小后，有 $\theta>0$ 使
$$
 \boxed{\begin{aligned}
  \mathbb E_v\,Q P([-d,d])&\le C_j d^{3/5+\theta},\\
  \mathbb E_v\, P([-d,d])&\le C_j d^{1/5+\theta}
                       \qquad (0<d\le1).
 \end{aligned}}                                                     \tag{7}
$$
第一行含完整 $Q$，不截去极少数远样本。证明用到 (1) 超过半阶的部分。

### 高频环上的任意固定阶

取 $g$ 为 Schwartz 函数，$\widehat g$ 支在 $c\le|k|\le C$，$L\ge1$，$g_L(x)=g(Lx)$。设 $0<r<1/2$，$\epsilon>0$。对 $j$ 充分大，记
$$
     X_L=\mathbb E_v P((1+L|x|)^{-4})+L^{-2}.
$$
有
$$
       \|(1+|\mathcal J|)^r G_{g_L}v\|
             \le C L^{r+\epsilon}\sqrt{X_L}.                       \tag{8}
$$
此式本身不需要 (Z)。常数只读 $g$ 的固定阶半范数。

先在 02 [迹列缩窗][window] (3)–(4) 中取 $v=w_\omega$。以 $A=L^2 d_0$，$d_0\ge1$ 二幂，$d_0=1$ 时截 $1+M^2<2L^2$，其余截 $A\le1+M^2<2A$，记投影 $\Pi_A$，自旋投影仍记 $\Pi_T$。对每个固定正整数 $k_0$ 和任意 $\epsilon'>0$ 有
$$
 \|\Pi_A\Pi_T G_{g_L} w_\omega\|
  \le C (2ATL)^{\epsilon'} A^{1/4}
            (A/(LT))^{k_0}+C(2ATL)^{-10},\qquad T\ge2 .           \tag{9}
$$
$h,m$ 可依赖这两个参数，$\|\omega\|_{C^m}\le1$。这里需要的是横频**避开零**的加强版，理由如下。

在有限中心窗先按迹列缩窗稿取 $x=\chi(k)B_+(b)w_\omega$。用其外横频积分 $\mathcal L$，有 $G_{g_L} w_\omega=\mathcal L H_{g_L}x$。在外带 $1<b<2, |k|\le C_0L$ 及 $\Pi_A$ 上把 $H_{g_L}x$ 换成 $D_n j(g_L)$，$n=(2ATL)^\nu$。按该稿 (3) 的分部，对 $i\le k_0$ 有
$$
 \|\mathcal J^{i}\Pi_A\mathcal L y\|
    \le C_i\sqrt L\sum_{q=0}^{i}(A/L)^{i-q}\|\Pi N^q y\| .
$$
$\Pi$ 含稍宽外带，$N$ 是反向零旋转。因 $\mathcal J$ 与 $N$ 及动量强对易，每次都只对外测试和已有系数作分部，$k/L$ 归一后各系数固定阶导数仍至多 $C A/L$，归纳不限于二次。误差先投 $\Pi_T$，不求群导数。对主项，$D_n$ 的固定 $k_0$ 阶 Lorentz 导数由同一群磨光给 $C n^{C(k_0)}$。

可在求导前将输入 $j(g_L)$ 光滑截到 $a\le C A n,\ b\le Cn^2$。纵阶跃变换在 $b\gg n$ 快降，$a$ 的高转移由 $F_\pm$ 的平坦阶吸收，和迹列缩窗稿 (4) 第三项相同。只需在输出带以普通范数删去这些尾，保留主项再求群导数。真空应力波含 $\widehat g_L(k)$，故 $|k|\asymp L$。按该稿对 $T_{vv}$ 的偏振估计，零次幅度至多 $C n^C b/L$。在固定 $a$ 的标架，$N$ 沿 $k$ 微分，$\partial_k b=k/a$。每次作用在横窗上付 $C a/L$，在纵窗上付 $C |k|/b$，二次另有 $C a/b$。指标变化每次至多把一份 $\sqrt b$ 换成 $\sqrt a$，因张量协变可直接在测试和指标上微分。光滑能量截断亦满足相同上盖。由 $2ab\ge k^2\ge c^2 L^2$，全部一次代价及二次代价的平方根均至多 $C n^C A/L$。等价地，纵变换的第 $i$ 阶导数至多 $C_i b^{-1-i}$，用 $b$ 关于旋转参数是二次式逐项展开即可。因此第 $q$ 阶幅度至多
$$
                     C n^C b L^{-1}(A/L)^q .
$$
按有限中心窗的真空质量上盖，以 $dk\,dM\,db/b$ 积分且 $M\le\sqrt{2ab}$，得范数至多 $C n^C A^{1/4}L^{-1/2}(A/L)^q$。这里不对单条切线要求质量密度。代回外积分，除以 $(T/2)^{k_0}$，取 $\nu$ 充分小，并按第 2 节末段换回指定切线，即得 (9)。取 $j\ge h$ 后用第 3 节的消矩近似，宽度取 $c_3(2ATL)^{-\alpha}$，先选 $\alpha$ 足够小，再选近似阶数。普通范数误差只乘 $\|g\|_\infty$。故 (9) 对 $v=w_j$ 成立，允许 $\epsilon'$ 略增。

另一方面，$|g_L|+L^{-1}|g_L'|\le C(1+L|x|)^{-2}$。概率乘子和第 2 节的质量型给
$$
  \|G_{g_L}v\|\le C\sqrt{X_L},\quad
  \|D G_{g_L}v\|\le C L\sqrt{X_L},\quad
  \|\Pi_A G_{g_L}v\|\le C d_0^{-1/2}\sqrt{X_L}.
$$
第二式的交叉项在平方中至多 $C\|M^2v\|\|v\|$，已用 $L^2 X_L\ge1$ 吸收。对 $T\le (A/L)(2AL)^\alpha$ 用末式乘 $T^r$ 求和，取 $\alpha>0$ 足够小使 $r(1+\alpha)<1/2,\ 3r\alpha<\epsilon$，$d_0$ 亦可和。更高 $T$ 用 (9) 取 $k_0$ 充分大，求和后至多 $C L^{-2}$。这就得到 (8)。

### 混合交换子与中心递推

由 02 [长度与权重][graph] (4) 及[内部转动][rotation] (1)，对实 Schwartz 窗 $g$ 有
$$
 \mathbb E_v P\big((x^2+Q)g'(x)-2xg(x)\big)
                   =2\Re\langle Qv,\mathcal J G_gv\rangle .        \tag{10}
$$
这里 $v$ 为两枚相邻高次迹预解式之差，$\mathcal J v=0$。两侧的型域理由与长度与权重稿 (4) 相同，$D^{-1}\mathcal J G_gv$ 可用 02 [三分之一负权][refine] (1)。先将 $x^2$ 以 $x^2\chi(x/n)$ 光滑截断，乘 $v$ 后在 $D$ 图收敛。确实在质量型中零次项用 $Qv,QM^2v$ 的长度尾，一阶导数用 $C|x|$ 支配。左侧的混合项亦可支配，$P(x)=0$。在 (10) 右侧先截质量和自旋，再利用 (1) 与 (8) 去截，故也等于将 $\mathcal J$ 的绝对值按 $s,1-s$ 分给两侧的配对。

设已有 $\mathbb E_v P([-d,d])\le C d^\beta$，$0\le\beta<1$，最初取零。则 $X_L\le C L^{-\beta}$。在 (8) 取 $r=1-s$，固定 $\epsilon<s-1/2$。对任意上述环频剖面 $g$，在 (10) 代 $g_L$ 并除以 $L$，由于 $x^2 g'(Lx),xg(Lx)/L$ 均为 $O(L^{-2})$，得到
$$
        |\mathbb E_v Q P(g'(Lx))|\le C L^{-a},
                   \qquad a=s-\epsilon+\beta/2 .                  \tag{11}
$$
下文只取 $a<1$。常数对具有共同固定阶半范数的剖面族一致。

取非负实偶 Schwartz 函数 $\phi$，Fourier 紧支且在物理区间 $[-1,1]$ 上 $\phi\ge1$，例如窄频实偶窗逆变换的平方再乘常数。令 $h(x)=2\phi(2x)-\phi(x)$，则 $\widehat h$ 在零有二阶零点。横频二幂分片可写
$$
             h(x)=\sum_{m\le C,\ m\in 2^{\mathbb Z}}
                       m^3 g_m'(mx)
$$
其中 $g_m$ 的 Fourier 支在同一固定环上，固定阶半范数一致。确实令 $\widehat {g_m'}(\xi)=m^{-2}\widehat h(m\xi)\psi(\xi)$，$\psi$ 构成环带分割，除 $i\xi$ 即可。$mL\ge1$ 用 (11)，其余片以 $O(L^{-3})$ 求和。于是 $Y(L)=\mathbb E_v QP(\phi(Lx))$ 满足
$$
                  |2Y(2L)-Y(L)|\le C L^{-a}.
$$
在 $1\le L<2$ 有界，由 $a<1$ 正向迭代得 $Y(L)\le C L^{-a}$。

由 02 [质心环带][annulus] (1) 后全偶首项的质量分带估计，$\|\mathbf1_{\Lambda\le l}v\|^2\le C_j l$，$0<l\le1$。这里只取其上盖，无须归一系数为一。具体地，$M\asymp u\le1/l$ 上，首项与余项的范数之和至多 $C\sqrt{lu}$ 乘该片输入范数，$u>1/l$ 用普通范数；将 $u$ 取二幂，按 $M^2/(1+M^2)^{j+1}$ 和 $\rho_{\ell,X}([0,u])\le Cu$ 求和即可。因此
$$
 \mathbb E_v P([-1/L,1/L])\le C(l+l^{-2}L^{-a}).
$$
取 $l=L^{-a/3}$，先验指数更新为 $(s-\epsilon+\beta/2)/3$。从零有限次迭代可以达到任意严格低于 $2(s-\epsilon)/5$ 的指数，而带 $Q$ 的指数可取任意严格低于 $6(s-\epsilon)/5$ 的正数。预先令 $1/2<s-\epsilon<2/3$，得 (7)。

## 5. 仍未闭合的地方

在结果库 `zero-spectrum-centroid-annulus-obstruction` 的反例分支上，单位距迹二点有正下盖，故对充分大但固定的 $j$，$\|w_j\|$ 有一致正下盖。只需把迹二点的质量积分截到固定正紧段，再用 $M^2/(1+M^2)^{j+1}$ 在此段的正下界。因而 (1) 与 (7) 确实约束这一支的非零向量。

这还没有给出 `zero-spectrum-centroid-annulus-obstruction` 所需的带对数损失的一次幂。且该记录中的波为紧余弦时间窗并减去局部对偶代表 $\zeta_X$，本文证明的是高次有理迹窗。即使省去这项差别，当前对 $Q$ 的处理在短长度区只用了 $O(l)$，长长度区则花掉 $l^{-2}$。另外，(6) 获得的转动阶数虽越过半阶，离一阶还有空隙。在 $T\asymp AR,\ A\asymp R$ 的联合壳上，原窄带因子恰不再省幂。仅凭本页的图估计，尚不能排除在这些壳上存在集中，更不能断言 (Z) 蕴含迹波消失。

[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[pair]: ../../20261211-ising-c4-02-entropy/beam/trace.md
[long]: ../../20261211-ising-c4-02-entropy/beam/longitudinal.md
[point]: ../../20261211-ising-c4-02-entropy/beam/point.md
[graph]: ../../20261211-ising-c4-02-entropy/front/graph.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[ring]: ../../20261211-ising-c4-02-entropy/isolate/ring.md
[window]: ../../20261211-ising-c4-02-entropy/pencil/trace.md
[feedback]: ../../20261211-ising-c4-02-entropy/pencil/feedback.md
[aperture]: ../../20261211-ising-c4-02-entropy/pencil/aperture.md
[tally]: ../../20261211-ising-c4-02-entropy/pencil/tally.md
[rotation]: ../../20261211-conformal-locality/marginal/rotation.md
[refine]: ../../20261211-ising-c4-02-entropy/pencil/refine.md
[annulus]: ../../20261211-ising-c4-02-entropy/beam/annulus.md
