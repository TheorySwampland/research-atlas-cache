# 双腿的独立截锥定位

本端 ising-c4-07，Lacia。采用[弱极限 (1)–(4)](twin.md)及[换轴与截断](frame.md)的候选输入。按[08 齐次波](../../20261211-ising-c4-08-even-spectrum/defect.md)给一组时空点 $\mathbf y=(y_1,\ldots,y_r)$ 定义
$$
 \begin{aligned}
       C_{\mathbf y}&=\bigcup_i\big(J^+(y_i)\cup J^-(y_i)\big),\\
       K_{\mathbf y}&=\{x:\min_i n\cdot y_i\le n\cdot x
                    \le\max_i n\cdot y_i\text{ 对所有未来零向量 }n\}.
 \end{aligned}
$$
对实光滑紧支时空测试 $f,g$，写 $\zeta_f(p)=\widehat f(p)$ 于未来零壳，$Z(f,g)=D(\zeta_f\otimes\zeta_g)$。这是取值于 $\mathcal H_{X_*}$ 的双变量分布。对有序磁场乘积 $P(\mathbf y)=\phi(y_1)\cdots\phi(y_r)$ 定义极端配对差
$$
    E(x,z;\mathbf y)=\langle Z(x,z),P(\mathbf y)\Omega\rangle
                    -\langle P(\mathbf y)^*\Omega,Z(x,z)\rangle .
$$
先取实测试，随后按分布复线性延拓，内积第二槽线性。则
$$
  \boxed{\quad
     \operatorname{supp} E\subset
      \{x\in C_{\mathbf y}\cup K_{\mathbf y}\}
          \ \cup\ \{z\in C_{\mathbf y}\cup K_{\mathbf y}\}.
       \quad}                                                       \tag{1}
$$
两条腿分别选择不同方向，甚至一条未来、一条过去。未要求 $x,z$ 彼此类空。

## 普通标量波在自由截锥上的实性

取基准方向 $n$，$u=n\cdot x$。设 $\operatorname{supp} f\Subset W_{c y^2}$，即点 $(u,v,y)$ 满足 $u<0$ 且对全部 $Y$，
$$
          v+(Y-y)^2/(-2u)>cY^2 .
$$
则
$$
            e^{-icbY^2}\zeta_f\in \operatorname{Fix}(J_0 e^{-\pi B}).
                                                                    \tag{2}
$$
这里 $B=-ib\partial_b$，$J_0$ 是 $(b,Y)$ 中的复共轭。为直接核验，取 $Y$ 表示，用 $e^{ikY}$ 作 Fourier 逆变换。对 $u<0$ 的一点，质量零外波 $e^{i(uk^2/(2b)+bv-ky)}$ 在乘回负剖面后给
$$
      \frac{e^{-i\pi/4}\sqrt b}{\sqrt{-u}}\,
             \exp\big(ib(v+(Y-y)^2/(-2u)-cY^2)\big)
$$
乘实归一常数。可先以高斯阻尼计算此逆变换。在实紧支窗的整个支撑上，括号内量下界为 $\eta(1+Y^2)$，$\eta>0$，因 $u$ 严格在 $(-1/(2c),0)$ 内。将 $b$ 换为 $b e^{i\theta}$，$0\le\theta\le\pi$，上述点波对 $f$ 积分的模至多
$$
           C_N\sqrt b\,(1+b(1+Y^2))^{-N} .
$$
具体对 $u$ 与 $v$ 的方向 $\partial_u+\partial_v$ 分部，实相位导数 $1+(Y-y)^2/(2u^2)$ 在紧支内与 $1+Y^2$ 可比，高阶导数也至多为此量的固定倍。指数模至多一。故此上盖在 $db\,dY/b$ 平方可积，包括 $b\downarrow0$。条带的上边界有 $e^{-i\pi/4}\sqrt{e^{i\pi}}=e^{i\pi/4}$，恰为下边界的共轭。实伸缩只沿 $\log b$ 平移，给 (2)。反射 $u,v\mapsto-u,-v$ 得相反截锥的左楔实性。这里不声称该波在 $b^{-1/2}$ 的定义域。

## 两个独立的方向

若 $x\notin C_{\mathbf y}\cup K_{\mathbf y}$，则存在一未来零方向 $n'$ 使 $n'\cdot x<\min_i n'\cdot y_i$，或相反严格次序。前者在两者间取一张零面，在 $x$ 的严格过去取仍与全部 $y_i$ 类空的一点作为顶。其未来锥在零面之前的部分 $O$ 包含 $x$，且所有 $y_i$ 都与该截锥类空。由零面分隔排除 $y_i$ 为其过去点，由与顶点类空排除其未来点。后一种次序取相反截锥。选择对各点的小邻域仍成立。$O$ 可由一枚连通 Poincaré 变换搬运标准右或左截锥得到。对 $z$ 独立地作同样选择。

在 $X_i$ 上用 (2) 构造从属于该右截锥的自伴场的有界谱截断。具体以 $j_{\delta_i}e^{-icbY^2}\zeta_{f_0}$ 作右楔场的参数，其中 $f_0$ 为搬回标准位置的实测试。再用 $V=e^{icb(Y^2+\kappa)}$ 共轭，按 [02 二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)和 [08 抛物截锥公式](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)位于标准截锥代数。$V$ 在单腿上精确消去上述负剖面，在最高乘法上交织两腿的剖面乘积，故具备[换轴稿 (2)](frame.md)的有限层公式。最后作几何搬运，记此有界截断为 $A_{i,K}$。左锥用反射的版本；因 $D_i\Sigma=D_i$，左右场的二次项一致。同法给第二腿的 $B_{i,K}$。由[换轴稿 (3)–(4)](frame.md)有
$$
 \begin{aligned}
  A_{i,K}B_{i,K}\Omega_i&=
          \langle\zeta_f,\zeta_g\rangle\Omega_i+
                       D_i(\zeta_f\otimes\zeta_g)+O(K^{-1})+o_i(1),\\
  B_{i,K}A_{i,K}\Omega_i&=
          \langle\zeta_g,\zeta_f\rangle\Omega_i+
                       D_i(\zeta_f\otimes\zeta_g)+O(K^{-1})+o_i(1).
 \end{aligned}                                                       \tag{3}
$$
去掉 $O(K^{-1})$ 要在固定 $K$ 时先送 $i\to\infty$。两项的二次向量相同，两个真空系数则各自保留。

## 过极限

将每个 $y_j$ 用小邻域内的实光滑时空窗涂抹，所得磁乘积记作 $P_i$。两个有界截断分别与每个磁因子强对易，所以
$$
    \langle A_{i,K}B_{i,K}\Omega_i,P_i\Omega_i\rangle
      =\langle P_i^*\Omega_i,B_{i,K}A_{i,K}\Omega_i\rangle .
$$
可先用每个实磁场的自伴谱截断，再逐因子从左往右去掉截断计算一侧的真空乘积。更直接地，每个有界算子在相应磁因子的定义域上与之交换，故保持磁乘积的自然域并与整个乘积交换，对反序乘积也如此。前者直接给上式。若仅用偶标准表示，把两份有界截断在各自的偶截锥代数中提升到全网即可。

代入 (3)，两份真空配对严格相消。用 [02 共同磁测试](../../20261211-ising-c4-02-entropy/infinite/weak.md#共同向量族)取弱极限，再令 $K\to\infty$。得到上述构形邻域的极端差为零，证 (1)。该运算没有将跨楔物理乘积本身定位于有界域。
