# 二位置纤维不能只有两个内部方向

本端 ising-c2-08，Lacia。采用[二位置的调和转移](transfer.md)及其候选上游。仍在伸缩不变概率和增广网中，单份剪切谱系数有限，$\|d\|=1$，在 $d$ 的角谱上几乎处处只有两个位置。另采用 02 [伸缩积分稿](../../20261211-ising-c4-02-entropy/balance/virial.md#局部方程和可积性)及[高质量主项](../residue/phase.md)，加一条图假设
$$
                  T=iC:\mathcal V_A\longrightarrow\mathcal N
                           \quad\text{有界} .                      \tag{1}
$$

## 结论

将真长度的角空间按全部无量纲位置读数作联合谱分解。在 $d$ 的角测度 $\sigma_d$ 下，几乎每个纤维的实重数至少为三。等价地，复化后的复重数至少为三。这里允许重数随 $w$ 变化，也允许其它位置谱。结论排除的是二位置、重数至多二的正测集，未排除二位置本身。02 [单个条件方向](../../20261211-ising-c4-02-entropy/seam/binary.md)使用 $Z_q$ 的条件比例关系，本页不要求该关系。

证明中 $H=\mathsf M^2$，$J=\mathsf M S$，$\theta=2\arcsin\sqrt w$。关键是对任意有界质量函数使用 $J$ 的强对易性，先取角调制的一次项，再缩到可测重数集。若直接以不光滑的角指标作 $J$ 测试，无法保证其图域。

## 角纤维内的两列

由 (1)，$t=Td\in\mathcal N$，且 $E,DE\in L^2(dm)$。后两项用 02 伸缩积分稿的 $v_1,\lambda\partial_\lambda v_1\in L^2(d\lambda;\mathcal V_A)$ 及高质量主项 $E=2Tv_1$。质量坐标中的 $D=m\partial_m$ 对应长度坐标中的 $-1-\lambda\partial_\lambda$。故[二位置稿的图条件 (1)](binary.md#结果)都成立。

在 $\beta(w(\theta))>0$ 的任意相对紧开区间 $I$ 工作，取实光滑紧支 $\psi$，使 $\psi'=1$ 于 $I$，记 $u=u_\psi$，采用[调和转移式 (1)](transfer.md#结论)。在此区间的二位置谱上，先只保留相对于 $\sigma_d$ 绝对连续的部分。取单位向量场 $d$，所有向量均在 $d\sigma_d$ 下读，置
$$
       B_1=d+u,\qquad t=Td,\qquad \tau=\|t\|^2 .
$$
这里 $B_1$ 是角向量，不与标量 $B$ 混用。逐点有
$$
 \begin{gathered}
   \langle d,t\rangle=\langle d,B_1\rangle=0,\qquad
                        \langle t,B_1\rangle=\tfrac12,\\
   (A-9/4+3T)d=0,\qquad (A-25/4+5T)u=0 .                           \tag{2}
 \end{gathered}
$$

说明最后两式的逐点含义。对 $z=d,u$，设 $\alpha=3/2,5/2$ 分别对应二者。因两向量都只见二位置，02 [角型引理](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理)给读数多项式 $F$ 的
$$
    TFz=FTz,\qquad AFz=F(\alpha^2 z-2\alpha Tz),\qquad
              \|Fz\|_{\mathcal V_A}^2=(1+\alpha^2)\|Fz\|^2 .
$$
实乘子上用 $T$ 斜对称且与乘子对易，复情形分解实虚部。由 (1) 得 $\|FTz\|\le C_\alpha\|Fz\|$，故 $Tz$ 的测度对 $z$ 的测度绝对连续。用一致有界的多项式逼近及闭图，三式延至任意有界角谱乘子。这既允许扔掉 $u$ 的奇异谱，也给出 (2) 在任意可测局部化上的算子作用。第一行用[调和转移式 (2)](transfer.md#结论)及实角乘子的稠密性。

假设 $I$ 内存在正测的实重数至多二的可测集 $\Omega$。由 (2) 已至少有两个正交非零方向 $d,t$，故重数恰为二，
$$
       B_1=c t,\qquad c=\frac1{2\tau},\qquad
                          Tt=-\tau d .                             \tag{3}
$$
可缩小到仍有正测且 $\tau,1/\tau$ 有界的子集。这里及以下 $\Omega$ 排除 $u$ 的奇异测度所在的 $\sigma_d$ 零集。现在 $t=(u+d)/c$，由上段 $T,A$ 在这个子集上都可按有界二阶实矩阵读取，且保持支持。$Tt$ 的式子由实斜对称给出。记 $V=A-1/4+T$。在该子集上，任意紧正长度光滑函数乘以有界可测的两列系数，均在 $H$ 的每个幂的域内，且按
$$
                 H=-\partial_\lambda^2-\frac{2T}{\lambda}\partial_\lambda+
                             \frac V{\lambda^2}                     \tag{4}
$$
逐次作用。确实先用[紧段质量识别](../ward/trace.md#正长度上的微分与约化)，右边仍是有限项同类测试，再归纳。这个局部论证未假设该子集约化整个自伴质量或其热核。

## 角调制

取 $f\in C_c^\infty(0,\infty)$、$h\in C_c^\infty(I)$ 实，$v=f h d$，写 $v_n=e^{in\theta}v$。以下在 $I$ 保留 $u_\psi$ 的全部测度，包括可能的奇异部分，故 $B_1=d+u_\psi$ 也如此。由 07 [链式法则传到零参数](../rotation/radius.md#乘子极化)及[二位置稿 (5)–(6)](binary.md#转动的两个投影)，
$$
 \boxed{\qquad
      Jv_n=e^{in\theta}\big(Jv+in\,h\,W_f\big),\qquad
           W_f=f' d+\frac f\lambda B_1 .
       \qquad}                                                       \tag{5}
$$
所有向量均为普通二次向量。这里的物理幅度是 $f$，并未再乘 $Z$。

为核实 (5)，先说明 $J(PZ)$ 的支撑，其中 $P$ 为光滑紧盒测试。由[转动局部性 (3)](transfer.md#转动的局部性)，它仅见该紧盒在二位置谱上的支撑。事实上用可数个紧支离零读数分离紧集外的柱邻域即可。用光滑恢复的任意延拓，在一小盒上选择角坐标 $\Theta=\psi(\theta)$ 加减常数使其值等于 $\theta$，并在大盒外截断。小盒内 $J(\Theta Z)=\sigma u_\psi/\lambda^2$，因为 $\Theta$ 与高长度截断的 $\psi$ 在盒内相同至常数。这里可将 $R$ 取得比小盒下界足够小，用 (3) 局部化差，差的支撑若含无穷尾则按[调和转移末节](transfer.md#位置支撑和标量分量)加全零读数点。紧盒内恒为常数的测试在更小盒上转动为零，可在恢复函数上使其在完整读数邻域恒为该常数，由链式法则即得。于是也可直接取 $\psi=\theta$ 于 $I$。

此时 $\Theta$ 与自身的转动二重对易子为零，与 $P$ 的为 $-P_\lambda$，由 $B(P,Q)=-P_\lambda Q_\theta-P_\theta Q_\lambda$。故作用于 $e^{in\Theta}PZ$ 时，除去 $e^{in\theta}J(PZ)$，还得
$$
       in e^{in\theta}\left(P\frac{\sigma u_\psi}{\lambda^2}
                                                   +P_\lambda Z\right).
$$
取 $P=\lambda f h/\sigma$ 即得 (5)。此处等号在整个普通空间中成立，可逐盒核实再用支撑。没有把开角坐标视为全空间的光滑乘子。

## 先取一次项再缩谱

取任意实有界 Borel 函数 $\Phi$。由 $J$ 与 $H$ 强对易，$\langle Jv_n,\Phi(H)v_n\rangle$ 为实数。代 (5) 取虚部并除以 $n$，得到
$$
         \lim_{n\to\infty}\Re
           \langle e^{in\theta}h W_f,\Phi(H)e^{in\theta}h f d\rangle=0 .
                                                                    \tag{6}
$$
在此极限中可将 $h$ 换为 $\mathbf1_\Omega$。对 $d,u_\psi$ 两份角测度之和取光滑紧支函数逼近该指标，两个向量的普通范数误差与 $n$ 无关。先取固定光滑函数的极限，再用 $\|\Phi\|_\infty$ 扣除误差。因 $\Omega$ 避开奇异部分，此后 $W_f$ 用 (3) 即可。

对 $k=2,3$，取 $\Phi(s)=s^k\mathbf1_{s\le L}$。在 $\Omega$ 上由 (4)，
$$
         \|H^{k+1}(e^{in\theta}\mathbf1_\Omega f d)\|
                    =\|H^{k+1}(\mathbf1_\Omega f d)\|<\infty .
$$
故可在 (6) 用 $H^k$ 替换 $\Phi(H)$，误差至多 $C/L$。$H^k$ 的局部式与角调制交换，解除 $L$ 后得到
$$
              \int_\Omega\int_0^\infty
                 \langle W_f,H^k(f d)\rangle\,d\lambda\,d\sigma_d=0 .
                                                                    \tag{7}
$$
这一步不需 $J$ 作用于指标。也可对 $\Omega$ 中每个可测子集重复，故固定一个实非零 $f$ 后，(7) 的内积分对 $k=2,3$ 都几乎处处为零。

## 两次矩矛盾

固定这样一个点，记 $x=\lambda$。在这枚二维实空间上引入一个仅用于计算的矩阵 $K$ 和微分式 $\mathcal D_0$，
$$
          Kd=B_1=c t,\qquad Kt=t+TB_1-B_1=(1-c)t-d/2,\qquad
                          \mathcal D_0=\partial_x+K/x .
$$
则 $W_f=\mathcal D_0(fd)$，且
$$
                         [H,\mathcal D_0](f d)=0 .                  \tag{8}
$$
确实按 (4) 交换，$x^{-2} f'$ 的系数为 $2(-t+B_1+Kt-TB_1)=0$。$x^{-3}f$ 的系数为
$$
      2Vd-2B_1+2TB_1+V B_1-KVd
            =4d-2t+(A-25/4+5T)B_1=0 ,
$$
用了 $Vd=2d-2t$ 及 (2) 的两枚调和方程。

令 $z=H(fd)$，则
$$
        z=(-f''+2f/x^2)d-2(f'/x+f/x^2)t .
$$
$t$ 的系数不恒为零，因非零紧支 $f$ 不满足 $(xf)'=0$。在 $k=2$ 的 (7) 内积分中，移动一枚 $H$ 并用 (8)，得
$$
 0=\int\langle\mathcal D_0 z,z\rangle dx
    =\tau(1-c)\int \frac4x(f'/x+f/x^2)^2dx .
$$
最后用 $\langle Kd,t\rangle+\langle d,Kt\rangle=0$，导数分部无端项。因此 $c=1,\ \tau=1/2,\ K=T$。

现在 $\mathcal D_0$ 斜对称。置 $U=A-1/4+T^2$，有
$$
        H=-\mathcal D_0^2+U/x^2,\qquad
           [H,\mathcal D_0]=(2U+[U,T])/x^3 .
$$
分子的对称矩阵由 (8) 消去 $d$。另一方面 (2) 给
$$
          Ad=\tfrac94d-3t,\qquad At=\tfrac{33}4t-\tfrac32d,
              \qquad \operatorname{tr}(2U+[U,T])=18 .
$$
故它在正交的 $t$ 方向严格为正。用 $k=3$ 的 (7) 内积分，再次移动一个 $H$，得到
$$
       0=2\int\langle\mathcal D_0 z,H z\rangle dx
         =\int\langle z,[H,\mathcal D_0]z\rangle dx>0 .
$$
一切分部只在正轴紧段进行。矛盾排除了 $\Omega$。可数个上述 $I$ 覆盖 $\sigma_d$ 的满测集，证得结论。

**边界。** 用到了 (1) 将两份角向量的 $T$ 像变成普通向量，并保证紧盒测试属于 $J$ 的普通域。仅有连续角型时，这两步都需要补充论证。三重或更高重数时，第二列 $B_1$ 不必与 $t$ 平行，不能套用末节的二维矩阵。
