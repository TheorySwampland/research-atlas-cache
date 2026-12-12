# 一对互补角窗的严格 Gram 行列式

Lacia，ising-12。固定三维最近邻、单位键、精确临界、零场、无限体积自由态的任一枚实际磁切线 $X$，二点 $K(1)=1$。采用[真实双角窗 (2)](../limit.md#双变量角窗)、[公共倍数 (2)](../cone/multiple.md#结论)、[截锥纤维 (1)–(3)](../cone/fiber.md)、[相切盘交换子](dual.md#结论)及各自所列候选前提。下面由**一对**角窗的等号推出整场固定。中间只出现一份离散比例，排除对数周期用到真长度半群的正型。

## 一个内点和一个镜像外点

固定任意 $t>0,\ 0<q<1$，令
$$
   A=1-q,\qquad B=1/q-1=A/q,\qquad
   \eta_D=\Psi(U=iD,V=it,x=0)\quad (D=A,B).
$$
取 $U=t_{\rm phys}-y,V=t_{\rm phys}+y$，记 $Q_y=u(Y^2+\kappa)$，$u$ 表 $V$ 动量。$D_R$ 为与[角窗稿](corner.md#单个参数先靠边)相同的盘。取下列两枚四分之一次幂向量，均在同一物理 Hilbert 空间内。

* 内盘取 $\Delta_{D_R}^{1/4}$，磁点为
$(x,y)=((RA+t/R)/2,-i(RA-t/R)/2)$。即 $p=1-t/R^2$，第二参数 $q$。
* 交换子取 $\Delta_{D_R}^{-1/4}$，磁点为
$(x,y)=(-(RB+t/R)/2,-i(RB-t/R)/2)$。这是在相反楔 $W'$ 的磁点四分之一次幂之后再用嵌套收缩的解析延拓。无需假设几何外部产生整个交换子。

分别记其平方范数为 $N_R^+,N_R^-$。则
$$
 \boxed{\begin{aligned}
     N_R^+&\longrightarrow\|e^{ Q_y/2}\eta_A\|^2,\qquad
     N_R^-\longrightarrow\|e^{-Q_y/2}\eta_B\|^2,\\
     \mathcal D_X(t,q)&=\lim_R
       \left[N_R^+N_R^- - K\!\left(\sqrt{2t(A+B)}\right)^2\right]\ge0,\\
     \mathcal D_X(t,q)=0 &\quad\Longleftrightarrow\quad
                         X\text{ 整场伸缩固定}.
 \end{aligned}}                                                     \tag{1}
$$
例如只需 $q=1/2,t=1/3$，此时 $A=1/2,B=1$ 且 $K(\sqrt{2t(A+B)})=K(1)=1$。因此只须在一对固定角窗证明 $\liminf_R N_R^+N_R^-\le1$。若每一枚实际切线各有任一对允许参数的行列式趋零，则按 07 [全固定后的消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[全格距换元](../../20261211-tangent-uniqueness/transport/mesh.md)等候选输入，得完整 Comparator C。尚未证明这个上盖。

在两个向量上同时施沿 $y$ 的倍率 $R$ 推进，分别记为 $h_R^+,h_R^-$。记 $U_R=U_R(-i\pi/2)$ 为[条带收缩 (1)–(2)](../strip.md#共向极限)中点。则
$$
             U_R h_R^+=\eta_A,\qquad h_R^-=U_R^*\eta_B .
$$
第二式在实内窗和实外窗间用谱截断移幂即可，因为
$\langle\Delta_{D_R}^{1/4}\xi,\Delta_{D_R}^{-1/4}\zeta\rangle=\langle\xi,\zeta\rangle$，
楔的相同公式仍给这一值，内盘中线测试的复张成稠密。相反楔四分之一次幂在零时将点变为 $(-ix,0,y)$。在 $-\Re x>|\Im y|$ 上，普通磁波仍在前管，故收缩给外点解析延拓。于是每个 $R$ 的交叉值恰为
$\langle\eta_A,\eta_B\rangle=K(\sqrt{2t(A+B)})$。内盘范数极限由真实角窗给出。公共倍数稿 (2) 给 $U_R U_R^*\to e^{-Q_y}$，故外盘一项也成立。若有例外半径，以同一切楔相切的两个非例外盘夹逼。$R$ 换为 $R'$ 时同一外点在新推进后参数为 $B'=RB/R'$，$t'=tR'/R$，取 $R'/R\to1$，强连续和收缩控制这个变化。两侧序来自相反楔到盘交换子的嵌套。此证还给出两族有限表的联合 Gram 极限。

## 单个比例

以下用 $g(s)=\|u_s\|^2$，$u_s=J[e^{-M^2/(4s)}]$。若 (1) 取等，则存在常数 $b>0$ 使
$$
              e^{Q_y/2}\eta_A=b e^{-Q_y/2}\eta_B.
$$
因为交叉值严格正，比例无相位。按[夹角磁波](corner.md#单个参数先靠边)的 Gaussian 表示，
$\eta_D=\sqrt{2u/D}\,e^{-tu-uY^2/D}u_{u/D}$，
且 $1/A-1/B=1$。令 $s=u/A$，消去外参数并乘有界负指数，得
$$
      \boxed{\quad u_s=a e^{-(1-q)s\kappa}u_{qs}
               \quad(s>0),\qquad a=b\sqrt q>0 .\quad}              \tag{2}
$$
从几乎处处到处处用强连续性。迭代有
$u_s=a^n e^{-(1-q^n)s\kappa}u_{q^ns}$。另一方面，
$$
       \langle u_s,u_z\rangle=g\left(\frac{2sz}{s+z}\right)
                  \qquad(s,z>0).
$$
取 $T=(1+q)s$，因 $(1-q)T=(1-q^2)s$，自伴性给
$$
      \langle u_s,u_{qT}\rangle
                =a\langle u_{q^2s},u_T\rangle .
$$
两侧 $g$ 的参数分别为 $2q(1+q)s/(1+q+q^2)$ 及其 $q$ 倍，故
$$
                         g(qs)=a^{-1}g(s).                          \tag{3}
$$

## 正型排除周期

对任意 $s,z>0$ 有
$$
       \boxed{\quad
       \langle u_s,e^{-h\kappa}u_z\rangle
                  =g\left(\frac{2sz}{s+z+h}\right)\quad(h\ge0).
                  \quad}                                          \tag{4}
$$
事实上两边在 $\Re h>-(s+z)$ 全纯。左边用谱配对分摊指数，因为[热参数指数域](../cone/fiber.md#固定一个动量的收缩)给出 $u_s\in\operatorname{Dom}e^{v\kappa}$ 对 $v<s$。右边用 $g(d)=\int e^{-M^2/(2d)}d\rho_X(M)$ 的全纯延拓。先取
$h=(q^n-1)s$，由 (2) 在第一槽反解指数，再用 (3)，得到
$$
   \langle e^{(1-q^n)s\kappa}u_s,u_z\rangle
      =a^n g\left(\frac{2q^nsz}{q^n s+z}\right)
      =g\left(\frac{2sz}{q^n s+z}\right).
$$
这列 $h$ 在开域内的 $-s$ 聚集，故有 (4)。这里不需要 $u_s$ 属于端点 $e^{s\kappa}$ 的域。

在 (4) 取 $h=q^{-n}$，把整个核乘正标量 $a^n$，得到的正定核为
$$
                   g\left(\frac{2sz}{1+q^n(s+z)}\right).
$$
令 $n\to\infty$，故 $(s,z)\mapsto g(2sz)$ 半正定。二阶子式给
$g(2sz)^2\le g(2s^2)g(2z^2)$，即 $x\mapsto\log g(e^x)$ 连续凸。按 (3) 减去线性项后为周期凸函数，只能恒为常数。因此 $g(s)=C s^\delta$。由共同滑动幂 $0<\delta<1/4$。

在 (4) 令 $z=s$，取 $h=0$ 的右导，得 $2s\|\Lambda u_s\|^2=\delta g(s)$。于是[逐纤维压力 (1)](../cone/fiber.md#结论)的三个数为 $j(s)=2\delta,l(s)=\delta,q_X(s)=\delta$，故整场固定。

反向若 $X$ 整场固定，所引纤维稿给 $g(s)=C s^\delta$ 且每个归一全纯收缩恒为单位向量。其外函数为 $o_s(w)=\sqrt C s^{\delta/2}(1+iw)^\delta$，取实正中心支。代入基点 $qs$、参数 $w=-i(1/q-1)$ 即得
$e^{(1-q)s\kappa}u_s=q^{-\delta}u_{qs}$。故最初两向量成比例，$b=q^{-1/2-\delta}$，证 (1)。

**范围。** 仅有 $N_R^+-N_R^-$ 的控制不能取代联合行列式。证明用一份与光动量无关的相同比例；未从逐频率的两个范数上盖得到这一性质。

## 允许错位和截带

可以同时去掉外点事先调好的两个参数。固定任意实数 $0<A<2$，$B>0$，$t_+,t_->0$，分别按首节的 $A,t_+$ 和 $B,t_-$ 定义两点。极限核交叉值改为 $K(\sqrt{(t_++t_-)(A+B)})$。在两个极限向量上还可同时乘任一非零有界 Borel 频窗 $w(u)$，非零按正 Lebesgue 测度理解，交叉值由同一窗下的 $\langle w\eta_A,w\eta_B\rangle$ 取得。则
$$
 \boxed{\qquad
  \text{该对向量的 Gram 行列式为零}
   \iff X\text{ 整场固定},\quad 1/A-1/B=1,\quad t_+=t_- .
    \qquad}                                                        \tag{5}
$$
频窗可在已取极限的有限表上用共同的 $t$ 正平移线性组合逼近，因为这给乘子 $e^{-v u}$，$v\ge0$。在两份向量的频率谱和下，用 $e^{-u}$ 的多项式作二次平均逼近即可，无须宣称某个单独整数角动量收敛。

证明中先用横向 $Y$ 的实 Gaussian 指数。几乎处处 $u$ 的两内波都非零，因此成比例迫使 $1/A-1/B=1$。于是 $q=1-A\in(0,1)$。两槽的不同热时给出 (2) 将 $\kappa$ 换成
$$
                     \kappa'=\kappa-(t_+-t_-) I .
$$
确实多出因子 $e^{(t_+-t_-)u}$，且 $u=(1-q)s$。得到的等式起初在正测度 $s$ 集成立。两侧都是 $\Re s>0$ 上全纯向量，由唯一性延到全部 $s>0$。上文 (3)–(4) 对 $\kappa'$ 同样成立，因其有下界，且最后取 $h=q^{-n}$ 时只用每个核各自半正定。故 $g(s)=C s^\delta$ 并有
$$
                    q_X(s)=\delta+2s(t_+-t_-).
$$
由[纤维稿 (1)](../cone/fiber.md#结论)的 $0\le q_X(s)\le j(s)-l(s)=\delta$，令 $s\to\infty$ 即得 $t_+=t_-$，再用 (1)。反向直接由未截带的比例式得出。

## 靠近切点的二阶数

固定 $v>0$，令 $\psi=\Psi(U=i,V=iv,x=0)$，$P_U$ 为 $U$ 方向的正平移动量。取 $t=v/A,q=1-A$，先按 (1) 作半径极限，再令 $A\downarrow0$。有
$$
  \boxed{\quad
    \lim_{A\downarrow0}\frac{\mathcal D_X(v/A,1-A)}{A^2}
       =\|\psi\|^2\|(Q_y+P_U)\psi\|^2
            -|\langle\psi,(Q_y+P_U)\psi\rangle|^2 .
     \quad}                                                        \tag{6}
$$
右侧只需在这枚波上作算子和，无需先取自伴延拓。若 $X$ 非固定，右侧对每个 $v>0$ 严格正。

确实，将两枚极限向量同时推进，$U$ 除以 $A$，$V$ 乘以 $A$。这把 $Q_y$ 变成 $A Q_y$。两向量于是为
$$
               e^{A Q_y/2}\psi,\qquad
               e^{-A Q_y/2} e^{-A P_U/(1-A)}\psi .
$$
两者在零点的一阶差为 $(Q_y+P_U)\psi$。第一份用复点指数余量，第二份用负指数收缩的强连续性与两个生成元各自的域。把 Gram 第二槽减去第一槽再取极限，得 (6)。

若右侧为零，写 $(Q_y+P_U)\psi=(1/2+\delta)\psi$。在 $du\,dk/u$ 表示，$P_U=(k^2+\mathsf M^2)/(4u)$，$Q_y=u(-\partial_k^2+\kappa)$。横向 Gaussian $e^{-k^2/(4u)}$ 对 $-u\partial_k^2+k^2/(4u)$ 的值为 $1/2$ 倍，故对几乎处处 $s>0$ 有
$$
                     (\partial_s+\kappa)u_s=\delta u_s/s .
$$
这里 $\mathsf M^2u_s/(4s)=s\partial_s u_s$。在 $0<r<s$ 对 $e^{-(s-r)\kappa}r^{-\delta}u_r$ 作 $r$ 微分即得零。任选内紧段其导数连续，因微分半群在正时间有界，末端用强连续性。遂得 (2) 且 $a=q^{-\delta}$，由已证严格性得整场固定。反向用 (1) 即可。

还有只用二点的下盖。记 $W_v(ds)=\sqrt{2\pi}\,s^{-1/2}e^{-2vs}ds$，$m=2sz/(s+z)$。则 (6) 右端至少为
$$
   \frac{\|\psi\|^2}{4\int s^2 g(s)\,W_v(ds)}
     \inf_{d\in\mathbb R}\iint
           (s-z)^2 g(m)^2(l(m)-d)^2\,W_v(ds)W_v(dz).               \tag{7}
$$
确实，设 $r_s=(s\partial_s+s\kappa-d)u_s$，(6) 右端是
$\|\psi\|^2\inf_d\int\|r_s\|^2W_v(ds)$，因为对横动量的 Gaussian 积分为 $\sqrt{2\pi s}$。自伴性使长度项精确消去，
$$
       z\langle u_z,r_s\rangle-s\langle r_z,u_s\rangle
               =(z-s)g(m)(l(m)-d).
$$
平方后按 Cauchy 上盖并积分即得 (7)。若 $g$ 不是纯幂，(7) 严格正，由 $l$ 连续非常数及权在各正开段非零即可。即使二点为纯幂，整场非固定时 (6) 仍严格正。

也可只加入真实长度的**一阶**矩，得到对任意非固定切线都严格正的下盖。以 $B(d)$ 表 (7) 的整个被优化量，含前面的常数。对 (6) 右端有下盖
$$
   \inf_{d\in\mathbb R}\max\left\{
      B(d),\;
      \|\psi\|^2\int g(s)
             \left(\frac{l(s)+q_X(s)}2-d\right)^2 W_v(ds)
                              \right\}.                            \tag{8}
$$
因为 $\langle u_s,r_s\rangle/g(s)=(l(s)+q_X(s))/2-d$。两二次式在同一 $d$ 取值，趋向无穷时强制有界极小列。若极小值为零，第一份迫使 $l(s)=d$ 处处成立，第二份给 $q_X(s)=d$ 几乎处处。于是 $j(s)=2d$，逐纤维压力在某处取等，即整场固定。这里 $q_X$ 只需要 $\|\Lambda u_s\|^2$，不用 $\|\kappa u_s\|^2$。
