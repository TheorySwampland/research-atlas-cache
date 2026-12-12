# 两枚外标的角向约束与一份非高斯对照场

本页给出一条适用于真实磁场切线的三点约束，再检验一份连续随机场。对照场同时有平移旋转不变性、全阶 GKS、二点反射正性、四点 Wick 上盖与严格缺口、短距离平方自平均。它的协方差含有永久的对数周期，因而不能指望只从这批性质选定幂。它违反下面由实际 Ising 矩阵不等式得到的约束。它不来自本题的最近邻格，也不构成题面唯一性的反例。

## 来自真实 Ising 变量的距离

固定互异的外标 $a,b$。磁场切线的协方差密度写成 $G(x-y)$，记 $g_a(x)=G(a-x)$，$g_b$ 同理。对避开外标的 $x,y$，写 $F(x,y)$ 为全四点矩减 $G(a-b)G(x-y)$。按[近端融合](../higher/power-fusion.md)和[短点平方](../rigidity/square.md)，$F$ 在 $y\to x$ 时趋零。以下取分离矩的连续版本。定义
$$
 \begin{aligned}
  D(x,y)&=g_a(x)g_b(y)+g_b(x)g_a(y)-F(x,y),\\
  d(x,y)^2&=2F(x,y)+2[g_a(x)-g_a(y)][g_b(x)-g_b(y)] .
 \end{aligned}                                                      \tag{1}
$$
则 $d$ 是 Hilbert 空间中的距离，允许不同点距离为零。确实，$D$ 是固定两外标后的负四阶累积量。在任意有限图给其余两槽同一实线性组合，得到非负值，因为它是沿该场方向的 $ab$ 协方差的负二阶导，见 [Ding–Song–Sun 的零场极大性][DSS]。以非负光滑窗逼近前两个点，传至切线，再逼近后两个点。对重合的后两点，短距融合与 $D(x,x)=2g_a(x)g_b(x)$ 保证连续通过。故 $D$ 是半正定核，(1) 恰为它的 Gram 向量差的范数平方。

特别地，在 $x_0$ 附近若有长度 $r_n\downarrow0$、常数 $c_n>0$、$r_n^2=o(c_n)$，使
$$
       F(x_0+r_n u,x_0+r_n v)/c_n\ \longrightarrow\ L(u-v)
$$
对所有固定 $u,v$ 成立，则 $\sqrt{L}$ 是平移不变的伪距离，$L$ 条件负定。这里用到[格上梯度界](plane.md)，它使 (1) 最后一项为 $O(r_n^2)$。若 $L(w)=0$，则必须对每个 $u$ 有 $L(u+w)=L(u)$。这也只需在所测三点上取极限。比如形如 $L(u)=G_*(u)(v_0\cdot u)^2$ 的主项在任意非零 $v_0$ 与严格递减径向 $G_*$ 下都被排除。

## 对照场的协方差与距离

取 $1<p<3/2$、$p<l<2$、充分小 $\epsilon>0$。以下重新使用 $G$ 表示对照场的二点，
$$
        G(x)=|x|^{-p}\exp(\epsilon\cos\log|x|),\qquad
        D_0(x)=G(x)^{-2/l},\quad D_0(0)=0 .
$$
有两项正性。

* $G$ 是正 Yukawa 混合。若 $e^{\epsilon\cos t}=\sum c_n e^{\mathrm i nt}$，则 $rG(r)$ 是密度
$$
        m^{p-2}\sum_{n\in\mathbb Z}
                 \frac{c_n e^{-\mathrm i n\log m}}{\Gamma(p-1-\mathrm i n)}
$$
的 Laplace 变换。常数项为正，其余项绝对和可取到任意小，因 $|c_n|\le C\epsilon^{|n|}/|n|!$ 而逆 Gamma 至多指数增长乘固定幂。这给二点反射正性。
* $D_0$ 条件负定。因此有 Hilbert 空间中的点 $U_x$ 满足 $\|U_x-U_y\|^2=D_0(x-y)$。写 $\alpha=2p/l\in(0,2)$，将 $\exp(-2\epsilon\cos t/l)$ 展成系数 $d_n$。对 $0<\operatorname{Re}z<2$，
$$
   \int_{\mathbb R^3} (1-\cos(k\cdot x))|k|^{-3-z}\,dk
       =A(z)|x|^z,\qquad
   A(z)=\frac{\pi^{3/2}\Gamma(1-z/2)}{(z/2)\,2^z\Gamma((3+z)/2)} .
$$
用 $|k|^{-3-z}$ 的 Gaussian 积分表示，先对 $k$ 积分，再换元即可。故 $D_0$ 是 $1-\cos(k\cdot x)$ 对密度 $|k|^{-3-\alpha}\sum_n d_n e^{-\mathrm i n\log|k|}/A(\alpha+\mathrm i n)$ 的积分。该密度为正，因非恒定项一致小于常数项，仍用 Gamma 比的增长与 $d_n$ 的阶乘衰减。此积分也直接给出 $U_x$ 的实正弦和余弦表示。

## 取余弦并撤去截断

置
$$
       B_t(a)=\frac l2\int_0^t (1-e^{-sa})\,\frac{ds}{s}.
$$
取锚在零点的实中心 Gaussian 场 $\phi_t$，满足
$$
   \tfrac12 E(\phi_t(x)-\phi_t(y))^2=B_t(D_0(x-y)).
$$
可在 $t$ 上取独立增量，因为 $e^{-s\|U_x-U_y\|^2}$ 正定，减去锚点的 Gaussian 值后在 $ds/s$ 上积分得到所需增量。正定性直接展开 $e^{2s\langle U_x,U_y\rangle}$ 即得。每个固定 $t$ 的增量矩给局部连续版本。取独立均匀角 $\theta$，定义
$$
           Y_t(x)=\sqrt2\,e^{B_t(1)/2}\cos(\theta+\phi_t(x)).
$$
均匀角使其平移、旋转、翻号不变。对 $n$ 枚点，令
$$
           K_t(x)=\exp(B_t(1)-B_t(D_0(x))).
$$
直接展开余弦并对 $\theta$ 积分，奇矩为零，偶矩为
$$
 E\prod_{i=1}^n Y_t(x_i)
     =2^{-n/2}\!\!\sum_{\epsilon_i=\pm1,\ \sum_i\epsilon_i=0}
                     \prod_{i<j}K_t(x_i-x_j)^{-\epsilon_i\epsilon_j}. \tag{2}
$$
各阶矩非负。任意两个单项式的协方差也非负。先把均匀角换成方差很大的独立中心 Gaussian 变量。每个单项式都是若干实 Gaussian 线性组合的余弦的正线性组合，而
$$
 \operatorname{Cov}(\cos A,\cos B)=
      e^{-(E A^2+E B^2)/2}\bigl(\cosh E(AB)-1\bigr)\ge0 .
$$
再让该方差趋无穷即可。

当 $x\ne0$，$K_t(x)\to D_0(x)^{-l/2}=G(x)$。为取得共同的测试场实现，等价地把 $\theta+\phi_t(x)$ 在 $t\ge1$ 的增量换成**未减锚点**的平稳 Gaussian 增量，协方差为 $(l/2)e^{-sD_0(x-y)}ds/s$。每个固定 $t$ 的律不变，因为随机公共平移可由独立均匀角吸收。对 $t\ge u\ge1$，此耦合下的交叉二点为
$$
 E Y_t(x)Y_u(y)=K_u(x-y)
       \exp\left(-\frac l4\int_u^t e^{-s}\frac{ds}{s}\right).
$$
$K_u(x)\le\max(1,G(x))$，故每个 Schwartz 测试在 $L^2$ 中收敛，得到随机温和分布 $Y$。最后一项可用一致的二阶 Schwartz 半范数界和 Hermite 基的负阶范数求和验证。

## 各阶矩的可积控制

以下给出 (2) 的统一支配，保证 GKS 和所有磁矩均传给 $Y$。对任一零和标号，令 $r_i=\min(1,\min_{j\ne i}|x_i-x_j|)$。则 (2) 中的单个乘积至多
$$
             C^n(\log(2n))^{ln/4}\prod_i r_i^{-p/2}.               \tag{3}
$$
取对数，除以 $l/2$ 后被积函数为
$$
    -\sum_{i<j}\epsilon_i\epsilon_j e^{-sD_0(x_i-x_j)}-\frac n2e^{-s}
$$
乘 $ds/s$。在 $s\le1$ 用正定性给上盖 $n(1-e^{-s})/2$。在 $s>1$ 令 $a_i=\min_{j\ne i}D_0(x_i-x_j)$，保留 $s a_i\le 4\log(2n)$ 的指标。内部和由保留数的一半上盖。其余项的绝对值至多 $\sum_{i:\,s a_i>4\log(2n)} n e^{-s a_i}$，在 $ds/s$ 上总费用有界。保留数积分后每站最多给 $\frac12\log_+(4\log(2n)/a_i)$，得到 (3)。

对归一化的有界概率密度 $f$，令 $x_i$ 独立服从该密度。$r_i^{-p/2}$ 不超过只取先前各点和只取后续各点所给的两个相应因子的积，空集或距离大于一时因子取一。用 Cauchy 将两种次序分开。给定前 $i-1$ 点，$x_i$ 与它们的最短距离小于 $r$ 的概率至多 $C i r^3$。于是负 $p$ 阶矩至多 $C i^{p/3}$。反复条件化，(3) 右边的积分至多
$$
                   C^n(\log(2n))^{ln/4}(n!)^{p/3}.
$$
常数可依 $f$。实 Schwartz 窗可先以绝对值归一。因 $p/3<1/2$，任一固定测试的矩确定其分布。取极限时 (2) 可逐项换成 $G$，没有对角接触项。

## 四阶缺口与融合

对四个互异点记 $G_{ij}=G(x_i-x_j)$，
$$
        A=G_{12}G_{34},\qquad B=G_{13}G_{24},\qquad C=G_{14}G_{23}.
$$
(2) 的极限给
$$
      S_4=\frac12(AB/C+AC/B+BC/A),\qquad
      S_4-A=\frac A2\frac{(B-C)^2}{BC}+\frac{BC}{2A}\ge |B-C|.       \tag{4}
$$
另外两个置换也成立。还有带严格缺口的 Wick 上盖
$$
                   A+B+C-S_4\asymp\min(A,B,C).
$$
为证，设 $a=1/A\ge b=1/B\ge c=1/C$。由 Hilbert 距离的 Ptolemy 不等式，$a^{1/l}\le b^{1/l}+c^{1/l}$。此处四点只张成有限维仿射空间，Ptolemy 也可把其中一点当反演中心后用三角不等式得到。所以 $\sqrt a-\sqrt b\le (2^{l/2}-1)\sqrt c$，右边系数严格小于一。将缺口乘 $2abc$ 得
$$
     [(\sqrt b+\sqrt c)^2-a]\,[a-(\sqrt b-\sqrt c)^2]\asymp b c.
$$
由此得证，也说明 $Y$ 非高斯。

若 $r=|x_1-x_2|$ 远小于与其余两点间的最小距离，则
$$
       S_4-A\le C_*
           \left(\frac{r |x_3-x_4|}{|x_1-x_3|\,|x_1-x_4|}\right)^{2-p} B .
                                                                    \tag{5}
$$
确实，括号内的量记作 $t$，有 $B\asymp C$，$A/B\asymp t^{-p}$，且 $|\log(B/C)|\le C_*t$。末式在 $x_3,x_4$ 相距小于两条远腿中较短者一半时用 $\log G$ 的二阶导数界，其余时用一阶导数界。代入 (4) 即得。对任意标准光滑紧支磨光及测试窗 $f\in C_c^\infty$，由 (5) 有
$$
  \operatorname{Var}\int f(x)Y_\delta(x)^2\,dx
                         \le C_f\delta^{3-2p}\longrightarrow0 ,
$$
其中 $Y_\delta$ 现在表示 $Y$ 在半径 $\delta$ 的磨光。两中心距离 $s\le C\delta$ 的部分用四点 Wick 及局部可积性上盖。远部只用 (5) 中的 $t\lesssim\delta/s$，积 $B$ 至多 $C s^{-2p}$，积分为 $O(\delta^{3-2p})$，这里用了 $p>1$。

## 被距离约束排除

固定外标 $a,b$，在远离它们处选 $x_0$，使
$$
                v_0=\nabla\log(g_a/g_b)(x_0)\ne0 .
$$
例如取两点中点。以 $x,y$ 为内对，令 $x=x_0+r_n u$、$y=x_0+r_n v$、$r_n=e^{-2\pi n}$。在 (4) 中 $A=G(a-b)G(x-y)$，$B=g_a(x)g_b(y)$，$C=g_a(y)g_b(x)$。对 $u\ne v$ 有
$$
     \frac{F(x,y)}{r_n^{2-p}}\ \longrightarrow\
                    \frac{G(a-b)}2 G(u-v)[v_0\cdot(u-v)]^2 .
$$
第二项 $BC/(2A)$ 的量级是 $r_n^p=o(r_n^{2-p})$。上式极限按零值延至原点。任选非零 $w\perp v_0$，用三个位置 $0,w,v_0+w$。其中第一段距离为零，但另外两段长度不同，因为 $G$ 径向严格递减。因此 (1) 不能成立。

这个对照场比只保留协方差的对数周期例多满足全阶正关联和四点层面的多项约束。它被真实磁场的固定两外标半正定性排除。四点的数值上盖和远近融合本身无法代替该矩阵正性。

[DSS]: https://arxiv.org/abs/2107.09243
