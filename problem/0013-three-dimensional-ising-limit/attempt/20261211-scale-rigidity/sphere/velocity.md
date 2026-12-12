# 共同光荷上的推进速度和能量速度的联合限制

实际切线和光轴约定见[反向波上谱 (1)–(6)](indicator.md)。用 02 [五个交换读数 (1)–(4)][velocity]及其上游。08 提议用 $\cos\sqrt{E+M}+\cos\sqrt{E-M}$，此处将它与小推进同时作用，在**同一次**谱传播内保留方向。还给出它的实矩阵形式。采用各稿的候选输入。物理能量动量记为 $p=(E,\mathbf p)$，质量 $M$，去真空。

## 联合限制

令 $Z=\sqrt P$，$P_\lambda=\mathbf1_{P\le\lambda}$ 是全方向光荷的共同低谱投影。$D=(D_1,D_2)$ 和 $V=(V_0,\mathbf V)$ 是 02 稿的五份强对易有界自伴算子，与 $Z$ 强对易。原有 $|D|\le1,\ |\mathbf V|\le V_0\le1/4$。对实三向量写
$$
     \mathcal P(x)=\frac12\begin{pmatrix}
        x_0+x_1 & x_2\\ x_2&x_0-x_1
       \end{pmatrix},\quad
     B=\mathcal P(1,D),\qquad A=\mathcal P(V).
$$
以下矩阵式都在共同谱逐点读。新的约束是
$$
 \boxed{\quad
    \operatorname{Ran}A\subseteq\operatorname{Ran}B,\qquad
                 \operatorname{tr}(B^\dagger A)\le\tfrac14 .
          \quad}                                                   \tag{1}
$$
$B^\dagger$ 是在值域上的逆，在核上取零。于是
$$
 \boxed{\quad
     8(V_0-D\cdot\mathbf V)\le1-|D|^2,\qquad
        |D|=1\ \Longrightarrow\ \mathbf V=V_0 D .
           \quad}                                                   \tag{2}
$$
在 $|D|<1$ 上第一式等价于 (1)。特别在 $D=0$ 处 $V_0\le1/8$。这些式子没有迫使 $|D|=1$。

## 整乘子

若 $m(p)$ 是三个平移变量的整函数，满足 $|m(p)|\le C e^{C\sqrt{|p|}}$ 于复空间，在真实正能锥有界，则
$$
         m(p)\mathscr B\subset\mathscr B,\qquad
         (m(p)v)^\natural=\overline{m(-p)}\,v^\natural
                          \quad(v\in\mathscr B).                    \tag{3}
$$
对 t16x [全角图 (2)][whole]中的 Gevrey 时间窗，先作用于 $m$ 的 Taylor 多项式。每个平移动量因子来自一个测试微分，反向槽恰多一负号及标量共轭。只作时间涂抹时可以先加趋点的空间 Gevrey 小窗，每个多项式固定时撤掉。Taylor 绝对和上盖 $C'e^{C'\sqrt E}$ 可在半径 $2(1+E)$ 的多圆上用 Cauchy 估计。由[反向增长 (3)](indicator.md)和时间窗的快降，两槽都收敛，故在闭图中成立。第一槽的原波 $m(p)v$ 有普通范数，第二槽去窗后仍有平方根指数上盖。照[上谱 (4)](indicator.md#一份临界增长率)的临界时间窗证明，先得 $m(p)v$ 在某个共同有限谱带内，**这一步尚不需要**第二槽已知是其反向波。此后用 t16x 图的唯一性和小窗趋点才得 (3)。

给实二阶方阵 $Y$，取 $O(2)$ 的概率 Haar 测度，令
$$
        F_Y(p)=\int \exp\big(i\operatorname{tr}
                             Y^t\sqrt{\mathcal P(p)}\,O\big)\,dO .
$$
上式 $\mathcal P(p)$ 指由物理三动量构成的实对称矩阵。为避免重复，以下记为 $A_p$。$F_Y$ 符合 (3)。直接证明取 $C=Y^t A_p Y$。两个行列式分支各为
$J_0(\sqrt{\operatorname{tr}C\pm2\sqrt{\det C}})$，取平均。确实在单个分支用转角作参数，迹是 $\cos\theta,\sin\theta$ 的线性组合，其两系数平方和就是所列数值，两符号可交换。按 $J_0$ 的偶次幂级数平均，消去 $\sqrt{\det C}$ 奇幂，在每个紧集绝对收敛，且有上述平方根增长。正锥模至多一。负锥读成实正平均
$$
       F_Y(-p)=\int\exp\big(-\operatorname{tr}
                             Y^t\sqrt{A_p}\,O\big)\,dO .
$$
单位能量锥紧集上，$R^{-1/2}\log F_Y(-Rp)$ 一致趋于
$\operatorname{tr}\sqrt{Y^t A_p Y}$。上盖直接取最大，下盖在一个最大点的固定小邻域积分，连续模和邻域测度可统一。因此由[光端指示 (1)](indicator.md)，
$$
   \boxed{\quad
         \sqrt{q_{F_{tY}v}(n)}
           =\sqrt{q_v(n)}+|t|g_Y(n),\qquad
          g_Y(x)=\tfrac12\sqrt{\operatorname{tr}(Y^t \mathcal P(1,x)Y)} .
          \quad}                                                     \tag{4}
$$
这里在零向 $n$ 取了秩一矩阵的平方根迹。$Y=1$ 时 $F_{tY}$ 恰是两个实 Bessel 核 $J_0(t\sqrt{E\pm M})$ 的平均。若将两个 $J_0$ 同换为 $\cos$，也是同样的整性和负锥最大指数。

## 两种操作用同一根轴取上端

给 $h\in\mathbb R^2$，$K_h=h_1K_1+h_2K_2$ 取 02 约定，$U_t=\exp(itK_h)$ 沿 $h$ 作推进。$U_t^* Q_n U_t$ 是 $Q_{n'}$ 乘实标量
$$
      a_t(n)=\cosh(t|h|)-\sinh(t|h|)\,h\cdot n/|h|.
$$
这是逆推进施于 $(1,n)$ 的时间分量，$h=0$ 时取一。令 $T_t=F_{tY}(p)U_t$。对 $t>0$ 趋零，$Z\le z$ 的输入由 (4) 得输出上谱至多
$$
      z+t C(z)+O(t^2),\qquad
          C(z)=\max_{|n|=1}\{g_Y(n)-z h\cdot n/2\}.                  \tag{5}
$$
余项在 $z$ 正紧段上一致。关键是取最大之前先加两项。

取 $I\Subset(0,\infty)$ 为紧区间，$x$ 的 $Z$ 谱支在 $I$。对大正数 $s$、实 $\xi$，考察
$$
    G_s(\xi)=\langle e^{is\xi Z}x,T_{1/s} e^{is\xi Z}x\rangle
$$
（内积右线性）。按 $\exp(i\omega\xi)$ 计频率，其分布 Fourier 支在
$[-\sup_I C-O(1/s),\infty)$。事实上两谱点 $z_{\rm in},z_{\rm out}$ 的频率是 $s(z_{\rm in}-z_{\rm out})$。把两端 $I$ 细分成长度趋零的区间，按 (5) 对每个输入小区间的上端取界，在每个固定 $s$ 用阶梯相位逼近即可。此处不用两个自伴算子的联合谱。

由 02 的高频极限 (3)，改用 $f(Z)$ 代 $Z$，其中 $f$ 实光滑紧支于正半轴且在 $I$ 邻域等于恒等。在 $G_s$ 中数值不变。固定 $\xi$ 时，
$$
     G_s(\xi)\longrightarrow
         \int e^{i\xi z h\cdot d/2} F_{\xi Y}(v)\,
                                        d\gamma_x(z,d,v),           \tag{6}
$$
$\gamma_x$ 是 $Z,D,V$ 在 $x$ 上的联合谱测度。确实推进生成元除以 $s$、三份物理动量除以 $s^2$，共轭后分别强预解趋向 $\xi Z f'(Z)D_h/2$ 和 $\xi^2 f'(Z)^2 V$。可对 $\xi f$ 用原式。对平移先取三根线性无关的未来因果向量，强交换的缩参后联合酉强收敛，故任一有界连续函数也强收敛，先以紧支逼近并用单向谱尾紧性即可。两个有界算子都强收敛，乘积可取极限。$|G_s|\le\|x\|^2$，所以还有温和分布收敛。

(6) 右侧是**正测度**的 Fourier 表示。给定 $(z,d,v)$，频率在 $O(2)$ 上按
$$
           z h\cdot d/2+\operatorname{tr}Y^t\sqrt{\mathcal P(v)}\,O
$$
取像。它的下端为 $z h\cdot d/2-\operatorname{tr}\sqrt{Y^t p(v)Y}$。Haar 测度有满支撑，且没有不同谱点间的有号抵消。故这个下端几乎处处不小于 $-\sup_I C$。用可数小区间将 $I$ 缩到谱点，再按可数稠密的 $Y,h$ 取连续延拓，得到同时成立的
$$
           \operatorname{tr}\sqrt{Y^t A Y}\le
               \max_{|n|=1}\{g_Y(n)+(Z/2)h\cdot(D-n)\}.             \tag{7}
$$

## 消去推进

先取 $Y$ 可逆，$g_Y$ 在闭单位盘上为光滑凹函数。取 $h=2\nabla g_Y(D)/Z$，切平面上盖使 (7) 至多 $g_Y(D)$。这是逐谱点优化，不是把任意可测推进代入物理群。$Z>0$ 且 (7) 同时对所有常参数成立。取一般实矩阵极限得到
$$
         \sup_{O\in O(2)}\operatorname{tr}Y^t\sqrt A\,O
               \le \tfrac12\sqrt{\operatorname{tr}(Y^t B Y)} .
$$
令 $Y$ 的列均在 $B$ 的核内，知 $\operatorname{Ran} A\subset\operatorname{Ran}B$。再用 $O=1,\ Y=B^\dagger\sqrt A$ 即得 (1)。对 $|D|<1$ 直接代入 $B^{-1}$，对 $|D|=1$ 用 $B$ 为秩一投影，证 (2)。

[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[whole]: ../../20261211-ising-kac-fold/mellin/whole.md
