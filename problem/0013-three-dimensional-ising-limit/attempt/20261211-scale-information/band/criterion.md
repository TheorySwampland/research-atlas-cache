# 用同一长条包络的实余弦和比较原格

ising-04，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。目标是 [完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。按 [归一化量词](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)、[固定平面全律恢复 (2)](plane.md)、[窄平板累积量 (2)–(4)](packet.md)、[密度展开 (1)](edge.md) 的候选前提推导。只在一组显式可数的实 Schwartz 窗上比较单变量数字，无须先求磁二点谱或构造跨网格耦合。不需要 07 的消漂链。尚未证明原格的所需上盖。

## 窗与三种单变量读数

预先固定任意 $h>0$、非空有界开圆盘 $U\subset\mathbb R^2$。取一枚实偶、非负、原点附近严格正、支在单位圆盘内的二维紧支 Gevrey 二阶窗 $\rho$，以及 [平板窗](packet.md) 中任一固定的实偶 $\varphi$。以下使用其逆 Fourier 变换 $\check\rho,\psi=\check\varphi$。举例可取 $\rho(q)=\exp(-1/(1-4|q|^2))\mathbf1_{|q|<1/2}$，$\varphi$ 为其一维版本再作二次归一。

给定偶数 $n\ge4$，前 $n/2$ 个符号 $\sigma_i=1$，后半为 $-1$。选两两不同的 $q_i\in U\cap\mathbb Q^2$，使 $\sum_i\sigma_i q_i=0$，且所有非空真子组的同一有号和非零。选有理数 $w>0$ 充分小，使各 $B(q_i,w)$ 在 $U$ 内、两两不交，且以下各条件均有严格余量。

* 在各圆盘中独立取点，任一非空真子组按 $\sigma$ 加权的和均避开零。
* 在各圆盘中独立取点，整组的任一符号表 $\tau\ne\pm\sigma$ 的和避开零。
* 另要求每个整数向量 $m\notin\mathbb Z\sigma$、$\sum_i |m_i|\le 2n$ 都满足 $|\sum_i m_i q_i|>2n w$。

第三条可先在中心构形的有理线性超平面上去掉有限个真子空间，再取有理稠密集和充分小的 $w$。它已经保证前两条，专为处理高于 $n$ 次的分拆项保留。写 $\mathbf c=(q_1,\ldots,q_n,w)$。令 $\lambda=(1,\ldots,1)$ 或其中恰有一个一换成二，$\eta\in\{1,-1\}^n$。取三维实窗
$$
     f_{\mathbf c,\lambda,\eta,\epsilon}(x,t)
        =\check\rho(wx)\psi(\epsilon t)
                       \sum_{i=1}^n\lambda_i\eta_i\cos(q_i\cdot x+h t).
                                                                    \tag{1}
$$
对每个正实格距分母 $P$，用原格
$M_{1/P}(f)=P^{-3}\sum_z f(z/P)\sigma_z$
与自身的标准差，置
$$
    Y_P(f)=\frac{M_{1/P}(f)}
                 {\sqrt{E_\nu M_{1/P}(f)^2}},\qquad
    b_P(f)=E_\nu G\big(Y_P(f)\big).
$$
下文可**任选一项固定到底**
$$
        G(x)=|x|,\qquad
        G(x)=\mathbf1_{\{|x|\le1/2\}},\qquad
        G(x)=\cos x .
$$
$\nu$ 为临界无限体积自由态。对每枚固定非零窗，充分大 $P$ 的方差严格正。设
$$
 \begin{aligned}
     D_{n,\mathbf c}(\epsilon)=
           \limsup_{\min(P,Q)\to\infty}\ \max_{\lambda,\eta}
            \big| b_P(f_{\mathbf c,\lambda,\eta,\epsilon})
                          - b_Q(f_{\mathbf c,\lambda,\eta,\epsilon})\big|.
 \end{aligned}
$$

## 充要条件

有
$$
 \boxed{\quad
       \mathrm C\quad\Longleftrightarrow\quad
           \forall n,\mathbf c,\qquad
             \liminf_{\epsilon\downarrow0}
                         \epsilon^{1-n/2}D_{n,\mathbf c}(\epsilon)=0 .
          \quad}                                                    \tag{2}
$$
$n$ 遍历所有偶数 $n\ge4$。不同 $\mathbf c,n$ 不要求同一列 $\epsilon$。对整个有限表中实际使用的不同 $\lambda,\eta$，上式的同一列很重要。还可减弱前件，将 $D$ 换成
$$
   \widetilde D_{n,\mathbf c}(\epsilon)
        =\limsup_{\min(P,Q)\to\infty}
            \max_\lambda\left|
                  2^{-n}\sum_\eta\Big(\prod_i\eta_i\Big)
                         \big[b_P(f_{\mathbf c,\lambda,\eta,\epsilon})
                              -b_Q(f_{\mathbf c,\lambda,\eta,\epsilon})\big]
                     \right| .
                                                                    \tag{3}
$$
在候选输入下，一般上盖已有
$$
           D_{n,\mathbf c}(\epsilon)=O_{\mathbf c,n}(\epsilon),\qquad
        \widetilde D_{n,\mathbf c}(\epsilon)
                               =O_{\mathbf c,n}(\epsilon^{n/2-1}).
                                                                    \tag{4}
$$
尚缺 (3) 归一后消失。特别地，对 $n=4$ 单独证明 (2) 右边，已能推出全部实际切线的二点核相同。$G=\cos$ 时下证可只用特征函数的低频 Taylor 控制，不需要 [密度稿](edge.md) 的特征函数大频尾。

## 在一条切线上读取交替和

先固定 $\mathbf c,\lambda$。写 $u_i(q)=\rho((q-q_i)/w)$，$u_i^+(q)=u_i(q)$，$u_i^-(q)=u_i(-q)$。把 (1) 乘共同正常数，使其 Fourier 变换为
$$
     \epsilon^{-1/2}\sum_{i=1}^n\sum_{\tau=\pm1}\lambda_i\eta_i\,
                       u_i^\tau(q)\varphi((s-\tau h)/\epsilon),
$$
其中 $i$ 从 $1$ 到 $n$，每槽取两种 $\tau$。在实际切线 $Z$ 的单位下，方差为 $\sum_i\lambda_i^2 V_{Z,i,\epsilon}$，与 $\eta$ 无关，$V_{Z,i,\epsilon}$ 为仅第 $i$ 槽系数一的方差。由谱比较，收敛到严格正的
$$
             V_{Z,i}
                 =2\int u_i(q)^2 k_Z(q,h)\,\frac{dq}{(2\pi)^2}.
$$
记标准化读数为 $Y_Z(f)$。对这个没有逐频白化的版本，[平板窗 (2)](packet.md) 和 [Edgeworth 展开 (1)](edge.md) 都适用。具体地，按 [奇前缀稿](odd.md) 所许删去 $1/\sqrt{k_Z}$，再除以本层确定的标准差。它对固定窗有一致正上下界。特征函数尾证明中 [长条主项 (4)](edge.md) 的 $\widehat b$ 也只删去谱因子并乘统一有界且离零的数。于是这两个证明原样给出所需估计。

以 $N$ 表标准高斯实变量，$\mathsf H_n$ 为一维 Hermite 多项式。设
$$
 \begin{aligned}
    J_{Z,\mathbf c}
         &=\int S_Z^{(n)}((p_j,\sigma_jh)_{j=1}^n)
                             \prod_{j=1}^n u_j^{\sigma_j}(p_j)
                                       \prod_{j<n}dp_j,
                   \quad p_j\in\mathbb R^2,\quad p_n=-\sum_{j<n}p_j,\\
    c_{G,n}
         &=2(2\pi)^{n-1}\left(\int\psi(v)^n\,dv\right)
                         E[G(N)\mathsf H_n(N)] .
 \end{aligned}
$$
则
$$
 \begin{aligned}
   &2^{-n}\sum_\eta\Big(\prod_i\eta_i\Big)
                     E G(Y_Z(f_{\mathbf c,\lambda,\eta,\epsilon}))\\
   &\hspace{20pt}
       =\epsilon^{n/2-1} c_{G,n}\,
        \frac{(\prod_i\lambda_i) J_{Z,\mathbf c}}
                 {(\sum_i\lambda_i^2 V_{Z,i})^{n/2}}
                        +o(\epsilon^{n/2-1}).                      \tag{5}
 \end{aligned}
$$
常数 $c_{G,n}$ 不为零。对 $|x|$，Hermite 积分为 $2\gamma_1^{(n-2)}(0)$，其中 $\gamma_1$ 表实标准高斯密度。对阈值读数是 $-2\gamma_1(1/2)\mathsf H_{n-1}(1/2)$，非零由 Hermite 多项式首一、整系数及有理根判别。对余弦则是 $(-1)^{n/2}e^{-1/2}$。

证明 (5) 时需留意密度展开中多枚累积量的**总次数可能高于 $n$**。取展开权 $L=n/2-1$。积分 $G$ 时只需先截在半径 $C\sqrt{\log(1/\epsilon)}$，用一次更高的固定展开精度和次高斯尾，误差 $o(\epsilon^L)$。每一项展开到具体的窗标签和正负频率。交替和要求每枚标签出现奇数次。对一份乘积内第 $j$ 枚累积量，记其阶为 $r_j\ge4$。其 $r_j$ 枚实际时间频率与横向频率总和必须为零，因联合平移不变。下面逐项检查 (5) 所需的消去。

权 $l\le L$ 的乘积满足 $\sum_j(r_j/2-1)=l$，故总次数 $\sum_j r_j\le4l<2n$。对其中一枚累积量，以 $m_i$ 表该块标签 $i$ 取正频率的次数减去取负频率的次数。由横向总动量为零，$|\sum_i m_i q_i|\le r_j w$，所以第三条条件给 $m\in\mathbb Z\sigma$。该块有任一标签次数为奇数就有 $m\ne0$，进而 $r_j\ge n$。交替和保留的项至少有一枚这样的块，单这一枚已付出全权 $L$，只能是整项唯一的累积量，阶数为 $n$。它必须每个标签一次，整组符号为 $\pm\sigma$。由第一条，所有真子组的横向和非零，故按 [平板窗 (4)](packet.md) 去掉白化后的版本，在平面上读到 $S_Z^{(n)}$ 本身。两种整体符号由中心反演给同一值，$n!$ 种排列与展开中的 $1/n!$ 抵消。这证明 (5)。

## 二点单位的识别

若 (3) 版本的 (2) 右边成立，任意两条实际切线 $X,Y$ 及每个固定的 $\mathbf c,\lambda$，(5) 右端的首项系数都相同。确实，固定 $\epsilon$，沿实现这两条切线的格距列分别取极限，实窗的自身标准差收敛至各自的切线标准差。阈值处由密度没有原子，绝对值用二阶矩有界。于是 (3) 的内层上极限至少为这两层交替和的绝对差。再沿给出的 $\epsilon$ 列取极限即可。相反，(5) 的一致性、切线紧性和同一传递说明 (4)，其中第一项也可直接在每一固定窗上用 [一阶高斯近似 (1)](edge.md)。

取 $n=4$。对每条 $X$，高度为 $(h,h,-h,-h)$ 的四阶密度在 [平面判别 (1)](plane.md) 内不恒为零。若恒为零，横向解析延拓给全部横向正则构形上的零值。取低阶两窗 $f,\overline f$，$\widehat f$ 非零且紧支避开零，用 [三腿相加 (2)](merge.md) 在第一槽加 $h,h,-h$ 三枚高频窗。左边为零，但右边为 $B_{X^{[\delta]}}$ 乘严格正的二阶截面加 $o(1)$，与 [非零响应 (2)](residue.md) 矛盾。

因此可以取一个开集的中心构形，使 $S_X^{(4)}$ 非零，真子组及重复整数关系均如前排除。在其中取有理中心，$w\downarrow0$ 沿有理数。由 $J_{Z,\mathbf c}$ 的普通缩放和正则区连续性，
$$
   w^{-2(n-1)}J_{Z,\mathbf c}\longrightarrow
            c_\rho S_Z^{(n)}((\sigma_i q_i,\sigma_i h)_{i=1}^n),
 \qquad
   w^{-2}V_{Z,i}\longrightarrow c_\rho' k_Z(q_i,h)                 \tag{6}
$$
其中两常数皆正，第一常数可依 $n$。比较 (5) 的系数再用 (6)，对同一构形，把全一 $\lambda$ 的等式与逐个改一项为二的等式相比，得到
$$
           \frac{k_X(q_i,h)}{\sum_j k_X(q_j,h)}
                =\frac{k_Y(q_i,h)}{\sum_j k_Y(q_j,h)}
                                    \qquad(i=1,\ldots,4).
$$
因为相应的 $S_X^{(4)}$ 与 $S_Y^{(4)}$ 都非零，且修改分量只给分母中的和增加三倍该项。由稠密性，同一结论在上述整个开集成立。前两枚 $q_i$ 可在各自小邻域独立变化，故 $k_X(q,h)/k_Y(q,h)$ 在一个非空圆盘为同一常数。由旋转和实解析性，它在全部非零三维动量上为同一常数。两切线按同一探针方差一归一，故 $k_X=k_Y$。

## 返回完整 C

对每个偶数 $n\ge4$ 取 $\lambda$ 全一，(5)–(6) 的分母两层相同，给出高度 $\pm h$ 上的磁矩密度相同。先在上述有理中心，继而在整个 [平面构形 (1)](plane.md) 内由连续性得到。按该稿 (2)，$X,Y$ 同律。这里比较的是全体实际切线，也可用该稿末节的同时换单位法省去半平面插值。按 [题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，固定探针方差一的归一化给全部正实格距的非零弱极限、全部混合矩收敛，任何确定正归一化下的非零弱切线只差正常数。反向若 C 成立，全部归一切线同律，固定 $\epsilon$ 时的 $D$ 就已经为零。没有要求纯幂归一化。

## 平稳耦合版本

若仍用 [原格积分亏损 (1)](mesh.md) 的格胞偏移与同时平移不变耦合，取
$$
   E_\epsilon=\{(q,s):q\in U,\ |s-h|<\epsilon\}
        \ \cup\ \{(q,s):q\in-U,\ |s+h|<\epsilon\}.
$$
取包含这些窗的正紧频环。若两条实际切线 $X,Y$ 不同，则在这个**预先固定**的双开片上有某个偶数 $n\ge4$ 及 $c>0$ 使
$$
               l(X,Y;E_\epsilon)\ge c\epsilon^{n-1}
                                  \qquad(\epsilon\ \text{充分小}).
                                                                    \tag{7}
$$
可用 [单窗 (5)](packet.md) 在 $U$ 中选一枚实际白化窗使第 $n$ 阶系数不同。对该标量读数，任一耦合的均方根差至少 $c\epsilon^{n/2-1}$，因累积量可由有限矩计算，各阶矩有统一上盖。该窗的白化频率权上确界为 $C/\sqrt\epsilon$。故任一平稳耦合的积分亏损至少是上述平方差乘 $c\epsilon$，得到 (7)。此式也可直接由 [平面判别](plane.md) 和 [共振积分](plate.md#共振带心的下界) 证明。若 $k_X\ne k_Y$，可以用 $n=4$。实际切线对白场同样有 $n=4$ 的下界，因为上节已证这种高度的原四阶密度不恒为零。

因此 [原格稿 (4)](mesh.md) 的固定球壳可以换成此固定双开片。此处多得的是首个非零截面阶 $n$ 的确切识别幂 $n-1$，无需另外计入法向消失阶。尚无 $\epsilon^{n-1}$ 以上的一致跨格距估计。
