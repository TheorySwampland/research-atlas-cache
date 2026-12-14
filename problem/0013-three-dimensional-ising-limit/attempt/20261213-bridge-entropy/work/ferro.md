# 同一方格两轴传递谱之间的正积分比较

## 1　直接在临界格上量

题定临界无限格，令
$$
 F(z)=\sigma_z\sigma_{z+e_1+e_3}-\sigma_{z+e_1}\sigma_{z+e_3},\qquad
 P_n=-\langle F(0)F(ne_1)\rangle,\quad Q_n=\langle F(0)F(ne_2)\rangle .
$$
两份都非负。第一份的负号是反射时方格变号。相较于 [t17z 的斜向比较][face]，始终沿坐标轴放置。不用对角点，也不使用不变平均或回归平衡。使用 t17z [轴向守恒 (3)][axis]、[定标 (1)–(2)][unit]、[方格 (3)][face]、[分离应力与反射正性][sep]、[迹判据][trace]及所引候选。最后从全体切线固定推 C 用[固定端选择](selection.md)的条件。以下为纸面候选。

设
$$
 w(t)=2t^2\cosh(\sqrt 3\log t),\qquad
 B_N=N^6\left(P_N-\int_1^\infty w(t) Q_{\lfloor Nt\rfloor}\,dt\right).
$$
写 $\mathcal K f(r)=\int_1^\infty t^2 f(rt)\,dt$，
$$
 \mathcal L=\frac{2\mathcal K}{1-3\mathcal K^2},\qquad
 \mathcal M=\frac{\mathcal K(1+4\mathcal K+3\mathcal K^2)}
                  {4(1-3\mathcal K^2)} .
$$
两者都按正级数解释。对每一条实际列 $X_N\to X$，写 $b(r)=\langle\Theta(0)\Theta(re_1)\rangle_X$，$l_F>0$ 为定标稿的常数。则
$$
 \boxed{\quad B_N\longrightarrow l_F^2\,\mathcal M b(1)\ge0,
      \qquad \text{等号恰在 } X\text{ 固定时成立}.\quad}              \tag{1}
$$
所以 $\liminf B_N\ge0$ 是真实原格上界下的一个下侧限制，而 $\limsup B_N\le0$ 即足够 C。后者也必要。取归一读数 $n^6P_n,n^6 Q_n$ 后，右边用于比较的权是固定概率 $w(t)t^{-6}\,dt$，取整引入 $o(1)$。还可以直接对**正能谱测度**比较，见第 3 节。第 4 节给出把同一不等式解释成一张真实随机面上两类 Fisher 交叉项的方法。

## 2　消去未知的径向标量

按轴向守恒稿的记号取分离轴 $e_3$，以 $q_0,q_1,q_2$ 表无迹应力二点在绕轴的三种对称型上的本征值，内积为矩阵 Frobenius 内积。取
$$
 P=-q_1/2,\qquad Q=q_2/2,\quad D=r\partial_r .
$$
$P,Q$ 分别是法切混合、纯切向的一个非对角应力分量的反射自配对。写 $\langle\Theta(x)S_{kl}(0)\rangle=-3g(r)(x_kx_l/r^2-\delta_{kl}/3)$，$S$ 为无迹应力。由 [轴向守恒 (3)][axis]，
$$
 (D+3)g=Db/6,\qquad (D+3)q_0=Dg+3q_1,\qquad
              (D+3)q_1=q_0+2q_2+2g .
$$
这些量和固定阶对数导数均为 $O(r^{-6})$。在 $\sup r^6|f(r)|<\infty$ 的空间，$\mathcal K$ 的范数为 $1/3$，恰有 $\mathcal K (D+3)f=-f$，同样 $(D+3)\mathcal K f=-f$。消去 $q_0,g$，
$$
 4\big[((D+3)^2-3)P+2(D+3)Q\big]=(1-D)b+3\mathcal K b .
$$
右边非固定时严格正，因为 $b$ 非增且处处正。施加 $\mathcal K^2$，得到
$$
 \boxed{\qquad
 (1-3\mathcal K^2)P
     =2\mathcal K Q+
       \tfrac14\mathcal K(1+4\mathcal K+3\mathcal K^2)b,
 \qquad P=\mathcal L Q+\mathcal M b .
 \qquad}                                                           \tag{2}
$$
$3\mathcal K^2$ 的范数仅为 $1/3$。把 $\mathcal K^{m}$ 写为核 $t^2(\log t)^{m-1}/(m-1)!$，立得 $\mathcal L$ 的核 $w$。在 $r^{-6}$ 上，$\mathcal L$ 与 $\mathcal M$ 分别乘一和 $1/3$。因而除了逐距离非负，对任意有限对数窗 $I$ 还有
$$
 \int_I e^{6s}(P-Q)(e^s)\,ds
          =\frac13\int_I e^{6s} b(e^s)\,ds+O(1).
$$
这是因为两个归一核的一阶对数矩都有限。由 (2) 给出的**被积量改正**适用于全部尺度，不需把端点误差分摊到长窗。

按[方格][face]与[定标][unit]，$P_n,Q_n\lesssim n^{-6}$，沿上述实际列对任意 $r>0$ 有
$$
 N^6(P_{\lfloor Nr\rfloor},Q_{\lfloor Nr\rfloor})
                 \longrightarrow l_F^2(P(r),Q(r)).
$$
可先对两端作相邻四面元平均。撤平均时，单个面元按 (3) 的外预测和配对定向，或用[任意阶差分 (1)][diff]，取 $a_r=r^{-3}$，同一面元作固定步长平移只花 $O(r^{-4})$ 的预测误差。以 $w(t)t^{-6}$ 的可积性传极限，证 (1)。

## 3　谱序与低能实测

对 $n\ge 2$ 取正测度 $\tau_P,\tau_Q$ 于 $[0,1]$，使
$$
       P_n=\int q^{n-2}\,d\tau_P(q),\qquad
       Q_n=\int q^{n-2}\,d\tau_Q(q).
$$
例如先在有限周期横截面做无限长筒，层传递除以 Perron 根后是正自伴收缩。把方格置于反射面的一侧，左右各留够一层，法切情形反射换号，两个矩阵元都是正谱矩。也可直接在无限格用过站、过键反射及平移有界性，按[层距谱 (4)](spacing.md)取正转移。

定义 $\rho_{P,N},\rho_{Q,N}$ 为 $N^6\tau_P,N^6\tau_Q$ 在 $q>0$ 按 $\lambda=-N\log q$ 的推前。沿同一实际列在 $[0,\infty)$ 模糊收敛至 $l_F^2\rho_P,l_F^2\rho_Q$，其中 $\rho_P,\rho_Q$ 的 Laplace 变换为 $P,Q$。这是上一节逐距离极限的直接后果，非整数幂用相邻整数夹逼，参数减半给一致指数控尾。同样 $\rho_b$ 记 $b$ 的正谱，由反射正性得到。三者在零点均无原子，且在 $[0,u]$ 的质量至多 $C u^6$，用参数 $1/u$ 即得。$\rho_{Q,N}$ 和 $\rho_{P,N}$ 对所有 $u>0$ 也有同一上盖。$u$ 是 $N$ 的固定小比例以上时用总质量，否则取 $n-2=\lfloor N/u\rfloor$。

在测度上以 $\mathcal K_\#\rho=\int_1^\infty t^2(\lambda\mapsto t\lambda)_*\rho\,dt$ 定义相同的正算子，后两个算子同法。对正测度积分用 Tonelli 和上面的零端控制。由 Laplace 变换唯一性有
$$
 \boxed{\qquad
     \rho_P=\mathcal L_\#\rho_Q+\mathcal M_\#\rho_b .
 \qquad}                                                           \tag{3}
$$
这给任意非负能量测试上的同向不等式。实测中对紧支连续 $\varphi$，即使 $\varphi(0)\ne0$，也可用
$$
 \int\varphi\,d\rho_{P,N}
    -\int_1^\infty w(t)\int\varphi(t\lambda)\,d\rho_{Q,N}(\lambda)\,dt
 \longrightarrow l_F^2\int\varphi\,d(\mathcal M_\#\rho_b).
$$
因为若支在 $[0,L]$，内积分绝对值至多 $C\|\varphi\|_\infty(L/t)^6$。特别，选一枚非负连续紧支 $\varphi$，仅要求在某个开正区间上严格正。若格上差额的上极限不正，即足够 C。实际上这会迫使每条实际切线在该区间上的 $\mathcal M_\#\rho_b$ 为零。长度单位可对同一实际切线作任意固定倍率更换，正能量区间因此能扫过整个 $(0,\infty)$。故 $\mathcal M_\#\rho_b=0$，再用 (1)。不需要假设每条非固定切线的迹谱均一直下达零能。

## 4　一个平面概率模型里的 Fisher 交叉项

逐有限图计算。关于 $x_3=1/2$ 反射对称的自由盒，记下层与上层的相邻面自旋为 $\sigma,\sigma'$，底面站集 $\Pi$。令 $\beta=\beta_c$，半图去掉跨面键后的零场自由期望记为 $\langle\cdot\rangle_H$。在 $\Pi$ 上取独立标准高斯先验 $\gamma$，置
$$
 Z(y)=\left\langle e^{\sqrt\beta\, y\cdot\sigma}\right\rangle_H,\quad
 p(y)=\frac{Z(y)^2}{\int Z^2\,d\gamma},\qquad d\nu=p\,d\gamma .
$$
这是原模型的一次有噪声记录。取真实原格的一对面，输出 $y=\sqrt\beta(\sigma+\sigma')+\zeta$，$\zeta$ 独立标准高斯，所得正是 $\nu$。给定记录时，两半独立同律，均只在边界加实磁场。两枚面站 $a,b$ 上，取矩阵 $A_{ab}$ 使 $u^\top A_{ab}v=u_a v_b-u_b v_a$。对任意实反对称矩阵 $A$，置
$$
   D_A(y)=\left.\frac d{dt}\log p(e^{tA}y)\right|_{t=0},\quad
   I(A,B)=E_\nu D_A D_B .
$$
一切有限阶导数都可由有限高斯指数矩支配。以 $C$ 表任意实反对称矩阵，有精确亲和度公式
$$
 \int \sqrt{p(e^C y)p(y)}\,d\gamma(y)
              = E_\Gamma\exp\{\beta\,\sigma^\top(e^C-I)\sigma'\}.
                                                                    \tag{4}
$$
确实先展开两个半图，再用高斯矩母函数，正交性消去两边的自项。取 $C=t A+s B$ 的混合导数，左边为 $-I(A,B)/4$，因正交变换保先验且 $p$ 总质量恒一。若 $A,B$ 支撑不交，右边无二阶接触项，故
$$
            I(A,B)=-4\beta^2 E_\Gamma
               [(\sigma^\top A\sigma')(\sigma^\top B\sigma')] .     \tag{5}
$$
一般情形还应加 $-2\beta E_\Gamma \sigma^\top(AB+BA)\sigma'$。对 $A=A_{0,e_1}$，$B_j(n)=A_{ne_j,ne_j+e_1}$，(5) 给
$$
    I(A,B_1(n))=4\beta^2 P_n,\qquad
    I(A,B_2(n))=-4\beta^2 Q_n\qquad(n\ge2) .                       \tag{6}
$$
这里对有限图先读其相应自配对，然后按自由耗尽取极限。无需在无限个高斯坐标上直接求密度导数。因此，沿直线移动旋转中心产生的正 Fisher 交叉项，至少支付沿垂线移动的负交叉项在所有更远尺度上的一个固定加权和，精度为 $o(N^{-6})$ 的单侧界。只要能证明反向，整条临界轨道就停止运动。

同一个式子还允许直接检查半空间的真实条件协方差。令 $\Gamma_y$ 是给定 $y$ 后单侧面自旋的协方差矩阵，则 $\nabla^2\log p(y)=2\beta\Gamma_y$。当 $AB=BA=0$ 时，对 $D_B$ 沿 $Ay$ 作一次高斯分部积分，得到
$$
              I(A,B)=-2\beta E_\nu[(Ay)^\top\Gamma_y (By)] .        \tag{7}
$$
这是与[半盒子式][bias]不同的一种单面化。所有条件协方差元都非负，只有两份被旋转的随机记录本身带符号。并且 (1) 的两轴比较中只需同一张底面和同一类局部旋转。

## 5　无源流切口的奇偶交换与精确接触项

还可以完全消去高斯记录。令 $\alpha_i$ 是同一个有限盒上一份无源随机流在穿面键 $i$ 上的重数，$\eta_i=\alpha_i\bmod 2$，$R=\{i:\eta_i=1\}$，$t=\tanh\beta$。以 $Z_H(R)=\langle\sigma_R\rangle_H$ 记半图自旋矩。于是
$
 \Pr(\alpha)\propto Z_H(R)^2\prod_i \frac{\beta^{\alpha_i}}{\alpha_i!},
 \qquad \pi(R)=\Pr(R)\propto t^{|R|}Z_H(R)^2.
$
第一式只需按切口电流固定两半的源集，第二式把每条键按奇偶求和。半盒连通，所有偶集的 $Z_H$ 均严格正。对于面内定向近邻 $ab$，置
$
 r_{ab}(R)=\frac{Z_H(R\triangle\{a,b\})}{Z_H(R)},\qquad
 W_{ab}=(\eta_a-\eta_b)r_{ab}(R).
$
由 GKS 将 $\sigma_a\sigma_b$ 分别与两组自旋相乘，得 $t\le r_{ab}\le t^{-1}$。当两端奇偶相异时，$r_{ab}$ 就是把两端占用对换后新旧概率比的平方根。

给定 $\{a,b\}$ 外全部奇偶记录，两端只能相同或只能不同。前者 $W_{ab}=0$。后者以 $p,1-p$ 表条件概率 $10,01$，$W_{ab}$ 取 $\sqrt{(1-p)/p},-\sqrt{p/(1-p)}$。因此
$
 E[W_{ab}\mid\eta_{\{a,b\}^c}]=0,\qquad
 E[W_{ab}^2\mid\eta_{\{a,b\}^c}]=1_{\eta_a\ne\eta_b}.
$
这个量是条件分布的一阶对数导数。将二元概率的平方根列向量按 $e^{\theta J/2}$ 旋转再逐项平方，$J_{12}=1=-J_{21}$、对角为零，在 $\theta=0$ 处即得该导数。相同占用的条件表保持不动。

对面内近邻上的反对称矩阵 $A=(A_{ij})$，每条无向键选一次定向，记 $W_A=\sum_{ab} A_{ab}W_{ab}$。有全矩阵恒等式
$
 \boxed{\quad I(A,B)=4\beta^2(t^{-1}-t)^2 E_\pi W_AW_B
                       +\mathcal N(A,B).\quad}                      \tag{8}
$
其中 $\mathcal N$ 仅支撑在有公端的键对上，且有与盒子大小无关的 $0<c<C$ 使
$
 c\sum_{ab}A_{ab}^2\le\mathcal N(A,A)\le C\sum_{ab}A_{ab}^2.
$
故相离键的 (6) 在**真实一份无源流**的切口上只需两组交换导数，比例因子确定。把 $P_n$ 代成 $(t^{-1}-t)^2 E_\pi[W_{0,e_1}W_{ne_1,ne_1+e_1}]$，$Q_n$ 代成 $-(t^{-1}-t)^2 E_\pi[W_{0,e_1}W_{ne_2,ne_2+e_1}]$ 时按有限盒计算后取极限。没有断言无限面的条件概率版本自动收敛。

证明 (8)。对标准高斯的归一化概率型 Hermite 基 $h_\alpha$ 展开
$
 Z(y)=\sum_\alpha z_\alpha h_\alpha(y),\qquad
 z_\alpha=e^{\beta|\Pi|/2}
       \frac{\beta^{|\alpha|/2}}{\sqrt{\alpha!}} Z_H(R(\alpha)).
$
归一化的 $z_\alpha^2$ 正是切口重数的概率。按母函数，$y_b\partial_a-y_a\partial_b$ 作用在 $h_\delta$ 时，产生
$\sqrt{\delta_a(\delta_b+1)}h_{\delta-e_a+e_b}-
 \sqrt{\delta_b(\delta_a+1)}h_{\delta+e_a-e_b}$，其中 $e_a,e_b$ 是重数坐标的单位向量。故作用在 $Z$ 后 $\alpha$ 项系数为
$z_\alpha(\alpha_b-\alpha_a)r_{ab}$，总次数奇时系数为零。求导逐项合法，因为有限盒的级数系数含阶乘衰减。Fisher 矩阵就是 $Z$ 的这类导数的 Gram 矩阵乘 $4/\|Z\|_2^2$，所以由 Parseval
$
 I(A,B)=4E\!\left[\left(\sum_i \alpha_i u_i(A)\right)
                    \left(\sum_j \alpha_j u_j(B)\right)\right],
 \qquad u_i(A)=\sum_{j\sim i}A_{ij} r_{ij}(R).
$
给定 $R$ 时各 $\alpha_i$ 独立，为按奇偶条件化的 Poisson$(\beta)$，两种均值为 $\beta t,\beta/t$，两种方差 $v_0,v_1$ 皆严格正。条件均值项恰为 (8) 第一项，条件协方差项为
$
          \mathcal N(A,B)=4E_\pi\sum_i v_{\eta_i} u_i(A)u_i(B).
$
上界由有界度和 $r_{ij}$ 的上界即得。

为证下界，固定 $i$，将 $R$ 改为奇集 $D=R\triangle\{i\}$，权 $t^{|R|}\ge t\,t^{|D|}$。于是
$
 E_\pi u_i(A)^2\ge
 t\,\frac{\sum_{D\ \mathrm{odd}} t^{|D|}
       (\sum_{j\sim i}A_{ij} Z_H(D\triangle\{j\}))^2}
            {\sum_{R\ \mathrm{even}} t^{|R|} Z_H(R)^2}
 =t E_\nu\left(\sum_{j\sim i}A_{ij}m_j(y)\right)^2 .
$
中间的商按穿面键高温展开即两半各放一次 $\sum A_{ij}\sigma_j$，最后用第 4 节的条件独立，$m_j$ 是条件均值。只在至多四个邻站上让 $y_j$ 与 $A_{ij}$ 同号且 $L\le |y_j|\le L+1$，$L$ 取足够大的固定数。无论其他记录如何，给定半盒其他自旋时每个该站的额外耦合场绝对值至多 $6\beta$，故 $|m_j|\ge1/2$ 且符号正确。该记录事件概率有一致正下界，由有界平移的独立高斯产生式即见。所得下界为 $c'\sum_{j\sim i}A_{ij}^2$，求和证毕。

这个分解也解释了一个局限。全矩阵正性在减掉整块 $\mathcal N$ 后仍然成立，但 $\mathcal N$ 本身已含体积一致的严格正底。想用未扣除的 Fisher 半正性控制相离键的微小差额，要先处理这层接触项。

## 6　尚缺的符号

由 (4) 得到全矩阵上的亲和度不超过一，但两个旋转支撑不交时只给交叉项的模被两份自项控制，接触项并不小。单独对 (7) 用铁磁正性也不行，因为 (6) 的两种移动必定给相反符号。若把 (6) 中的相关按[红蓝边 (2)][bias]改成两个配对权之差，仍要比较纵向和横向的**有号差**，对每种配对各自作正上界会再次计入热偶极。本稿没有得到 (1) 或 (3) 的反向上界。它提供的是一个已经具有确定方向、在每条非固定切线上都严格的积分比较。

[face]: ../../20261212-ising-trace-ward/face.md
[axis]: ../../20261212-ising-trace-ward/axis.md
[unit]: ../../20261212-ising-trace-ward/unit.md
[sep]: ../../20261211-conformal-locality/stress/separated.md
[trace]: ../../20261211-conformal-locality/stress/trace.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
[bias]: ../../20261212-ising-trace-ward/bias.md

