# 类空转移应力等于光线通量的光滑叠加

采用 08 [局域应力 (1)][op]、[楔间通量 (1)][flux]、[推进荷的图稠密性][charge]及 02 [逐枚有界剖面 (1)][ward]的候选条件。这里要从楔间通量配对得到**整个类空带算子**的公式，故先对方向作光滑平均，未假定单轴的应力光线积分在任意实时间态上直接存在。下文为纸面候选。

## 1　叠加公式

取 $2\,du\,dv-dy^2$，用 $\ell$ 表 $v$ 方向的未来零向量，以空间方位角 $\theta$ 为参数，时间分量固定为 $1/\sqrt2$。$\bar\ell$ 表 $u$ 方向，$e$ 为单位横向轴。对转移三动量 $p$ 写
$$
         a=p\cdot\bar\ell,\qquad b=p\cdot\ell,\qquad k=-p\cdot e.
$$
$H^{\theta}_g$ 是 $u=0$ 上的光向通量，$H^\theta_g(t)=U(t\bar\ell)H^\theta_g U(-t\bar\ell)$。在相应的光向动量表示，
$$
            H^\theta_g=b\,G_{g(Y+\cdot)},\qquad
           Y=i\partial_k,\qquad G_f=P(f) .
$$
$P$ 为内部横向位置的交换概率谱。这里乘在 $G$ 前的 $b$ 是**态的**光向动量。

设应力 $A$ 的转移 Fourier 窗光滑紧支在 $p^2<0$，系数张量横向无迹。则在物理能量一次图上
$$
           \boxed{\quad
             A=\int d\theta\int dt\ H^\theta_{g_\theta(t,\cdot)}(t)
             \quad} .                                              \tag{1}
$$
$g_\theta$ 为光滑 Schwartz 族，$(t,y)$ Fourier 窗紧支在 $|k|$ 的一正紧带。若转移片足够小，可只用两条短角弧。所有常数允许吸收 Fourier 规范。

确实在 $p^\perp$ 的一加一维 Lorentz 平面上，横向无迹对称张量的两维基为 $\ell_+\ell_+,\ell_-\ell_-$，两根为 $b=0$ 的两个解。且
$|\partial_\theta b|=|k|/\sqrt2=\sqrt{-p^2/2}$。
故所求张量窗是
$$
          2\pi\int d\theta\,\delta(b)\ \ell\ell\
                                     \widehat g_\theta(a,k).        \tag{2}
$$
具体沿每根将基系数乘 $|\partial_\theta b|/(2\pi)$。在 $b=0$ 上 $(\theta,a,k)$ 即参数，逆 Fourier 取窗。分片求和即可。

## 2　为什么叠加可按真应力使用

先限制在短角弧，使光线方向的左右楔各有共同的内部区域。先令 $g$ 在 $t$ 上紧支，横向 Fourier 支仍在上述正紧带。用 $\rho(v/L)$ 代替全光线上的常数一，$\rho$ 光滑紧支且在零邻域恒一。叠加后这是普通 Schwartz 应力，转移窗为 (2) 把 $2\pi\delta(b)$ 换成 $L\widehat\rho(Lb)$。它在 Schwartz 拓扑趋于 (2)。

以下给出最后断言的尾部细节。支上 $|k|\ge c$，$(a,b,k)$ 与 $p$ 的 Euclidean 范数一致可比。可先把 $|b|\ge c'$ 用光滑截断分离，各阶导数的 $L$ 幂都能由 $\widehat\rho$ 的快降吸收。余下在 $|\partial_\theta b|\ge c/\sqrt2$ 上用 $b$ 作变量。每个 $p$ 最多两个原像，按 $k$ 正负号分开，根的有限阶导数至多有 $p$ 的多项式增长，$\widehat g$ 连同导数对 $a$ 快降。在 $|b|\le c'$ 且 $|k|$ 有界时，这也给出大 $p$ 的任意快降。根的边界落在系数为零处，可插入略大的角与 $k$ 窗。遂由一维近似单位得到全部半范数收敛。证明还表明 (2) 对这样固定横向频带的 Schwartz 族连续。

取两枚有界 Hermitian 测试 $C,B$，分别在所有这些 $t,\theta$ 的左、右楔内的小菱形，再各作紧支光滑小群卷积。共同的两个小菱形可由沿中央轴远移到左右两侧取得。以 $u=t$ 面的 $(v,y)$ 为坐标，两用窗可选到 $v_C<-c_0<c_0<v_B$，且 $u_C>t>u_B$，有共同余量。记 $Z=CB\Omega$。令 $\gamma(v)$ 从零升至一，过渡带在 $(-c_0,c_0)$。对有限截断的通量，在 $\gamma$ 段应力同 $C$ 对易，在 $1-\gamma$ 段同 $B$ 对易。故
$$
 \langle C\Omega,T_{vv}(t,v,y) B\Omega\rangle
 =\gamma(v)\,\mathcal I(T_{vv}(t,v,y)\Omega,Z)
         +\langle Z,T_{vv}(t,v,y)\Omega\rangle ,
$$
其中 $\mathcal I(\xi,\eta)=\langle\xi,\eta\rangle-\langle\eta,\xi\rangle$，先在实时空光滑测试上理解。$B,C$ 已彼此对易。若窗为复则按实部虚部线性延拓。用 08 通量稿同一半阶跃真空界，乘 $\rho(v/L)$、涂 $g_\theta(t,y)$ 积分后，末项趋零，第一项趋向 (1) 右边与这两腿的配对。具体法向应力真空波带 $b^2U$，阶跃截断的 Fourier 系数在 $b>0$ 共同受 $C_N b^{-1}(1+b)^{-N}$ 控制，由一次及更多次分部即得。对常数截断该系数在 $b>0$ 逐点趋零，阶跃项逐点趋到未截断值。以 $(1+b+M^2/b)^{-1}$ 作负权，使用质量累计 $O(m)$ 和横向窗迅降，上述界平方可积，紧 $\theta,t$ 一致。$Z$ 有全部能量图。这样只对真空配对使用光面边值，对右侧用 08 楔间通量 (1)，没有交换任意非真空矩阵元与单方向长线极限。

两类测试的复张成在各自小菱形内均图稠密，用[推进荷][charge]的论证，把平移磨光取到所需的任意有限阶即可。也可在迹非零时用[迹子网][alg]的循环性在偶部作同样逼近。应力一侧用光滑窗能量图，通量一侧用 $\|H^\theta_g\psi\|\le\|g\|_\infty\|b\psi\|$，从而得算子式。最后以 $t$ 的越来越大紧窗去掉该限制，右侧由通量上界在一次图上收敛，左侧由 (2) 连续性及 02 [线性能量图 (2)][alg]收敛。短弧相加即得 (1)。

[op]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[flux]: ../../20261211-ising-c4-08-even-spectrum/ward/flux.md
[charge]: ../../20261211-ising-c4-08-even-spectrum/ward/charge.md
[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[alg]: ../../20261211-ising-c4-02-entropy/beam/algebra.md
