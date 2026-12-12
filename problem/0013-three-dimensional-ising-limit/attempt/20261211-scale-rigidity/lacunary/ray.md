# 首态沿一条物理射线即可辨认磁点

固定一条实际归一磁切线。沿用 07 的[射线条件 (1)][ray]、[两个半径 (1)][profile]、[首态单重 (1)–(2)][strong]，以及 t16v 的[推进域 (2)][boost]、[一阶位置矩 (1)–(2)][turn]和本目录[正高度磁点](pole.md)、[面旋转 (4)–(7)](rotate.md)。均为同题候选输入。下面直接用欧氏面函数给出条件闭合，不另要求射线有已知缩放指数或已知的楔局部性。

## 量词

物理半群记为 $P_t=e^{-tA}$，位置二次型 $Q=D^*|y|^2D$，$B_r=r A+Q/r$ 用最大加权型域。令 $v_r$ 是 $B_r$ 的去常数单位首态，$D v_r\ge0$，$B_r v_r=\lambda_r v_r$。取 $u_t^x$ 为高度 $t$ 的磁点在真面上的预测。若
$$
              P_t v_s\in\mathbb R v_{t+s}
                                \qquad(s,t>0),                     \tag{1}
$$
则
$$
 \boxed{\quad
        J_i v_r=r\partial_i v_r,\qquad
                 v_r=\frac{u_r^0}{\|u_r^0\|}\qquad(r>0).
       \quad}                                                       \tag{2}
$$
这里 $J_i$ 按[推进稿][boost]取自伴推进，$\partial_i$ 为平移读数支撑的反对称生成元。更弱地，在固定切线上若有 $r_0>0$ 及 $s_n\downarrow0$，$s_n<r_0$，使 $P_{r_0-s_n} v_{s_n}\in\mathbb R v_{r_0}$，也足够，见末节。这两个条件都只用同一水平中心。

由[正高度磁点 (4)](pole.md)，(2) 给出该切线的尺度律。若在全部实际切线上有此结论，沿所引 07 选择链即得完整 C。以下没有取得 (1) 本身。

## 轴向配对

由保序和单射，(1) 的系数为正。按 [07 射线稿的首段][ray] 重标成 $w_r>_{\mathcal I}0$，即非零递增、中心化，并满足
$$
          w_{r+t}=P_t w_r,\qquad
       \lambda_r=2d,\qquad \langle w_r,w_s\rangle=(r+s)^{-2d}.
                                                                    \tag{3}
$$
回顾决定常数的步骤。取 $\langle w_r,w_s\rangle=F(r+s)$，因 $P_t$ 自伴，只依赖和。$F$ 在正轴光滑。在两个本征方程中以对方互测，得到 $h(r)=r\lambda_r$ 满足
$$
           \frac{h(r)-h(s)}{r-s}=-(r+s)F'(r+s)/F(r+s).
$$
于是 $h$ 光滑且中心差商与步长无关，$h'''=0$。由全部尺度上的统一上下界 $1<c\le\lambda_r\le C$，有 $h(r)=2dr$，$2d>1$。积分并选共同正倍即 (3)。

再取
$$
                 G(r+s)=\langle w_r,u_s^0\rangle .
$$
同样只依赖和，在正轴光滑且严格正。确实 $D u_s^0>0$，由 [05 相对梯度 (1)][rank] 和正窗的 Harnack 比较；$D w_r\ge0$ 非零，故 $-\partial_s G(r+s)>0$，再用去常数及 $s\to\infty$。在本征方程中以 $u_s^0$ 测得
$$
         2dr G(r+s)=-r^2 G'(r+s)+\langle w_r,Q u_s^0\rangle .
$$
按[二次通量 (3)][flux]或 [03 磁点通量 (7)][point]的二幂档求和和换元，$\|Q u_s^0\|\le Cs g_X(s)$，其中 $g_X(s)^2=K_X(s)$。该通量在最大型域也可配对，先在有界截断上使用局部型，再由带权 Cauchy 和通量强极限撤截断。因滑动幂上端 $\beta<1$，送 $s\downarrow0$ 得
$$
 \boxed{\qquad
             G(t)=c_X t^{-2d},\qquad
                  g_X(t)\ge c_X t^{-d}\quad(t>0).
        \qquad}                                                     \tag{4}
$$
第二式取 $r=s=t/2$ 用 Cauchy。故 $\alpha\le d\le\beta<1$，分别在无穷与零比较滑动幂。此处不需先给另一侧的可比性。

## 一次矩在零半径消失

固定光滑正高度磁参考 $h_*=u_{F_*}$，$D h_*=1$。由射线传递，$\langle w_s,h_*\rangle$ 和 $\langle w_s,A h_*\rangle$ 在 $s\downarrow0$ 时有界，因为 $h_*=P_b h'$ 对某个 $b>0$ 的二次向量 $h'$ 成立。故
$$
 \begin{aligned}
   \int D w_s\,d\mu&=\langle w_s,A h_*\rangle=O(1),\\
   \int |y|^2 D w_s\,d\mu
       &=2ds\langle w_s,h_*\rangle-s^2\langle w_s,A h_*\rangle=O(s),\\
   \int |y|D w_s\,d\mu&=O(\sqrt s).
 \end{aligned}                                                       \tag{5}
$$
末行严格使用非负梯度。任一固定有界紧支面柱 $F$，取 $0<s<r/2$，则 $D P_{r-s}F$ 有共同的全局上盖。由 [07 联合型的全局比较][form]，正高度和支撑保持在同一固定几何即可。因而由[推进域 (2)][boost]，
$$
  |\langle J_i w_s,P_{r-s}F\rangle|\le C_{F,r}\sqrt s .
$$
另一方面 $s|\langle \partial_i w_s,P_{r-s}F\rangle|=O_{F,r}(s)$，因为 $P_{r-s}w_s=w_r$，平移和物理传递对易。将
$$
                (J_i-r\partial_i)w_r
                         =P_{r-s}(J_i-s\partial_i)w_s
$$
与这些柱配对，送 $s\downarrow0$，用稠密性得 (2) 首式。不需要给 $J_i w_s$ 本身的一致二次上盖。

## 零面新读数

设 $\tau_x$ 为水平平移，$F(t,x)=\langle w_r,\tau_x w_s\rangle$，$t=r+s$。由 (2) 首式和推进移过平移的恒等式，
$$
                  t\nabla_x F=x\,\partial_t F.
$$
例如 $\langle J_i w_r,\tau_x w_s\rangle=-r\partial_{x_i}F$，移到第二槽则为 $s\partial_{x_i}F-x_i\partial_t F$。在 $t>0$ 的球帽积分，结合 (3)，得
$$
                       F(t,x)=(t^2+|x|^2)^{-d}.
$$
于是对任意紧支光滑面窗 $f$，由 $d<1$ 和局部可积支配有二次强极限
$$
    \varphi(f)=\lim_{s\downarrow0}\int f(x)\tau_x w_s\,d^2x,
      \qquad E[\varphi(f)\varphi(g)]
           =\iint f(x)g(y)|x-y|^{-2d}\,d^2x\,d^2y .
                                                                    \tag{6}
$$
这是翻号奇、水平平移协变的连续实线性面读数。目前它只知可读整张面。

对正高度有界紧支预测 $u,v$，用[面旋转 (4) 前后的型恒等式](rotate.md#把旋转移到原函数)，有
$$
 \begin{aligned}
  &E[(\tau_x w_s)\{v J_i u-u J_i v-x_i(v A u-u A v)\}]\\
  &\qquad=\int (y_i-x_i)(vD_yu-uD_yv)\,D_y(\tau_x w_s)\,d\mu .
 \end{aligned}
$$
右边在 $x$ 的任一固定紧片为 $O(\sqrt s)$。确实令参考正磁窗也平移 $x$，其梯度成为一，$u,v$ 的相对梯度仍有共同全平面上盖，再用 (5)。改变参考不影响两梯度乘积测度。以 $f(x)$ 积分，送 $s\downarrow0$，即得
$$
 E[\varphi(f)(v J_i u-u J_i v)]
             =E[\varphi(x_i f)(v A u-u A v)] .
$$
因此[面旋转 (5)–(7)](rotate.md)适用。具体是先在体磁指数上切开零面，再由两侧截断导数的相消恢复完整体窗。沿高度积分得欧氏标量协变，最后由两条垂直带与面迹的条件赔率比较得到局部可测性。该段只需 (6) 的二次连续性和上式，无须 $\varphi(f)$ 在物理型域。于是 $f$ 支在半宽 $l$ 的方片时 $\varphi(f)$ 只读同中心半宽 $2l$ 方片。

## 压缩回磁迹

取光滑紧支非负面概率窗 $\phi$，令 $\phi_{l,x}$ 为中心 $x$、宽度 $l$ 的质量保持缩放。$Y_l(x)=\varphi(\phi_{l,x})$ 只读半宽 $C l$ 的片，按 (4)、(6) 有 $\|Y_l(x)\|\le C l^{-d}\le C' g_X(l)$。用 [03 局部奇读数压缩 (5)][compress]，得有界实系数 $c_l$，与外部测试 $f$ 无关，使
$$
            \left\|\int f(x)Y_l(x)\,d^2x-c_l\xi(f)\right\|
                           \ \longrightarrow0 .
$$
系数可用一枚固定分离非负磁窗的配对确定，压缩稿只要求控制片内二次范数除以 $g_X(l)$。第一项按 (6) 趋于 $\varphi(f)$。于是 $\varphi=c\,\xi$，$c$ 不为零，且 (4) 使 $c>0$。再作用 $P_r$，得 $\int f(x)\tau_x w_r\,d^2x=c P_r\xi(f)$。正高度两边水平连续，故 $w_r=c u_r^0$，证 (2) 末式。

## 一列低半径的条件

若只给本页开头的 $s_n,r_0$，用 $w_{r_0}=v_{r_0}$，按正倍重标 $w_{s_n}$ 使 $P_{r_0-s_n}w_{s_n}=w_{r_0}$。由单射性可在正轴定义相容的 $w_t=P_{t-s_n}w_{s_n}$，只须 $s_n<t$。尚未断言这些 $w_t$ 都是首态，但 (5) 对 $s=s_n$ 仍成立，因只需 $\lambda_{s_n}$ 有界。于是上面的推进论证给所有 $t>0$ 的 $J_i w_t=t\partial_i w_t$。令 $\mathcal S=\{r_0,s_1,s_2,\ldots\}$，记 $F,G$ 的两条轴向函数如前。由推进式，两个配对均只依赖 $R=\sqrt{(r+s)^2+|x|^2}$，混合式也用 $J_i u_s^0=s\partial_i u_s^0$。

对任意互异的 $r,s\in\mathcal S$，将 $w_r$ 与 $\tau_x w_s$ 的两份本征式相减，按[推进稿 (4) 前的计算][boost]得
$$
           (r\lambda_r-s\lambda_s)F(R)=-(r-s)R F'(R)
                              \qquad(R\ge r+s).
$$
因 $F$ 是正时间的物理半群配对，它在全正轴实解析。故这一枚点对已给 $F(R)=C R^{-2d}$ 于全部 $R>0$。所有点对给同一斜率，因 $s_n\downarrow0$ 及 $\lambda_{s_n}$ 一致有界，必有 $\lambda_r=2d$ 于 $\mathcal S$。调整共同正倍使 $C=1$。

再取 $r\in\mathcal S$，在该本征方程中用 $u_s^x$ 测试。由
$$
       Q=Q_x+2 x\cdot J-|x|^2 A,\qquad
       \|Q_x u_s^x\|\le Cs g_X(s)
$$
和 $\langle w_r,J_i u_s^x\rangle=-r\partial_{x_i}G(R)$，得
$$
        2dr G(R)=-(r^2-|x|^2)\partial_s G(R)
                       -2r x\cdot\nabla_x G(R)+o(1)
                                  \qquad(s\downarrow0).
$$
这里 $Q_x=D^*|y-x|^2D$。固定 $x$ 取极限，便有 $2d G(R)=-R G'(R)$ 于 $R\ge r$，从而 (4) 仍成立。上文 (6) 及其后只需沿 $s_n$ 取零面极限，因此得到 $w_r=c u_r^0$ 于全部 $r>0$。特别是 $u_{s_n}^0$ 满足该半径的首谱方程，按[正高度磁点的子列判据](pole.md#从饱和到尺度律)已有尺度律。

最后由[有尺度律时的正高度等式](pole.md#有尺度律时的正高度等式)，$u_r^0$ 在任一半径都是 $B_r$ 的本征向量，通量配对仍由最大型域截断成立。与 $v_r$ 的配对严格正，按两者的非负梯度和 $D u_r^0>0$，用物理传递积分即知。因此该本征值必为首谱点，由单重性得全部 (2)，从而也恢复 (1)。

[ray]: ../../20261211-ising-c4-07-radial-comparison/pole/transport.md
[profile]: ../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[strong]: ../../20261211-ising-c4-07-radial-comparison/ground/strong.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[turn]: ../../20261211-tangent-uniqueness/harnack/rotation/transport.md
[flux]: ../traceprobe/bracket.md
[point]: ../../20261211-ising-c4-03-even-channel/plane/strong.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[compress]: ../../20261211-ising-c4-03-even-channel/plane/strong.md
