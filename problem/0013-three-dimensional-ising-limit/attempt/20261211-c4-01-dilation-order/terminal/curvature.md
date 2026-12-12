# 同心两窗相遇时的首根曲率和间距

本端 `ising-c4-01`。条件推导。使用 t13v [相对投影 (1)][relative]、t13s [磁荷 (3)][charge]与[全尺度幂][power]、t13w [远腿严格界 (1)][ray]及[单根传递][simple]。以下恒等式只在单条实际切线上计算，未假设尺度律；将所有实际切线各自的尺度律升到 C 时才用 [c4-07 消漂候选][drift]。**所需的曲率上盖尚未证明。**

## 两窗和共同伸缩

在任一实际切线 $X$ 的单位距二点为一的单位下，固定两枚非负非零实光滑紧支窗 $f,\psi$，允许同心且互相重叠。记 $h_r(x)=r^{-3}h(x/r)$，$F_X(h)$ 是首根倒数。给定 $r\to\infty$，置
$$
 \begin{aligned}
    g &= g_X(r)=\sqrt{K_X(r)},\qquad Y=X(r\,\cdot)/g ,\\
    A_s&=X(f_{e^s})/F_X(f),\qquad
    B_s=Y(\psi_{e^s})/F_Y(\psi)
           =X(\psi_{r e^s})/F_X(\psi_r),\\
    W_s&=A_s+B_s .
 \end{aligned}
$$
两枚分母都在 $s=0$ 定好，此后求导不动。记 $y_1(s),y_2(s)$ 为 $W_s$ 的前两枚正特征根，$L(s)=-\log y_1(s)$。两单窗各自在 $s=0$ 的首根均为一，记
$$
   \delta_A=-\left.\frac d{ds}\log F_X(f_{e^s})\right|_{s=0},
          \qquad
   \delta_B=-\left.\frac d{ds}\log F_Y(\psi_{e^s})\right|_{s=0} .
$$
$\delta_B$ 允许随 $r$ 变化。则对规范化紧切线集一致有
$$
 \boxed{\quad
          \log\frac{y_2(0)}{y_1(0)}\asymp\sqrt g,\qquad
          \log\frac{y_2(0)}{y_1(0)}\,L''(0)
                 =\frac{(\delta_A-\delta_B)^2}{2}+o(1).
       \quad}                                                       \tag{1}
$$
更精确的根展开见 (6)–(7)。共同伸缩下的二阶导数可以从零点附近的实特征函数及其一、二阶导数读出。这里 $\sqrt g=K_X(r)^{1/4}$。

## 对重叠窗的交叉项保留首个系数

取光滑紧支非负概率窗 $\phi$ 固定。对 $t,s$ 的有界实区间，写
$$
 \begin{aligned}
         M_A(t,s)&=E\cos(t A_s),\qquad
             H_A(t,s)=\mathcal L_X(\sin(t A_s)),\\
         M_B(t,s)&=E\cos(t B_s),\qquad
             N_B(t,s)=E[Y(\phi_{1/r})\sin(t B_s)] .
 \end{aligned}
$$
这里 $Y(\phi_{1/r})=X(\phi)/g$，$\mathcal L_X(X(h))=\int h$。存在 $\eta>0$ 使
$$
   \boxed{\quad
      E\cos(t W_s)=M_A(t,s)M_B(t,s)
                -g H_A(t,s)N_B(t,s)+O(g r^{-\eta}).
        \quad}                                                      \tag{2}
$$
这比[同心估计 (6)](nested.md)多保留了首个系数。$N_B$ 的单独磁腿越来越尖，但只与固定光滑读数配对。

先把大窗 $B_s$ 在半径 $r^{1/2}$ 内截去，记所得为 $B_s^{\rm out}$。在 $Y$ 单位下被截的窗支撑半径 $r^{-1/2}$，振幅一致有界，按二点幂上盖
$$
        \|B_s-B_s^{\rm out}\|_2
                         \le C r^{-(3-\beta)/2},\qquad\beta<3/4 .
$$
这对 $M_B$、左侧及 $g N_B=E[X(\phi)\sin(t B_s)]$ 的误差都可用。因 $g\ge c r^{-\beta}$，它们均为 $O(g r^{-\eta})$。硬截断可以先在薄层磨光再取极限。

为处理外窗，取 $V$ 为 $\cos(t A_s)$ 或 $\sin(t A_s)$。在准备用的格极限上，$V$ 只读固定物理盒内自旋，各近似量按 $X$ 的场单位换算。记 $\ell$ 为原格磁荷，令 $U_R$ 为 $X(\phi)$ 的格近似，$u_R$ 为格胞单位。使格上的 $\phi$ 权精确和为一，故 $\ell(U_R)=u_R$。于是
$$
          V_0=V-E V-\frac{\ell(V)}{u_R}U_R
$$
的原格磁荷为零，且一次范数有统一上盖。取一个半径 $r^{1/2}/2$ 的分隔面。在原格操作时所有物理半径还要乘 $R$。令 $Z_0,Z_1$ 为 $V_0,u_R\sigma_0$ 条件到分隔面的均值。[相对投影 (1)][relative]使
$$
                    C r^{-\gamma/2} Z_1\pm Z_0
$$
在分隔面自旋上递增，$\gamma>0$ 可缩小；这里使用了 $u_R g_{O(R)}$ 的正下界。对外窗的任一三角分量 $G$，$|t|B_s^{\rm out}\pm G$ 也递增。用 FKG 合并四种符号，最近邻 Markov 性去掉分隔面，得
$$
     |\operatorname{Cov}(V_0,G)|
        \le C |t| r^{-\gamma/2}
                    \operatorname{Cov}(u_R\sigma_0,B_s^{\rm out}) .
$$
格极限后右端至多 $C r^{-\gamma/2}g$，因为零点到大窗的二点积分在 $Y$ 单位下有界。固定 $r$ 时外窗与该点分离，二点传递直接使用。$\ell(V)/u_R$ 的极限在余弦时为零，正弦时为 $H_A$。传回去并恢复被挖的内窗，得
$$
 \begin{aligned}
    E\cos(t A_s)\cos(t B_s)&= M_A M_B+O(g r^{-\eta}),\\
    E\sin(t A_s)\sin(t B_s)&= g H_A N_B+O(g r^{-\eta}).
 \end{aligned}
$$
由此得 (2)，没有要求大窗本来就在小窗之外。

## 系数与根的局部极限

$M_A,M_B,H_A$ 及其固定阶 $t,s$ 导数有共同上界，来自固定光滑窗紧族上的 Wick 指数矩和局部泛函上盖。对 $N_B$ 也成立。将正弦和所需导数按零场磁矩展开，每项对一枚尖窗 $Y(\phi_{1/r})$ 用一次配对，与其配对的其它窗均有统一支撑和振幅，二点在固定盒有统一行和上盖。余下的配对按 Wick 求和。因此 $N_B$ 的上盖不必支付尖窗本身的标准差。$E\cos(t W_s)$ 的任意固定阶导数由两组窗各自在自己单位下的矩界和 Hölder 控制，同样一致。

记
$$
      d_A=-\partial_t M_A(1,0),\qquad
      d_B=-\partial_t M_B(1,0),\qquad
      \Lambda_r=\frac{H_A(1,0)\,N_B(1,0)}{d_A d_B}.
$$
则
$$
                       0<c\le d_A,d_B,\Lambda_r\le C<\infty .       \tag{3}
$$
单根给两枚正斜率。用[远腿严格界 (1)][ray]于各自首根，取沿 $f/F_X(f)$ 的导数给 $H_A(1,0)>0$ 的统一下界。对于 $Y$ 层，在同一物理盒内取试验腿 $\phi_{1/r}$，该稿给
$$
                H_B(1,0)\,N_B(1,0)\ge c\int\phi_{1/r}=c ,
$$
其中 $H_B$ 采用 $Y$ 层磁荷。$H_B(1,0)$ 正且有一致上界，所以 (3) 得证。

取 $t=1+\sqrt g\,z,\ s=\sqrt g\,u$。定义
$$
          P_r(z,u)=\frac{E\cos((1+\sqrt g\,z)W_{\sqrt g\,u})}
                              {g d_A d_B}.
$$
在每个固定实紧矩形上成立
$$
       P_r(z,u)= (z-\delta_A u)(z-\delta_B u)
                              -\Lambda_r+o_{C^2}(1).                \tag{4}
$$
事实上单窗在 $s$ 方向的根导数为 $\delta_A,\delta_B$，故两单窗一次项分别为 $-d_A\sqrt g(z-\delta_A u)$ 和 $-d_B\sqrt g(z-\delta_B u)$。用 (2) 及系数的一致导数界即得函数值版本。对余项的三阶导数，在新变量上直接由 $P_r$ 的定义和上述统一三阶上界控制为 $O(\sqrt g)$。因此在稍大的紧矩形上先用函数值误差，再用二阶实差商和三阶 Taylor 余项，得到一、二阶误差趋零。没有对相对投影的误差直接求导。

固定 $u$ 的任意紧区间，式 (4) 右侧二次多项式两根为
$$
               z_\pm(u)=\frac{\delta_A+\delta_B}{2}u
                    \ \pm\
                    \sqrt{\Lambda_r+\tfrac14(\delta_A-\delta_B)^2u^2}.
                                                                    \tag{5}
$$
它们与斜率由 (3) 一致分离，且参数有界。隐函数和 (4) 给两支实际根，归一后与 $z_\pm$ 的差在 $C^2$ 趋零。它们是前两根。确实，在新变量固定大紧区间内，二阶导数一致正，至多两根。其左侧直到 $t=0$，两单窗都还在首根前，而且各有 $M\ge c\min(1,\text{到本根距离})$。因此只要新变量左界取充分大的负常数，乘积在余下区间大于 $C g$，可盖住 (2) 的交叉项，故没有更早的根。于是
$$
       \frac{y_1(\sqrt g\,u)-1}{\sqrt g}
                              =z_-(u)+o_{C^2}(1),\qquad
       \frac{y_2(\sqrt g\,u)-1}{\sqrt g}
                              =z_+(u)+o_{C^2}(1).
                                                                    \tag{6}
$$
在零处代入并微分，
$$
  \log\frac{y_2(0)}{y_1(0)}
                   =2\sqrt{g\Lambda_r}+o(\sqrt g),\qquad
  \sqrt g\, L''(0)=
       \frac{(\delta_A-\delta_B)^2}{4\sqrt{\Lambda_r}}+o(1).
                                                                    \tag{7}
$$
这就得到 (1)。

## 不定常必有一枚同心窗产生大正曲率

以下可要求 $f,\psi$ 均为[对称窗](nested.md#结论)，尤其可用[镜面稿 (7)、(10)](../motion/mirror.md)。先固定任意一枚这样的 $\psi$。若有非尺度协变的实际切线，则在某条固定的实际切线 $X$ 上可取两枚固定对称窗 $f_1,f_2$，使
$$
       \delta_{A_1}\ne\delta_{A_2}.
$$
确实，按[对称窗识别](nested.md#对称窗的首根比能识别全律)，某两窗的首根比沿一条实际伸缩轨道不恒定。由单根光滑性，在某点一阶导数非零。将该点作为 $X$ 即可，不要求原先轨道上的每一点都检测成功。

对任意充分大 $r$，$B_s$ 仍是同一枚大窗，从 $f_1,f_2$ 中至少可取一枚使 $|\delta_A-\delta_B|$ 有统一正下界，故
$$
       \boxed{\quad
        \max_{i=1,2} L_i''(0)
                    \ge c/\sqrt{g_X(r)}
                    \ge c' r^{\alpha/2},\qquad
                  \alpha/2>1/4 .
       \quad}                                                       \tag{8}
$$
这里 $\alpha>1/2$ 是滑动幂下指数。若每条切线都有自身尺度律，共同伸缩只乘一次幂，$L''(0)=0$ 恒成立。故在 [c4-07 排除慢漂移][drift]的条件下，对每个 $f$ 有 $L''(0)=o(r^{1/4})$ 的单侧上盖就足以推出 C。还可只沿每两枚 $f_i$ 的共同一列 $r\to\infty$ 检验，或用 (1) 直接检验乘积趋零。

## 原格读取

不必先知道极限 $X$。令 $F_R$ 为[换序稿](switch.md)的原格首根倒数。在 $R$ 上以 $F_R(f),F_R(\psi_r)$ 固定分母，随后只把两窗共同推前 $e^s$。在所给 $R$ 的题面零场自由态取该和的前两根及 $L_R(s)=-\log y_{R,1}(s)$。先固定 $r$，沿任意实现 $X$ 的列，单窗首根、和的两枚根、$L_R''(0)$ 均趋向相应的切线值。固定窗的所有正根都单纯用[任意排名单根][rank]；若只取充分大 $r$，也可用 (6) 所给两枚单根。特征函数连同所需 $s,t$ 导数由混合矩、Wick 和固定有限组测试 $f,\partial_s f,\partial_s^2 f$ 的收敛传递，再用隐函数求导即可。直接格站采样时在每个 $R$ 仅有限项，紧支光滑的边缘也可求导。所用 $R$ 列可对所有固定 $r$ 共用。

因此 (8) 可在原格的 $\limsup_{R\to\infty}\max_i L_{R,i}''(0)$ 上读取。这里不把 $r$ 取成 $R$ 的函数，也没有从正窗首根凸性得到这个二阶导数的上盖。

[relative]: ../../20261211-ising-kac-fold/extremal/order.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[ray]: ../../20261211-scale-rigidity/zero/remote.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[rank]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[zero]: ../../20261211-tangent-uniqueness/field/first-zero.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
