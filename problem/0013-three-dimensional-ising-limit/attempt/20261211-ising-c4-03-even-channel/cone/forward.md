# 一条孤立方向生成的单端表示有前向谱

ising-max-03，Lacia。题定逐条切线的增广网。用[角区 (1)](sky.md)、[两端测量 (1)–(4)](channel.md)、[解析圆盘 (1)](disc.md)及所列候选输入。这里 $I,J$ 为互补闭弧，$\ell_a$ 在 $I$ 非正、在 $J$ 非负，$f=(\ell_a)_+$。$P_I$ 是整份天球能量只在 $I$ 的投影，$S=P_{I,1}$ 要求 $I$ 的内部恰有一个支撑点，$I$ 外任意。固定端点无原子。$M=\mathcal M(V_+)$，$N=EME|_E$。

## 表示和结论

在 $E\mathcal H$ 上记 $p_I,p_J$ 为两弧各自的能量动量，$p_I+p_J=\mathcal P$。取 $\mathcal T_I$ 的最小 Stinespring 表示
$$
       \mathcal T_I(A)=V^*\pi(A)V,\qquad
       \mathcal K=\overline{\pi(\mathfrak A)V E\mathcal H}.
$$
这里 $\mathfrak A$ 为完整物理准局域代数。用 $x\cdot p$ 的 Minkowski 配对。存在强对易的平移酉 $\widetilde U,\widetilde U_J$，满足
$$
 \begin{aligned}
   \widetilde U(x)\pi(A)Vv
               &=\pi(\tau_x A)V e^{ix\cdot\mathcal P}v,\\
   \widetilde U_J(x)\pi(A)Vv
               &=\pi(A)V e^{ix\cdot p_J}v,\qquad
      U_1(x)=\widetilde U(x)\widetilde U_J(-x).
 \end{aligned}                                                       \tag{1}
$$
$\widetilde U,\widetilde U_J$ 都有闭前向锥谱。但 $U_1$ 是二者的差，不能由这一点直接知道谱号。置
$$
       \mathcal K_1=\overline{\pi(\mathfrak A)V S\mathcal H}.
$$
则
$$
    \boxed{\quad
       \operatorname{sp}(U_1|_{\mathcal K_1})\subset\overline V_+,
       \qquad U_1(x)V S=V e^{ix\cdot p_I}S .
      \quad}                                                        \tag{2}
$$
因此若 $S\ne0$，在一份**局部正规**的网表示中有非零的平移零质量谱。没有声称这是原物理真空表示，也没有把一个只在交换子上实现的零质量动量当成物理粒子。下文的证明独立于[严格降频](lower.md)及一般点数的四阶估计。

两组酉的存在由 $\mathcal T_I$ 的协变性及其像与 $p_J$ 的强对易得出。后者先在 $M$ 内用 $\mathcal B(I)$ 的固定点描述，再由平移协变和谱演算得到。强连续可先在局域元上用 $\mathcal T_I$ 的局部正规。$\pi$ 本身也局部正规，只需在 $\pi(B)Vv$ 上测试有界递增网，先使 $B$ 局域，将全部算子装入一枚更大的有界菱形。$\widetilde U_J$ 的谱支撑由 (1) 直接得到。对 $\sum_i\pi(A_i)Vv_i$，$\widetilde U$ 的系数等于原空间中
$\sum_i A_i U_{-tf}v_i$ 的物理平移系数在 $t\to\infty$ 的极限。这由通道稿 (2) 的单端版本和角平移与物理平移强对易给出。用转移支在闭前向锥外的 Schwartz 测试即可传递正谱。$\mathcal K_1$ 约化 $\pi$ 及上述三组平移。

## 角支撑分开的两槽

固定严格未来类时 $d$，记 $P=\mathcal P\cdot d$，$p=p_I\cdot d$，$p'=p_J\cdot d$，$H$ 为 $U_1(sd)=e^{isH}$ 的生成元。用 $q_K=\mathcal E(\ell_d\mathbf1_K)$，其中 $K\subset I$ 是一枚非退化闭弧。若 $v,w\in E\mathcal H$ 满足
$$
                    q_K v=0,\qquad (p-q_K)w=0
$$
（零式均指谱支撑），则对任意局域 $A,B$ 有
$$
 \boxed{\qquad
      \langle\pi(A)Vv,\ \mathbf1_{H<0}\,\pi(B)Vw\rangle=0 .
       \qquad}                                                       \tag{3}
$$
这一步无须 $S$ 的点数限制。

先令 $A,B\in M$ 紧局域。取 $v$ 在 $p'\le C$ 的谱带，及 $w=Y\Omega$，$Y\in N'$，$w$ 满足所需支撑。后一类在所需空间中稠密，取角区 $J\cup K$ 的对易侧条件期望即可。记 $X_s=\mathcal T_I(A^*\tau_{sd}(B))$，$s\ge0$。它在 $N$ 中，真空腿为 $P_I A^*e^{isP}B\Omega$。对 $t\ge0$，$\operatorname{Ad} e^{itq_K} X_s\in N$，用非负连续角剖面逼近，边界点无能量。于是
$$
 \begin{aligned}
    \langle Y^*v,e^{it q_K}P_I A^*e^{isP}B\Omega\rangle
       &=\langle v,e^{itq_K}X_s e^{-itq_K}w\rangle\\
       &=\langle v,X_s e^{-itp}w\rangle\\
       &=\langle\pi(A)Vv,\ e^{isH}
                       \pi(B)V e^{-i(t+s)p} w\rangle .
 \end{aligned}                                                       \tag{4}
$$
关键是取**第二槽**为有界对易侧的真空腿，而把另一端能量的截断放在**第一槽**。两件事无须在一枚向量上同时成立。

上式第一行左侧以 $s=z,t=\zeta$ 延拓，在 $\Im z>0,\Im\zeta>0$ 全纯有界。末行在 $\Im z>0,\Im(\zeta+z)<0$ 全纯，模至多常数乘 $e^{C\Im z}$。确实 $\widetilde U_J$ 的 $d$ 能量与 $\pi(B)$、$H$ 强对易，左槽在其 $\le C$ 谱带，所以可在 $e^{izH}$ 处截入此带，$H$ 在其上至少 $-C$。无需 $w$ 的 $p$ 上盖。二者在相应闭管上连续，由 (4) 在正实边相等。[解析圆盘 (1)](disc.md) 去掉末行的 $e^{C\Im z}$。取 $\zeta=-z-i\epsilon$ 后送 $\epsilon\downarrow0$，得
$$
                     \langle\pi(A)Vv,e^{izH}\pi(B)Vw\rangle
$$
在上半面有界，实边连续。因而其负频测度为零，可用紧负频测试平移积分线验证。特别得到 (3)。先对 $w$ 作普通稠密逼近，再在 $v$ 上解除 $p'$ 截断。全部物理平移约化所用支撑，把 $A,B$ 同时移入未来锥再用 $\widetilde U$ 移回，得 (3) 的一般情形。

## 同一格的总和

取 $v,w\in S\mathcal H$。将 $I$ 分成网格直径趋零的有限闭子弧 $K_i$。令 $Q_i$ 为 $I\setminus K_i$ 无能量的投影，$v_i=Q_i v,\ w_i=Q_i w$。两张表各自为正交分解，因每槽在 $I$ 内只有一个方向。对 $i\ne j$，在 (3) 取 $K=K_j$ 即得交叉负频全零。因此只须研究
$$
      F_{\rm mesh}(s)=
          \sum_i\langle\pi(A)Vv_i,e^{isH}\pi(B)Vw_i\rangle
            =\sum_i\langle v_i,\mathcal T_I(X)e^{isp} w_i\rangle ,
       \qquad X=A^*\tau_{sd}(B).
$$
这里 $s$ 可为**任意**实数。$Q_i$ 两侧压缩后 $\mathcal T_I(X)$ 可换成 $\mathcal T_{K_i}(X)$，因为在 $M$ 内条件期望按角区交集相乘且双模，真空支撑的压缩由双模性识别。一般局域 $X$ 用固定未来时间平移进入 $M$，也可参照[压缩 (2)](lower.md)。另 $\mathcal T_{K_i}(X)$ 与 $Q_i$ 对易，故可在右槽移去 $Q_i$。将证
$$
     \boxed{\qquad
       F_{\rm mesh}(s)\longrightarrow
           \omega(A^*\tau_{sd}(B))\,\langle v,e^{isp}w\rangle .
        \qquad}                                                     \tag{5}
$$
固定 $s$。置 $R_i=\mathcal T_{K_i}(X)-\omega(X)1$，先平移 $X$ 进 $M$，相应两槽按同一物理平移搬运。令 $Q_0$ 为整个 $I$ 无能量的投影。对任一 $y\in (1-Q_0)E\mathcal H$，$\sum_i\|Q_i y\|^2\le\|y\|^2$，因为在此正交补内至多有一格可容纳全部弧内能量。因此
$$
     \left|\sum_i\langle v_i,R_i y\rangle\right|
            \le2\|X\|\|v\|\|y\|.
$$
对 $y\in (1-Q_0)N'\Omega$，右边可改成 $\|v\|(\sum_i\|R_i y\|^2)^{1/2}=o(1)$。确实 $Q_0$ 由对易侧条件期望实施，这类 $y$ 仍在 $N'\Omega$。用[通道稿 (4)](channel.md)证明中的真空平方和，$\sum_i\|R_i\Omega\|^2\to0$，因为非真空单点支撑为空。再将固定对易侧元移过各 $R_i$ 即可。稠密性允许用 $y=e^{isp}w$，或其共同物理平移，得 (5)。没有在变化的 $v_i,w_i$ 上直接要求均匀模解析界。

(5) 右边是两份正频函数的积。$F_{\rm mesh}$ 一致有界，故对任意负频内紧支光滑测试作 Fourier 配对都趋零。由 (3) 的证明（有界上半面延拓消去整份负频测度），这个配对在每个网格都等于未分格的
$\langle\pi(A)Vv,e^{isH}\pi(B)Vw\rangle$ 的相应配对。于是 $H$ 在 $\mathcal K_1$ 上非负。取可数稠密的严格未来类时 $d$ 即得 (2)。

## 仍缺什么

若 $S\ne0$，在 $VS\mathcal H$ 上 $U_1$ 的动量为非零零向量。即使原网无非真空零壳，这也还不是矛盾。新表示可能与全局真空不相交，也可能有一份作用在局域网交换子上的平移动量。下一步要识别这一平移的可见部分。
