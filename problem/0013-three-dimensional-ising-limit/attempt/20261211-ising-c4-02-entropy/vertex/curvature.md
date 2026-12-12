# 盘曲率余项的磁下界

Lacia，ising-max-02。三维最近邻单位耦合精确临界零场无限体积自由态，任意实际切线 $X$，$K_X(1)=1$。用[单轴测试 (1)–(2)](cross.md)（Git blob 3ee91c4c78d7）、[每段 (1)–(4)](shell.md)、[反向零旋转 (1)–(5)](tilt.md)（c9f1ea2c）、[交叉抛物线荷 (1) 后的换轴](../isolate/spinmoment.md)（8eee772d0225）和[长度谱的强传递](../glancing/exterior.md#外段的磁点)。全部保留其候选前提。这里用磁的静止自旋零部分。

## 一枚真实点，两种符号

沿用单轴测试稿的相切盘 $D_c$，零时点到切点距离 $\sqrt2$，在内侧取 $\xi$，外侧取楔反射的 $\mathcal J_W \xi$。写
$$
     R=c^{-1/2},\quad Y=X_R=\sigma_{\log R}X,\qquad
     T_{\epsilon,X}(c)=
          \epsilon(F_{\epsilon,X}(c)-\|\eta\|^2
                                  -2\epsilon c q_1-2c^2 q_2),
                    \qquad \epsilon=\pm1 .
$$
读数、$q_1,q_2,\eta$ 均在 $X$ 本身。对每条 $Y$ 以每段稿 (3) 的无截止磁振幅定义
$$
    \mathcal A(Y)=
      \int_{a>0,\ n\ne0,\ m>0}
       e^{2a}\tanh\left(\frac{n^2}{2\sqrt2 a}\right)
               |\widehat F_Y(a,n,m)|^2\,da\,dn\,d\rho_Y(m) .        \tag{1}
$$
此处 $\widehat F_Y$ 与盘的 $F_{\epsilon,X}$ 不同。允许先在紧片读 (1) 再取非负极限。由每段稿的取等条件，$\mathcal A(Y)=0$ 恰在整场律伸缩固定的切线上。

若 $c_i\downarrow0,\ R_i=c_i^{-1/2}$，$X_i$ 为任意实际切线列，$(X_i)_{R_i}\to Y$，则每个符号分别有
$$
     \boxed{\qquad
       \liminf_i \frac{T_{\epsilon,X_i}(c_i)}
                           {c_i^2 K_{X_i}(R_i)}
                       \ \ge\ 4\mathcal A(Y).
       \qquad}                                                      \tag{2}
$$
所用距离是盘**直径的平方根**。当 $Y$ 非固定时，下界严格正，且分母一致大于三次项的量级。特别地，若对内侧或外侧任取一侧，沿某一公共无界 $R$ 列有
$$
   \sup_{X\text{ 实际}}
        \frac{T_{\epsilon,X}(R^{-2})}{R^{-4} K_X(R)}\ \longrightarrow 0,
                                                                    \tag{3}
$$
则全部实际切线均固定，按[全格距接口](../glancing/family.md#全格距混合矩及正归一化)即 C。只须对每个 $Y$ 以 $X=Y_{1/R}$ 作 (3) 的逐条上界，列允许依赖 $Y$。此页未取得所需的上界。

## 让第二份测试在频带中移动

用 $2ab=k^2+M^2$，单轴测试稿的两份旧荷为
$$
      A=\frac b{\sqrt2}(-\partial_k^2+\Lambda^2),\qquad
      B=\frac a{\sqrt2}(-\partial_k^2+\Lambda_-^2).
$$
第一份在固定 $b$ 标架，第二份在固定 $a$ 标架。因旧光坐标为新坐标的 $\sqrt2$ 倍，两份动量等比除以 $\sqrt2$。$\eta=e^{-a-b}\Phi_X$。保持 $a$ 的零旋转谱变量是 $y=k/a$ 的 Fourier 变量 $n$，在相应标架上
$$
              B=\frac1{\sqrt2}\big(n^2/a+a\Lambda_-^2\big).
$$
在物理单磁空间两标架间无角相位，外测度为 $da\,dy$，换到 $n$ 表示后为 $da\,dn$。$B$ 不必保持磁空间。

取有限和实测试 $u(a,n,m)=\sum f(a,n)\chi(m)$，$f$ 光滑紧支在 $a>0,\ n\ne0$，$\chi$ 为实偶 Schwartz，余弦原像光滑紧支。用磁嵌入给实际向量。令 $X=X_i,\ c=c_i,\ R=R_i$，省下标。将 $X_R$ 上的该测试按
$$
           y'=Ry,\qquad m'=Rm,\qquad a'=a
$$
送到 $X$，记为 $u_R$。具体其在 $X$ 上的磁坐标为
$$
       \widehat u_R(a,n,m)=\frac{1}{R g_X(R)}u(a,n/R,Rm) ,
$$
左边的帽号表示 $n$ 表示。由旋转稿的质量测度换元，这是等距的。$\mathcal J_W$ 在磁空间作共轭并反转 $k$，故 $u_R$ 是实向量。测试光滑有固定支撑，在 $c B$ 的某公共谱带
$$
              0<d_0\le cB\le D_0<\infty                              \tag{4}
$$
内。下端由 $n/R$ 离零，上端由反向标架上 $\chi$ 的单磁长度支撑。并未对 $\Pi$ 后的任意波使用该支撑。

写 $L=1-e^{-cB}$，在 (4) 上取 $v=L^{-1}u_R$。它仍为 $\mathcal J_W$ 实，在该谱带，范数有界。按单轴测试稿 (2)，
$$
  \begin{aligned}
    (r^\epsilon,d^\epsilon(v))
         &=2\epsilon c\langle u_R,A\eta\rangle+O_u(c^2),\\
    \|d^\epsilon(v)\|^2
         &=\langle u_R,\coth(cB/2)u_R\rangle\\
         &\le\int \coth\left(\frac{n^2}{2\sqrt2 a}\right)
                        |u(a,n,m)|^2\,da\,dn\,d\rho_{X_R}(m).
  \end{aligned}                                                       \tag{5}
$$
在第二行只对 $B$ 的两个强对易加项用标量单调性。右边 $n,m$ 已回到放大单位。

## 交叉配对

磁投影上 $e^{-a}\Pi A\eta=\psi_X/\sqrt2$。按每段稿 (3)，$e^a$ 在测试支撑有界，$|n|\gtrsim R$，故
$$
  \begin{aligned}
     \langle u_R,A\eta\rangle
        &= \frac{g_X(R)}{\sqrt2}
               \int e^a u(a,n,m)\widehat F_{X_R}(a,n,m)
                                      \,da\,dn\,d\rho_{X_R}(m)
                      +O_u(R^{-1}).
  \end{aligned}                                                       \tag{6}
$$
确实用一次普通导数估计去掉纵截止的差，随后按 (4) 上面的换元直接换无截止波。该积分随 $X_R\to Y$ 收敛。质量紧片由每段稿末节。测试不是紧质量时先以普通范数去高、低质量尾，因 $\chi$ 迅降、零质量无原子且有共同幂界，同时每个离零频带的 $\|\widehat F_{X_R}\|$ 有一致上盖。注意 (6) 对原来的 $A\eta$ 没有用远端普通范数的低质量推断。

还可在 (5) 上加一份时间反射的测试，即交换 $A,B$ 并按三阶稿换 $t\mapsto1/t$ 的另一端，取与第一份同号的实配对。令 $v'=\mathsf T v$，$\mathsf T$ 是物理时间反射，$\mathsf T\eta=\eta$，$\mathsf T A\mathsf T=B$。另一端的 (5) 首行相同，因为交叉的实内积在时间反射下不变，范数也相同。两测试的交叉内积趋零。第一端每个固定 $t$ 时仍支在 $a$ 的固定正紧段，且在 $X_R$ 的物理单位 $(a,R^2 b,Rk)$ 中是强收敛列。事实上 $u_R$ 回到这套单位后正是固定磁测试，$cB$ 回到 $B$，对它只作 (4) 上的有界连续演算。强传递由反轴长度演算和外部 Fourier 变换给出。因而 $R^2 b$ 谱紧，于原单位 $b\to0$。第二端始终在原 $b$ 的固定正紧段。故逐 $t$ 正交于极限，再用共同范数上盖和 $d\gamma$ 有限。此处不需要两轴荷对易。

## 取上确界

对两份测试之和用 Cauchy，再用 (5)–(6)。因 $1/R=o(g_X(R))$ 一致成立，单轴测试稿 (1) 中 $c^3=o(c^2 K_X(R))$。故 (2) 左边至少为
$$
       4\frac{\left|\int e^a u\,\widehat F_Y\,
                                           da\,dn\,d\rho_Y\right|^2}
              {\int \coth(n^2/(2\sqrt2 a)) |u|^2\,da\,dn\,d\rho_Y}
$$
对每个分母非零的上述测试成立。因 $\widehat F_Y$ 实，只需实测试。磁质量上的余弦窗稠密，可将任意正内紧片光滑测试作偶延拓后截断余弦原像，在 Schwartz 拓扑逼近。先在 $a,n$ 的正距紧片上取上确界，再穷尽，得到 (2)。若只留一端测试，常数 $4$ 改为 $2$，该版本无需两测试的正交性。
