# 有号过零数的二次积分

采用[有号相位 (1)–(3)][phase]、[计数谱 (1)–(6)][count]与[符号面积 (1)–(4)][sign]的候选前提。固定同一实际切线 $X$，沿用 $f,g,g_R,\alpha_i,\beta_j,x_i,y_j,a_i,b_j,K,\tau=\sqrt K$。下文不对 $X$ 作纯幂假设。

## 定义和反向谱

对有号实光滑紧支体窗 $v$ 令
$$
       A(v)=2\int_0^\infty x\, k_X(v/x)\,dx,\qquad
       A_R(u)=A(f-u g_R),\qquad
       A_0(u)=\frac{V_f-u^2 V_g}{2}
                 \quad (V_h=E[X(h)^2]).
$$
$k_X$ 为[有号整数 (2)][phase]。各条非零射线只在零测集遇到配分零点，在这些位置的定义不影响积分。$A$ 奇、单调、对正倍缩放为二次齐次。在正窗上 $A(v)=V_v/2$，见[计数谱][count]的独立线求和。单调性来自正方向每次过零均加一，绝对收敛用一枚罩住 $|v|$ 的正体窗。共同紧支和共同振幅上盖下，窗光滑收敛时可用同一罩窗和 $k_X$ 的局部常值性，支配收敛得连续性。

令 $\rho^f_R$ 为[计数谱][count]中的第一窗作标的反向谱。则
$$
 \boxed{\begin{aligned}
       d\rho^f_R(u)&=2 A_R(u)\,du-u\,d A_R(u),\\
       A_R(u)-A_0(u)
              &=u^2\int_u^\infty t^{-3}\big[d\rho^f_R(t)-V_f\,dt\big] .
 \end{aligned}}                                                     \tag{1}
$$
的确，对任意光滑紧支测试 $\phi$，第一式右侧配对为
$$
     \int A_R(u)(3\phi(u)+u\phi'(u))\,du
      =2\int\!\!\int k_X(f/x-g_R/y)
                          \partial_x[x^3\phi(x/y)]\,dx\,dy/y^2 .
$$
用 $u=x/y$ 得到第二式样的积分。因 $k_X(-g_R/y)\le k_X(f/x-g_R/y)\le k_X(f/x)$，在紧比值带内绝对可积，积分时带上所示导数与权。对每个固定 $y$ 分部，$k$ 关于 $x$ 的导数正是每个根的负单位点质量，得到[计数谱 (4)][count]。第二行将第一行乘 $-u^{-3}$ 并用 $u^{-2}A_R(u)\to -V_g/2$ 即得。$A_R$ 连续，所以端点约定无关。

## 一致的峰形

设 $I\subset(0,\infty)$ 为紧区间，$I'$ 为较大正紧区间，前者在后者内部。写
$$
     c_{ij}=x_i/y_j,\qquad d_{ij}=\beta_j\sqrt{c_{ij}a_i b_j},
     \qquad \Psi_d(s)=s-\operatorname{sign}(s)\sqrt{(s^2-d^2)_+}.
$$
则
$$
  \boxed{\quad
     \sup_{u\in I}\left|
        \frac{A_R(u)-A_0(u)}{\tau}
            -\sum_{c_{ij}\in I'}\frac{2x_i^2}{c_{ij}}\,
                  \Psi_{d_{ij}}\big((u-c_{ij})/\tau\big)
                 \right|\ \longrightarrow\ 0 .
     \quad}                                                         \tag{2}
$$
等比根可以逐对相加。每对峰的高度为 $2x_i^2 d_{ij}/c_{ij}$，与其余峰有重合时式 (2) 仍为绝对一致的小量。

先证级数一致收敛。取 $x_i,y_j\asymp m$，二幂尺度 $m\le C$，比较常数只依 $I'$。由[增长 (5)][growth]，该片两列根数各至多 $C m^{-4/3}$。由[单窗磁荷展开][pole]及强源上盖，$\sum_{x_i\asymp m}a_i\le C m$，另一窗同理。Cauchy 得
$$
     \sum_{x_i,y_j\asymp m} x_i^2 d_{ij}
           \le C m\sum_{x_i\asymp m}\sqrt{a_i}
                          \sum_{y_j\asymp m}\sqrt{b_j}
           \le C m^{2/3}.
$$
若只取 $c_{ij}\in I'$，上述求和左侧相应限制。$|\Psi_d|\le d$，故可和。

由[计数谱 (6)][count]，在 (1) 的差测度中先截到充分大有限片集，余部对 (2) 的第一项一致至多 $\epsilon$，因为 $u^2 t^{-3}(1+t)^3$ 在 $t\ge u,\ u\in I$ 上有共同上盖。每张固定片的差测度在各中心 $c$ 的 $M\tau$ 邻域之外总变差至多 $C(\tau^2+\tau/M)$。各邻域内按 $s=(t-c)/\tau$，除以 $\tau$ 后按总变差收敛到
$$
               \sum_{c_{ij}=c}\chi(x_i,y_j)\,2x_i^2 F_{d_{ij}}(s)\,ds ,
$$
其中 $\chi$ 是该片截断，$F_d$ 如[计数谱][count]。单个 $F_d$ 全积分为零，且 $\int_z^\infty F_d(s)\,ds=\Psi_d(z)$。因此对 $M$ 充分大、$R\to\infty$，只需在 $|u-c|\le M\tau$ 将 $u^2 t^{-3}$ 换成 $1/c$。当 $u<c-M\tau$ 时整个局部积分趋于零并另有 $O(1/M)$，$u>c+M\tau$ 时没有该段贡献。与候选式中 $|s|>M$ 的尾一致，因 $\Psi_d(s)\to0$。有限表中的 $c\notin I'$ 与 $I$ 有正距，其贡献也一致消失。先送 $M\to\infty$，再以可和上盖补回各片得 (2)。

## 绝对面积的首项

对开正半轴上的任意有界连续函数 $\phi$，
$$
 \boxed{\quad
    \lim_{R\to\infty}
      \int \phi(u)\frac{|A_R(u)-A_0(u)|}{K\log(1/K)}
                    \frac{du}{u(1+u)^2}
         =\sum_{ij}a_i b_j
                 \frac{c_{ij}}{(1+c_{ij})^2}\phi(c_{ij}).
       \quad}                                                       \tag{3}
$$
$\Psi_d(s)$ 在两侧的尾为 $d^2/(2s)+O_d(|s|^{-3})$，但 (2) 的一致误差单独不足以证明 (3)。

事实上写 $N=N_R^-$ 如[符号面积 (3)][sign]，有
$$
            A_R(u)-A_0(u)=2\int_0^\infty x\, N(x,x/u)\,dx .
$$
若将 $N$ 先截到正象限的大紧矩形，截断误差的绝对积分按 (3) 的权计，至多
$$
          2\int_{\text{矩形外}}\frac{xy}{(x+y)^2}|N(x,y)|\,dx\,dy .
$$
由[符号面积 (4)][sign]，除以 $K\log(1/K)$ 后该上盖随矩形扩张一致趋零。因此只需计算有限个交点的贡献，矩形边界可避开各个独立根。

与[符号面积稿][sign]相同，单根附近只有 $O(K)$ 面积，且 $|N|\le1$。更明确地，在独立根线以外的每个小固定闭矩形内由[有号整数 (3)][phase]及无零得到 $N=0$。在只有一枚根线的小图内，隐函数和定向给 $N$ 为新旧线之间的正负一。双根坐标取 $p=m/h,\ q=n/k$，则 $M_-/(h k)=pq+K(1+o(1))$，误差连同一阶导数一致。在 $p q>0$ 的两象限，均没有新线，各自有一处 $N=0$，故整个象限为零。在 $p>0,\ q<0$ 内沿固定 $y$ 从 $p=0$ 向外走，$k_X(f/x-g_R/y)$ 只能下降。独立计数在 $p=0$ 先降一，而新计数要到 $pq=-K(1+o(1))$ 时才降一。在整张足够小固定图中这条水平射线上至多有一个新根，因为在可能碰根的区域 $|q|\gtrsim K$，$\partial_p(M_-/(h k))=q+o(K)$。故 $N$ 在 $D_R^-$ 上为正一，余处为零。另一个象限同理为负一。于是
$$
              |N|=D_R^-,\qquad
              \operatorname{sign} N=\operatorname{sign}(x/y-c_{ij})
                     \quad\text{在该交点的非零区}.
$$
第二式用 $p,q$ 分别与 $x-x_i,y-y_j$ 同号。

将不同 $c_{ij}$ 的小图取到其比值投影互不相交，同一比值下的图对每个 $u$ 均同号，故将各图推前后再取绝对值没有抵消。其余单根区、图外区的误差先按绝对积分支付。最后用[符号面积 (1)][sign]中 $D_R^-$ 的一半版本，权 $w_2$，并将前面的系数二乘回，得 (3)。本页只比较同一格宽中远隔与独立的两种读数。

[phase]: ../../../20261211-scale-rigidity/zero/phase.md
[count]: count.md
[sign]: sign.md
[growth]: ../rayleigh.md
[pole]: ../sector/pole.md
