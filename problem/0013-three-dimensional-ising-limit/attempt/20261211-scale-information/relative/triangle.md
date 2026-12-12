# 非零泄漏迫使奇偏振严格失去长度

ising-04，Lacia。采用[径向距离 (1)–(6)](radial.md)、06 [三变量对称式 (1)–(3)](../../20261211-c4-06-exterior-response/scalar/triple.md)、07 [混合二重对易子 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)、[单侧二次截断 (2)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md)、08 [尾项](../../20261211-ising-c4-08-even-spectrum/tail.md)与各自候选输入。仍限题定三维临界 Ising 的**伸缩不变概率**及相应增广网。未假设 $Cd=0$。

## 结论

沿用径向稿的 $d,c,B,\delta$，另置 $\sigma=\sqrt{\pi/2}$，$\mathcal S,\mathcal C$ 为半轴归一正弦、余弦变换，
$$
   W=J_w\mathcal S,\qquad T=J_t\mathcal C,\qquad
   J=\mathsf M S,\qquad
   \mathcal V=\operatorname{Dom}\mathsf M,\quad
   \mathcal D=\{z\in\mathcal V:Jz\in\mathcal V^*\}.
$$
$S$ 表静止自旋，$\mathcal V$ 带质量一阶图范数。内部位置测度记为 $\mu$，$G(g)=\mu(g)$。有下列条件结论。
$$
 \boxed{\qquad
       d\ne0\quad\Longrightarrow\quad
          \delta=4F(1,0,1)>0,\qquad
                 \|\Lambda Z_{1,w}\|^2<\pi D/8 .
       \qquad}                                                      \tag{1}
$$
即 06 [余项上盖 (5) 后](../../20261211-c4-06-exterior-response/scalar/residue.md#一个单边上盖)的零端在泄漏非零时不能取到。关键是在两枚奇偏振之间只撤掉**一枚**二次截断，反向移动旋转后恢复下三角压缩。此时三变量对称性给三条必须同时相容的一次差式。未排除 $\delta>0$ 的分支。

## 剪切的两种传递

若 $\delta=0$，则由[径向距离 (6)](radial.md)及 02 [接触长度式 (3)](../../20261211-ising-c4-02-entropy/contact.md)，有固定角向量 $b$ 使
$$
     W f(\lambda)=b f(\lambda),\qquad
     Z_{x,w}(\lambda)=\sigma x e^{-x\lambda} b,\quad
     Z_{x,t}(\lambda)=c/\lambda-\sigma x (T e_x)(\lambda)
                         \quad(x>0),                               \tag{2}
$$
其中 $e_x(r)=e^{-xr}$，$t,w$ 分别指横反射偶、奇投影。首式先对全部 $e_x$ 成立，再用 Laplace 唯一性给出的稠密性和有界性。偶行直接来自 $v_x$ 的质量分式和余弦变换，未将 $c/\lambda$ 当成普通波。另有
$$
 (T h)(\lambda)=\frac{d}{\lambda}\int_0^R h(r)dr\quad
                   (\lambda>R,\quad\operatorname{supp}h\subset(0,R)).
                                                                    \tag{3}
$$
这正是 08 [径向稿 (2) 之前](../../20261211-ising-c4-08-even-spectrum/radial.md#内部长度)的尾公式。$c=\sigma d$。

## 只撤去一个二次位置权

以下始终假设 $\delta=0$。给定实光滑紧支奇剖面 $g$，记 $G=G(g)$，
$$
       k_R(x)=x^2\chi(x/R),\qquad K_R=G(k_R),
$$
$\chi$ 为实偶光滑紧支截断，在原点邻域恒为一。取两枚实指数有限和 $f,h$，指数参数严格正，并都在零点取零。置 $u=W f,\ v=W h$。由正弦变换，$u,v$ 属于 $\operatorname{Dom}J\cap\mathcal V$，且
$$
                  J W f=\pm2i\, T f' .
$$
确实 $J J_w=\pm2i J_t M$，$M$ 为输入质量变量，$M\mathcal S f=\mathcal C f'$ 由零端条件得到。由 (2)，$\kappa u=W(\lambda^2 f)$，$\kappa=\Lambda^2$，故 $\kappa u$ 也在同一域，$v$ 同理。

对每个固定 $R$ 有 $Gu,Gv,K_R u,K_R v\in\mathcal D$。确实 $W e_p$ 为 $(Z_p-Z_{-p})/(2\sigma p)$，所乘剖面均在零点取零，07 端[单次读数的图结论](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)或[转动界 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md#参数导数的消去)的 Fourier 叠加即给出该断言。可对 $u,v$ 用 07 端的混合公式 (5) 并移槽，得
$$
 \begin{aligned}
    &\langle Gu,J K_R v\rangle+\langle J K_R u,Gv\rangle
       -\langle Ju,G K_R v\rangle-\langle G K_R u,Jv\rangle
                       =\langle u,\mathcal B(g,k_R)v\rangle,\\
    &\mathcal B(g,k)=G(xg' k'-(g k)')+G(g')G(k)+G(k')G(g).
 \end{aligned}                                                       \tag{4a}
$$
$J K_R$ 项先按 $\mathcal V^*,\mathcal V$ 配对。$G$ 固定，故将这两项的 $J$ 移到 $Gu,Gv$ 上。$K_R u\to\kappa u$ 于 $\mathcal V$，同样适用于 $v$。具体看每个 $Z_p$，用 07 单侧截断稿 (2)–(3) 和固定 $p$ 的伸缩，两个截断差的质量图范数平方至多为
$$
                   C_p\int_{|x|\gtrsim\min(R,L)}
                             x^2\,d\langle Z_p,\mu(dx) Z_p\rangle
                        = O_p(1/\min(R,L)).
$$
普通极限由 $\kappa Z_p$ 的平方可积性和支配收敛识别。右侧的乘积项也能传递，因 $K_R v$ 已强收敛，$G(k_R')$ 在各个长度纤维上强趋于零且范数至多 $C\lambda$，用位置质心为零和二阶矩。另一项只用 $g$ 的紧支撑。于是可以在极限后将 $J$ **移回** $\kappa u,\kappa v$ 上，由这两个向量的算子域保证。得到
$$
   \langle Gu,J\kappa v\rangle+\langle J\kappa u,Gv\rangle
        -\langle Ju,G\kappa v\rangle-\langle G\kappa u,Jv\rangle
         =\langle u,(G(x^2g'-2xg)+G(g')\kappa)v\rangle .             \tag{4b}
$$
这一步既不需要 $J K_R u$ 一致有界，也不需要对一般向量作真长度截断后的转动域断言。

(4b) 现在可用于任意实 $f,h\in C_c^\infty(0,\infty)$，因为只需在
$\|f\|_{H^1}+\|\lambda^2 f\|_{H^1}$ 逼近。将 $f(\lambda)$ 写成 $e^{-\lambda}(1-e^{-\lambda})a(e^{-\lambda})$，$a$ 光滑紧支于 $(0,1)$，在 $[0,1]$ 上连同一次导数用多项式逼近即可。并没有将 $G W f$ 在 $\mathcal D$ 图中逼近。

令 $f$ 在 $(0,L)$ 紧支，$h$ 在 $(L,\infty)$ 紧支。$J W f$ 和 $J\kappa W f$ 均支在 $\lambda\le L$，由 (3) 对 $f',(\lambda^2 f)'$ 的零积分得到。又 $G$ 保持真长度，故 (4b) 的第二、三项及右端均为零。写 $A_g(f,h)=\langle G W f,J W h\rangle$，遂有
$$
                   A_g(f,\lambda^2 h)=A_g(\lambda^2 f,h).
$$
将 $h$ 换成 $\lambda^{-2} h$ 并迭代 $n$ 次，右侧由
$2D\|g\|_\infty\|\lambda^{2n}f\|\|(\lambda^{-2n}h)'\|$
上盖，按支撑间隙指数趋零。故 $A_g(f,h)=0$。因 $h'$ 在 $(L,\infty)$ 的普通二次空间内张成稠密子空间，得到 $W^* G T$ 在此切口的上三角交叉项为零。这里用到零化子分布导数为零而常数在无限半轴上不能平方可积。

以下写 $\nu(y)=I-G(e^{iyx})$，$y>0$ 是动量，$x$ 在这份剖面中是位置。用于奇偶之间的配对只留 $\pm i\sin(yx)$，由实奇光滑紧支剖面的常数倍强逼近。因此
$$
   \mathbf1_{(0,L)}\,W^*\nu(y)T\,\mathbf1_{(L,\infty)}=0
                         \qquad(L>0).                               \tag{4}
$$

## 下三角压缩

写 $D_y(\lambda)=\langle b,\nu(y)d\rangle_{\mathcal N}$，其中 $\nu(y)$ 在长为 $\lambda$ 的纤维上取值。$D_y$ 有界且原点处为 $O_y(\lambda^2)$，由质心零和二阶矩。存在有界标量函数 $k_y$ 使
$$
     (W^*\nu(y)T h)(\lambda)=
           k_y(\lambda)h(\lambda)+
                \frac{D_y(\lambda)}{\lambda}\int_0^\lambda h(r)dr .
                                                                    \tag{5}
$$
确实后一积分是有界乘子乘半轴 Hardy 平均，二次空间有界性直接由 $\int_0^1 h(s\lambda)ds$ 和 Minkowski 得到。扣去这一项，按 (3)、(4) 剩余算子对任意 $R$ 在切口两侧的交叉项都是零。因此它与全部半轴位置投影对易，只能是乘法。也可取它在 $\mathbf1_{(0,n)}$ 上的输出，在各 $(0,n)$ 相容拼接，算子范数给出所需的几乎处处上界。

对 $x,z,y>0$ 置
$$
  C_y(x,z)=\langle Z_{x,w},\nu(y) Z_{z,t}\rangle,\qquad
  A_y(s)=\sigma^2\int_0^\infty e^{-s\lambda}D_y(\lambda)\,\frac{d\lambda}{\lambda}.
$$
由 (2)、(5) 给
$$
        C_y(x,z)=x A_y(x+z)
              -\sigma^2 xz\int_0^\infty e^{-(x+z)\lambda}k_y(\lambda)d\lambda .
                                                                    \tag{6}
$$
其中 $(1-e^{-z\lambda})/(z\lambda)$ 来自 Hardy 平均，原来的 $c/\lambda$ 贡献留下 $e^{-z\lambda}$。式子也给 $C_y(x,0)=x A_y(x)$。

## 三份差式

用 06 的 $Q(x,y,z)=\langle Z_x,\nu(y)Z_{-z}\rangle$ 与全对称 $F$，在三个槽不同时为零处有
$$
   Q(x,y,z)=Q_0(x,y,z)+y^2(x+z-y)^2 F(x,y,z).
$$
第二槽固定时 $Q_0$ 只依赖第一、三槽的绝对值及其乘积的符号，并在第三槽为零时消失。所有 $Q$ 是实数，故 (6) 亦为实数，因为它是 $Q$ 的四项线性组合。用 $\nu(y)^*=\nu(-y)$ 和横反射可得
$$
 \begin{split}
    Q(x,y,-z)-Q(-x,y,z)
      &=2(C_y(x,z)-C_y(z,x))=2(x-z) A_y(x+z),\\
    Q(s,y,0)-Q(-s,y,0)&=2s A_y(s).
 \end{split}                                                         \tag{7}
$$
这里第一行混合的转置项有负号，来自 $Z_{z,w}$ 受反射变号。设 $s=x+z$。由[径向距离 (6) 后](radial.md#两个偏振)的 $P_-=P_+$ 和齐次性，
$$
            (s+y)^2 F(s,y,0)=(s-y)^2 F(s,-y,0).
$$
所以 (7) 次行除以 $s y^2$ 等于
$$
    -8y\,(s^2+y^2)(s+y)^{-2} F(s,-y,0) .
$$

固定 $l=x+y+z$，记 $u_x=l-2x$，另两项同样定义，$B_z=F(x,y,-z)$，$B_x,B_y$ 取相应置换。令
$$
        G_l(y)=\big((l-y)^2+y^2\big)F(l-y,-y,0)/l^2 .
$$
将上式代入 (7) 第一行并消去 $Q_0$ 得
$$
         u_x^2 B_z-u_z^2 B_x=-8y(x-z)G_l(y).
$$
乘 $u_y^2$ 后取三次循环和，左侧严格为零。故 $h(y)=y(l-2y)^2G_l(y)$ 满足
$$
     (x-z)h(y)+(y-x)h(z)+(z-y)h(x)=0
                               \quad(x,y,z>0,\ x+y+z=l).            \tag{8}
$$

函数 $h$ 在 $(0,l)$ 实解析。确实由 06 三变量式 (2)，对正 $s,y$ 有
$$
   \langle\Lambda Z_s,\Lambda Z_y\rangle=
         2\pi D sy/(s+y)^3+2(s-y)^2 F(s,-y,0).
                                                                    \tag{9}
$$
左侧在两正参数处实解析，见 06 [实核 (3)–(4)](../../20261211-c4-06-exterior-response/scalar/residue.md#余项的两个实核)，对角也可由连续性去奇。现沿
$(x,y,z)=(l/3,l/3,l/3)+t(1,2,-3)$
使用 (8)，比较 $t^{n+1}$ 的系数。除去总负号，$n$ 阶 Taylor 系数的乘子是
$$
                5-4\cdot 2^n-(-3)^n .
$$
只在 $n=0,1,3$ 为零。对奇数 $n\ge5$ 用 $3^n>4\cdot 2^n$；正偶数直接取符号。于是 $h$ 是次数至多三的多项式。它在 $y=0$ 连续取零，且在 $l/2$ 至少二重消失。故 $G_l$ 为常数，在零端为 $B/l^3$。还原得
$$
          \boxed{\qquad F(s,-y,0)=
                    \frac{B}{(s+y)(s^2+y^2)}\qquad(s,y>0).\qquad}   \tag{10}
$$

## 非实点的矛盾

取 $s=e^{t/2},\,y=e^{-t/2}$。(9) 的左侧可全纯延拓到 $|\Im t|<\pi$。确实对 $\Re p>0$，$\Lambda Z_p$ 的两份参考输入按 (2) 所引长度式可取 $(r^{-1}+p)e^{-pr},p e^{-pr}$ 乘 $\sigma$。乘参考长度 $r$ 后在 $L^2(dr)$ 全纯；由截锥支撑比较，乘真实长度后的输出在普通空间也全纯。近零可先截走参考短段，按此界在各紧子集一致撤去。故第一槽用 $\bar s$、第二槽用 $y$，给出所需延拓。

而 (10) 代入的 (9) 右侧在 $t=i\pi/2$ 有真极点，只要 $B>0$，因为此时 $s^2+y^2=0$，$s-y$ 与 $s+y$ 均不为零。实轴的恒等和全纯唯一性遂给 $B=0$，与 $d\ne0$ 矛盾。这里 $B>0$ 也可由 08 [径向式 (2)](../../20261211-ising-c4-08-even-spectrum/radial.md) 和单位二阶矩下正的一阶绝对矩直接判定。证得 (1)。

**剩余。** 仅有 $d\ne0$ 时必有严格偏振差。若 $\delta>0$，(2) 的第一式失效，$\kappa W f$ 也没有已知的转动图上盖，故 (4b) 至 (4) 不能原样使用。未由此消去 $d$ 或推出完整 C。
