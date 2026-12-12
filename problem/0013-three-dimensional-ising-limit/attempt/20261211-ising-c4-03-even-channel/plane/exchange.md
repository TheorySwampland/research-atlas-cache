# 真面磁窗与正高度预测的伸缩接触差

用 [法向位移密度 (1)–(5)](score.md)、ising-c4-05 [镜奇消去 (1)](../../20261211-ising-c4-05/energy/cancellation.md) 与 [伸缩通量 (1)、(4)](../../20261211-ising-c4-05/energy/trace.md)。另用 t13t [伸缩生成元](../../20261211-conformal-locality/choice/comparison/generator.md)、[边界通量 (7)](../../20261211-conformal-locality/choice/comparison/flux.md)、[刚体 Ward (3)](../../20261211-conformal-locality/stress/contact.md)、[点壳代表](../../20261211-conformal-locality/local/point.md)、[奇秩一 (6)](../../20261211-conformal-locality/stress/trace.md) 及各自输入。以下为条件证明。

## 同一二次权的两个极限

任取实际磁切线 $X$，轴距一二点归一，$K(r)=E[X(0)X(re_3)]$，$g(r)^2=K(r)$。令 $\xi$ 为水平真面迹，$u_F=E[F\mid\xi]$。对平面或平面上方的局部读数 $W$，只在极限存在时记
$$
  \mathfrak D(W)
     =\lim_{\varepsilon\downarrow0,\ R\to\infty}
        E\big[\mathscr C\big(\chi_R(x)\chi_R(y)|x-y|^2
                        \rho((x-y)/\varepsilon)\big)W\big] .
$$
$\mathscr C$ 是 [密度稿](score.md) 的 $C_{33}$ 对角外分布，$\chi_R$ 表恒一圆盘半径为 $R$ 的固定形状光滑紧支截断，$\rho$ 为该稿去掉单位圆的光滑权。令
$$
 P=\prod_{j=1}^n \xi(\phi_j),\qquad
 P_h=\prod_{j=1}^n X_{\{x_3=h\}}(\phi_j)
$$
其中 $\phi_j$ 为光滑实紧支面窗，闭支撑两两分离。$D=\mathcal R_1(x_1)+\mathcal R_2(x_2)$ 是切向伸缩通量。则
$$
 \begin{split}
  \mathfrak D(P)
      &=-\left.\frac{d}{d\log\lambda}\right|_{\lambda=1}
            E\prod_j \xi(\lambda^{-2}\phi_j(\cdot/\lambda)),\\
  \mathfrak D(u_{P_h})&=-E D u_{P_h},\qquad h>0,\\
  \boxed{\quad \mathfrak D(P)-\mathfrak D(u_{P_h})
                       =n q_X(h) E P+O_{\boldsymbol\phi}(h^\delta).\quad}
 \end{split}                                                       \tag{1}
$$
$\delta>0$，$q_X$ 一致有界，与窗和次数无关。前两式分别是上述两份稿的结果。新增的是第三式及下面的单个径向积分。不要求 $X$ 有尺度律，也不要求 $q_X(h)$ 收敛。

给 $S^2$ 取总质量一的旋转不变面积元 $d\omega$，令
$$
   M_{ij}(z)=\int_{S^2}\langle T_{ij}(z)X(0)X(\omega)\rangle\,d\omega,
    \qquad 0<|z|<1/2 .
$$
这是分离核的积分，只用一枚远处磁腿作定标。记 $b(r)=\sum_{ij}n_i n_j M_{ij}(r n)$，$n$ 任意单位向量。可取
$$
  \boxed{\quad q_X(h)=-4\pi h\int_h^{1/4} r b(r)\,dr ,
            \qquad 0<h<1/4 .\quad}                                  \tag{2}
$$
将 $1/4$ 换成任一固定 $0<c<1/2$ 只改变 $O_c(h)$。若场另换正单位，$M$ 须再除以该单位的 $K(1)$。

## 从双点积分到分离通量

第一式见 [密度稿 (5)](score.md)。对第二式，固定 $h>0$，把 $P_h$ 用正高度离面有缓冲的外壳预测替换，得到有界读数。具体可对每枚面窗作有限个直径远小于 $h$ 和两窗间隔的小片分割，磁点在其周围小盒壁作预测再积分，或者用固定高度缓冲的有限大盒壁。不同插槽所用的小盒相离，且不碰零层，开壳分隔保留 $u_{P_h}$。按 [伸缩通量 (4)](../../20261211-ising-c4-05/energy/trace.md)，任意分离的水平两权下与 $C_{33}$ 的配对为 $\iint f(y)g(z)Q_{P_h}(y,z)\,d^2y\,d^2z$。在固定的对角外紧支权下作有限分割与 Fourier 展开，按 [密度稿 (3)](score.md) 可传递同一等式。由 [镜奇消去 (1)](../../20261211-ising-c4-05/energy/cancellation.md) 的 $|z-y|^2 |Q_{P_h}|$ 可积性，得到所写联合极限，再按伸缩通量 (1) 识别为 $-E D u_{P_h}$。这里 $h$ 一直固定，尚未说对角截断误差关于 $h$ 一致。

在两两分离的点 $x_i\in P$ 处写 $x_i^h=(x_i,h)$。按 [边界通量 (7)](../../20261211-conformal-locality/choice/comparison/flux.md) 取另一侧常数一，$E D u_{P_h}$ 是以下核按 $\prod_i\phi_i(x_i)$ 的积分，
$$
       \mathcal T_h(\mathbf x)
           =2\sum_{a=1}^2\int_{\mathbb R^2} y_a
                 \left\langle T_{3a}(y,0)\prod_k X(x_k^h)\right\rangle\,d^2y .
                                                                    \tag{3}
$$
有系数二，因为切向分量关于水平面为奇。分离磁窗与各点壳的上述替换在所有水平面应力配对上保持原值。以下对任意固定的分离紧构形集证明
$$
      \mathcal T_h(\mathbf x)
          =\sum_i x_i\cdot\nabla_i S_n(\mathbf x)
                         +n q_X(h) S_n(\mathbf x)+O(h^\delta).      \tag{4}
$$
奇数阶均为零，只需考虑正偶数阶。

## 应力与单磁腿的局部展开

设 $d=|z|$ 很小。有
$$
 \begin{aligned}
    |\partial_z^k M_{ij}(z)|&\le C_k d^{-3-k},\\
 \left\langle T_{ij}(x_l^h+z)\prod_k X(x_k^h)\right\rangle
       &=M_{ij}(z) S_n(\mathbf x)+O(d^{-3+\zeta})                  \tag{5}
 \end{aligned}
$$
某个 $\zeta>0$。取位移使 $x_l^h=0$，在 $z$ 和 $0$ 各取一枚半径 $d/8$ 的小壳。两点乘积代表 $A$ 是翻号奇，范数至多 $C d^{-3}g(d)$，对应的应力导数多因子 $C_k d^{-k}$。距原点固定正距的其它磁点全部取固定小壳，一次矩有界。用磁混合 $O(1/g(d))$ 即得首行。对第二行，在 [迹稿 (6)](../../20261211-conformal-locality/stress/trace.md) 中取 $A$ 和中心单磁壳代表 $B$ 为两内读数，后者范数至多 $C g(d)$。两外读数取其它磁点积及单位球上单磁点 $X(\omega)$ 的固定小壳代表，二者不要求互相分离。秩一误差至多
$$
          C\,d^\zeta g(d)^{-2}
                       \,d^{-3}g(d)\,g(d)= C d^{-3+\zeta}.
$$
因 $E[B X(\omega)]=1$，对 $\omega$ 平均即得 (5)。这里 $T_{ij}$ 中的 $i,j$ 是张量指标，与乘积的哑指标无关。

## 常速度由上、下各取一半

取光滑径向截断 $\eta_r$，支在三维半径 $2r$ 球内，半径 $r$ 球内恒一，按固定形状缩放。令 $h\ll r\ll1$，使各 $x_i$ 的这些球两两分开。在 (3) 里各取水平截断 $\eta_r(y-x_i,0)$。截断以外用平移不变性将磁点移到零高度，将应力改到高度 $-h$，与高度零时比较。后者因镜像为零。若 $d=\min_i|y-x_i|$ 小，利用 [点壳导数](../../20261211-conformal-locality/local/point.md) 及各磁壳上界，费用至多 $C h d^{-4}g(d)$。$d$ 大时费用至多 $C h d^{-4}$，乘 $|y|$ 后水平尾仍可积。故截断外总费用至多
$$
                          C h r^{-2-\beta},                        \tag{6}
$$
其中 $g(r)\lesssim r^{-\beta}$，$\beta<3/4$。

在第 $i$ 处写 $y=x_i+(y-x_i)$。对常向量部分，先取速度 $e_a\eta_r(\cdot-x_i^0)$，再在零层与 $h$ 之间从零升到该速度。以越来越薄、贴近零层的正高度过渡带作 [平移 Ward 测试](../../20261211-conformal-locality/stress/contact.md)，各磁点附近是刚体速度，得到
$$
 \begin{split}
 &\int\eta_r(y-x_i,0)
             \left\langle T_{3a}(y,0)\prod_j X(x_j^h)\right\rangle d^2y\\
 &\qquad =\partial_{x_i^a} S_n(\mathbf x)
       -\sum_{b=1}^3\int_{z_3>0}\partial_b\eta_r(z-x_i^0)
                \left\langle T_{ba}(z)\prod_j X(x_j^h)\right\rangle d^3z .
 \end{split}                                                       \tag{7}
$$
先在固定 $r,h$ 取分离窗再缩到点，故过渡层与磁点没有接触。在最后的半环带把 $h$ 改成零，只花 $O(h r^{-2-\beta})$，用同 (6) 的应力位置导数上盖、$r^{-1}$ 的速度梯度及 $O(r^3)$ 的体积。此时各磁点都在平面上。每个求和项的被积函数关于水平面为偶，因为 $b=3$ 时 $\partial_b\eta_r$ 和 $T_{ba}$ 一起变号。故正半环恰为整环的一半。整环按同一个未乘高度截断的速度作 Ward 测试，为 $\partial_{x_i^a} S_n$。因此 (3) 的常速度项总共给 (4) 的第一项及 (6) 的误差。

## 一次速度的径向积分

对于 $y-x_i$ 项，使用 (5) 于 $z=(y-x_i,-h)$。误差经乘一次距离并积分后至多
$$
       C\int_0^{2r} u^2 (u^2+h^2)^{(-3+\zeta)/2}\,du\le C' r^\zeta ,
$$
可先缩小 $\zeta$。因正交协变、对称性及分离守恒，
$$
    M_{ij}(z)=a(d)\delta_{ij}+(b(d)-a(d))z_i z_j/d^2,\qquad
                   b'(d)+2(b(d)-a(d))/d=0 .
$$
所以 $M_{3a}(u,-h)=h u_a b'(d)/(2d)$，$d=\sqrt{|u|^2+h^2}$，这里 $u$ 是水平向量。代入 (3)，每枚磁腿给 $S_n$ 乘
$$
 \begin{aligned}
   2\int \eta_r(u,0)\sum_{\nu=1}^2 u_\nu M_{3\nu}(u,-h)\,d^2u
      &=2\pi h\int_h^{1/4} (d^2-h^2)b'(d)\,dd + O(h/r)\\
      &=-4\pi h\int_h^{1/4}d\,b(d)\,dd+O(h/r).
 \end{aligned}
$$
第一行用 $|b'(d)|\lesssim d^{-4}$ 去掉平滑截断并接到固定半径，第二行的上端边界项只有 $O(h)$，下端系数为零。以 $r=h^{1/4}$ 合并 (6) 及局部误差，得 (4) 和 (1)。式 (5) 自动给 $|q_X(h)|\le C$。

若写 $\lambda_X(t)=-4\pi t^3 b(t)$，则
$$
 q_X(h)=h\int_h^{1/4} \lambda_X(t)\frac{dt}{t^2},\quad
 q_X(h)-h q_X'(h)=\lambda_X(h),\quad
 h \lambda_X'(h)=-4\pi h^3\sum_i M_{ii}(h n).
                                                                    \tag{8}
$$
此处 $\lambda_X$ 是径向应力系数，与小磁窗的能量标定无关。末式用守恒给出的 $2a+b=3b+h b'$。

## 配平与不能交换的情形

给定另一份同条件的 $m$ 阶面磁积 $B$，$m E B\ne0$。于是
$$
 \mathfrak D(P)-\frac{n E P}{m E B}\mathfrak D(B)
   =\mathfrak D(u_{P_h})-\frac{n E P}{m E B}\mathfrak D(u_{B_h})
                                      +O_{P,B}(h^\delta).          \tag{9}
$$
任意固定的 $\varepsilon,R$ 下，$u_{P_h}\to P$ 于二次空间，所以配平后可交换趋面与去截断，(9) 无须 $q_X$ 本身收敛。取 $m=2$ 可以用一个固定的正二点作配平。(9) 的左边除以 $(E B)^{n/2}$ 是以该二点定标的负伸缩导数。

若 $X$ 已有尺度律，磁维数为 $\Delta$，由 [伸缩生成元](../../20261211-conformal-locality/choice/comparison/generator.md) 得 $E D u_F=0$，故 $\mathfrak D(u_{P_h})=0$，但 $\mathfrak D(P)=n\Delta E P$。此时 (1) 对一对固定正窗给 $q_X(h)=\Delta+O(h^\delta)$。只要求原始面读数与预测读数的未配平二次权积分相等将与有尺度律的情形冲突。

本页给出的是同一切线内的接触差。要从 (9) 得到尺度协变，仍须排除右侧的非零极限。即使每条切线各自协变，跨切线的选择也未完成。
