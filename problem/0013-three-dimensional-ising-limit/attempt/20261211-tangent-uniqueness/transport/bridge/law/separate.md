# 间隔张量积上的内部质量下界

Lacia，t16v，2026-12-12。使用 07 [互斥支撑的等距乘积 (1)](../../../../20261211-ising-c4-07-radial-comparison/chart/factor.md)、02 [质量型 (1)–(2)](../../../../20261211-ising-c4-02-entropy/review/internal.md)、08 [剖面谱](../../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)及所列候选前提。本页在每一枚实际切线上进行，不假设伸缩不变，也不要求算子真空腿属于法向生成元的算子域。

## 结论

记 $P_I$ 为总位置测度 $\rho(dy)=b\mu(dy-Y)$ 全支撑在横集 $I$ 上的谱投影，真空包含在内。$I,J$ 为任意两份正距分离的闭集，允许穿插。取 07 的等距映射
$$
       V:P_I\mathcal H\otimes P_J\mathcal H\longrightarrow\mathcal H,
             \qquad V(C\Omega\otimes D\Omega)=CD\Omega .
$$
其中 $C$ 为右楔中支撑在 $I$ 的固定子代数元，$D$ 为对楔中支撑在 $J$ 的固定子代数元，二者有界。此处固定子代数指它们与各自支撑外的全部剖面酉对易。记 $a,b$ 为法向、纵向正动量，$Y=i\partial_k,\ k=-i\partial_Y$，$2ab=M^2+k^2$。则对任意张量向量 $\eta$，包括纠缠向量，有扩展二次型下界
$$
      \boxed{\qquad
             \|\sqrt a\, V\eta\|^2
                 \ \ge\ \|\sqrt{a_1+a_2}\,\eta\|^2 .
       \qquad}                                                     \tag{1}
$$
右侧的 $a_j$ 是原 Hilbert 空间两份法向正动量，在整个张量积上取图。未要求它们保持 $P_I,P_J$ 的像。

若两个输入都去掉真空，在 $B=b_1+b_2$ 下置
$$
     K=\frac{b_2 k_1-b_1 k_2}{\sqrt{b_1 b_2}},\qquad
     R=\frac{\sqrt{b_1 b_2}}{B}(Y_1-Y_2).
$$
则
$$
   \boxed{\begin{aligned}
      \|M V\eta\|^2
       &\ge \|\sqrt{B/b_1}\, M_1\eta\|^2
              +\|\sqrt{B/b_2}\, M_2\eta\|^2+\|K\eta\|^2,\\
      \|\Lambda V\eta\|^2
       &= \|\sqrt{b_1/B}\,\Lambda_1\eta\|^2
              +\|\sqrt{b_2/B}\,\Lambda_2\eta\|^2+\|R\eta\|^2 .
   \end{aligned}}                                                    \tag{2}
$$
从而对有两份有限图的这种波，
$$
     \boxed{\qquad
             \|M V\eta\|\,\|\Lambda V\eta\|
                           \ \ge\ \tfrac12 \|V\eta\|^2 .
       \qquad}                                                      \tag{3}
$$
各项的常数与两支撑的具体间距无关。不需要总乘积空间是全空间，也不需要已知的两端点空间在真实法向平移下封闭。

## 平台上的独立纵移不耗法向型

取 $0\le g\le1$，在 $I$ 邻域恒零，在 $J$ 邻域恒一，光滑有界且一二阶导数有界。$V$ 交织全部位置剖面酉与两输入的张量作用，故
$$
          e^{-it H_g}V\eta=V(1\otimes e^{-itb_2})\eta,
        \qquad H_g=b\mu(g(Y+\cdot)).
$$
并且 $V\eta$ 的位置测度支在 $I\cup J$。对于 $v=V\eta\in\operatorname{Dom}\sqrt a$，
$$
          \|\sqrt a\,e^{-it H_g}v\|=\|\sqrt a\,v\|
                          \quad(t\in\mathbb R).                  \tag{4}
$$
事实上先在总 $b$ 正紧带工作，02 的内部质量型和外横梯度合起来给
$$
       \left|\,\|\sqrt a\, e^{-itH_g}v\|-\|\sqrt a\,v\|\,\right|
          \le |t|\,\|\sqrt{H_{(g')^2}/2}\,v\| .
$$
可在 $2ab=M^2+k^2$ 中将内部梯度方差与外部梯度均值平方相加，再用酉共轭的二次式对所有实参数非负得到这条估计。平台上右端为零，故可放开 $b$，真空部分单独去掉。正距只用来给出一个光滑平台，(4) 不花平台斜率常数。

## 纵移无穷远的联合谱

令 $U_\delta=e^{-i\delta a}$，$\delta\ge0$。取两份初等输入
$\eta=C\Omega\otimes D\Omega,\ \xi=C'\Omega\otimes D'\Omega$，依次采用右楔、对楔有界代表。记 $D_t=e^{-itb}D e^{itb}$，$D'_t$ 同样定义。$t\ge0$ 时二者在对楔，$C_\delta=U_\delta C U_\delta^*$ 则在右楔。以 $\eta_t=(1\otimes e^{-itb_2})\eta$ 等记号，有
$$
 \begin{aligned}
   \langle V\xi_t,U_\delta V\eta_t\rangle
      &=\langle\Omega,C'^* C_\delta\,D_t'^*
                                      (U_\delta D_t U_\delta^*)\Omega\rangle\\
      &\longrightarrow
        \langle C'\Omega,U_\delta C\Omega\rangle
        \langle D'\Omega,U_\delta D\Omega\rangle .
 \end{aligned}                                                       \tag{5}
$$
第一行仅把 $D_t'^*$ 越过两枚右楔元。末两因子作用在真空上是
$e^{-itb}D'^* (U_\delta D U_\delta^*)\Omega$，其中 $a,b$ 强交换。$e^{-itb}$ 弱趋真空投影，由去真空后 $db/b$ 的谱表示即得。无需 $U_\delta D U_\delta^*$ 仍在原对楔。

扩至有限和，再按等距性及共同酉界从稠密子空间延至任意 $\xi,\eta$。负 $\delta$ 通过共轭换序得到。因此 $V\eta_t$ 的 $a$ 谱测度弱收敛到 $\eta$ 的 $a_1+a_2$ 谱测度。先取任意有界连续非负截断 $s\wedge L$，再送 $L\to\infty$，由 (4) 左端的一阶矩恒定即得 (1)。此处只用一阶矩下半连续，不交换小 $\delta$ 导数和大 $t$ 极限。

## 相对横向坐标

先在总 $B$ 正紧带取 $\eta$，并假定 $\|\sqrt a\,V\eta\|<\infty$。由 (1) 及 $b_j\le B$，两端均有一阶横动量图。这里
$$
           \|k V\eta\|=\|(k_1+k_2)\eta\| .                         \tag{6}
$$
要点是共同横移虽改变支撑，固定一对略大的正距闭邻域后，原向量及其小共同横移都落在同一对新空间内。两种映射在原小空间一致，可由有界元的真空腿和稠密性验证。具体说，若 $I\subset I_1,\ J\subset J_1$ 且 $I_1,J_1$ 仍不交，原右、左代表仍为新固定子代数的代表，所以两映射在原空间相同。共同横移两边在扩大后的映射下相互对应。取差商得 (6)。

在 (1) 中给 $\eta$ 乘 $\sqrt B$，$V$ 把它交织为输出 $\sqrt b$。由 $2ab=M^2+k^2$ 与 (6) 得
$$
 \begin{aligned}
   \|M V\eta\|^2
     &\ge \langle\eta,
          ((B/b_1)(M_1^2+k_1^2)
                  +(B/b_2)(M_2^2+k_2^2)-(k_1+k_2)^2)\eta\rangle .
 \end{aligned}
$$
右端按平方展开即 (2) 首行。若只给 $\|M V\eta\|$ 有限，在共同横移上用支撑趋零的光滑近似单位。新向量在略大的固定支撑下有 $k$ 图，输出的 $M$ 图随同强收敛，因为 $M$ 与 $k$ 强交换。在总正紧带内便有 $\sqrt a$ 图。右侧三项用图下半连续送回。最后按总量正紧带穷尽；不必分别给 $b_1,b_2$ 另设统一正下界。

第二行直接用交织的总测度相加。总质心是 $(b_1 Y_1+b_2 Y_2)/B$，按此展开二阶中心矩即可。可用截断位置读数后单调极限来读二阶矩。固定两份 $b$，$R,K$ 是一对正则共轭变量，$[R,K]=i$。在其一阶共同图上有 $2\|K\eta\|\|R\eta\|\ge\|\eta\|^2$，可先在光滑紧支横窗上分部再用一阶图稠密。对 $b_1,b_2$ 及重数积分用 Cauchy，得到 (3)。

## 适用边界

(3) 对所列张量积内的任意两份非真空输入成立。若另有整条偶空间上此式，才可直接用[记录稿末节](record.md#不确定度下盖的充分性)的热方法。此处未给整条偶空间的分解，也未证明 $M$ 的谱投影保持这份张量积像。不能将常数与间距无关直接解释为允许零间距或任意近似横支撑。
