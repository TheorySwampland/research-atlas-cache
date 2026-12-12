# 逆权下所有零质量次数的共同角空间

Lacia。保留[逆权 (1)](inverse.md)、t16y [零质量方向 (1)–(6)][charge]、[相邻角行 (3)–(5)][shift]、02 [共同光荷速度 (1)–(4)][speed]、[磁泛函 (3)][gap]及其候选输入。固定非空紧伸缩不变的实际切线族 $K$，逆权为 $\tau$，指数 $d=\tfrac12+\delta$，$0<\delta<1/4$。本页用物理 Hilbert 空间，正质量、磁翻号奇。$P$ 是所有方向二次光荷的共同上谱，$Z=\sqrt P$，采用
$$
                   y=\log P=2\log Z .
$$
$j$ 为三动量的多项式总次数，$m$ 为普通空间角，和内部空间静止自旋层的编号分开。无需时间轴谱宽，也不要求单切线二点为幂。

## 共同的平移表示

$t\in\mathbb R$，$X'=\sigma_t X$。物理几何等距 $T_{e^t,X}$ 把 $X'$ 上的 $Z\le r$ 变为 $X$ 上的 $Z\le e^{t/2}r$。在 $\tau$ 直积分取酉
$$
       (\mathscr U_t v)_X=
                e^{-dt}g_X(e^t)^{-1}T_{e^t,X}v_{X'} .
$$
酉性由逆权，强连续性同[内部的伸缩乘子 (1)](schur.md)。用 $P$ 的无零原子及 $\mathscr U_t$ 使 $y$ 平移，取 $L^2(dy;\mathcal N)$ 表示，$\mathscr U_t v(y)=v(y-t)$。真实转动、Lorentz 推进与几何换单位对易。推进速度 $D=(D_1,D_2)$ 与 $P$ 及 $\mathscr U_t$ 对易，在这份表示中为固定的有界角算子，$D_+=D_1+iD_2$ 使 $m$ 变为 $m+1$，$|D|^2=D_+^*D_+\le1$。

令 $C_{j,m}(r)$ 是 [t16y 零质量方向 (1)][charge] 在 $Z\le r$ 上的 Riesz 向量逐纤维直积分，$\lambda_j=j+d$。存在 $a_{j,m}\in\mathcal N$，
$$
 \boxed{\begin{aligned}
     C_{j,m}(r)(y)&=\mathbf1_{y\le 2\log r}\,
                               e^{\lambda_j y} a_{j,m},\\
     \int N_{j,m}^X(r)\,d\tau(X)
             &=\frac{r^{4\lambda_j}}{2\lambda_j}\|a_{j,m}\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
每份固定次数的有限性和非零性均由该稿 (2)。可测性可按该稿的 Hankel 行与磁投影构造，Taylor 系数在共同带内取正质量紧段，再用 (1) 的可数极限；也可在共同的可数稠密表上取 Riesz 表示。该稿 (5) 给
$\mathscr U_t C_{j,m}(r)=e^{-\lambda_j t} C_{j,m}(e^{t/2}r)$。用支撑相容即得 (1)。这里是未经归一的 Riesz 向量积分，没有先各自除以 $N_{j,m}^X$。

## 对角和交叉次数

用 $L_i=iK_i$ 表两轴推进的反厄米生成元。若 $u$ 属于所有 $a_{j,m}$ 的有限线性张成，存在反厄米的一阶作用 $\ell_i$，满足
$$
     L_i(f(y)u)=f(y)\ell_i u+f'(y)D_i u,\qquad
            f\in C_c^\infty(\mathbb R).
$$
这里反厄米只说任意两个此类输入间的型，$\ell_i u$ 不必在该张成内。按 [相邻角行 (4)][shift]，在 $a_{j,m}$ 上
$$
 \boxed{\begin{aligned}
   (\ell_1+\lambda_j D_1)a_{j,m}
       &=\tfrac12\big((j+m+1)a_{j,m+1}
                         +(j-m+1)a_{j,m-1}\big),\\
   (\ell_2+\lambda_j D_2)a_{j,m}
       &=\tfrac1{2i}\big((j+m+1)a_{j,m+1}
                         -(j-m+1)a_{j,m-1}\big).
 \end{aligned}}                                                     \tag{2}
$$
越界行取零。确实将 $f(y)e^{-\lambda_j y}$ 乘在原 Riesz 向量上，$y$ 的链式微分没有 $1/2$。第二行按旋转取出。若有线性关系，先取任一非零 $f$，用左端原作用于零即知右边定义的 $\ell_i$ 与表示无关。反厄米性由实 $f$ 且 $\int f f'=0$ 得到。此证明只在生成元作用一次时使用实际算子域。

对 $-j\le m<j,\ -k\le m<k$，设
$$
       b_{j,m}=(j-m)!(j+m)!\,a_{j,m},\qquad
             G_m(k,j)=\langle b_{k,m},b_{j,m}\rangle .
$$
内积对第二槽线性。用 $\ell_1+i\ell_2$ 及其型伴随得
$$
 \boxed{\quad
   \langle b_{k,m+1},D_+ b_{j,m}\rangle
       =\frac{(j-m)G_{m+1}(k,j)+(k+m+1)G_m(k,j)}
                         {\lambda_k+\lambda_j} .
       \quad}                                                       \tag{3}
$$
因而在任意有限个许可次数上有正核
$$
       \left[
            \frac{(m+d)G_{m+1}(k,j)+(d-m-1)G_m(k,j)}
                   {\lambda_k+\lambda_j}
       \right]_{k,j}\succeq0 .
$$
两倍该矩阵是 $D_+ b_{j,m}-b_{j,m+1}$ 与 $(1-|D|^2)^{1/2}b_{j,m}$ 这两份 Gram 矩阵之和。特别当 $m\ge0$，右行的积分 Gram 支配左行的 $(m+1-d)/(m+d)$ 倍。

对固定的任意有限非零对数段，以 $e_{j,m}=a_{j,m}/\|a_{j,m}\|$ 取单位角向量，等价于在该段上用同一普通单位窗乘 $e_{j,m}$。由 (3) 单个次数的算术几何平均，
$$
 \boxed{\begin{aligned}
   &\|D_+e_{j,m}-e_{j,m+1}\|^2+
               \langle e_{j,m},(1-|D|^2)e_{j,m}\rangle\\
   &\hspace{8mm}\le 2-2\frac{\sqrt{(j-m)(j+m+1)}}{j+d}
                         =O\left(\frac1j+\frac{m^2}{j^2}\right).
 \end{aligned}}                                                     \tag{4}
$$
这项上盖对任一固定段成立，既无长段极限也无高阶系数上盖。与 [逐切线长段 (2)][long] 的归一不同。这里不能把直积分的单位向量改成逐条切线归一的单位向量。若改取任一伸缩不变概率 $\pi$，用该稿 (2) 的逐切线单位，则
$$
         \int L_{j,m}^X((s,s+T])\,d\pi(X)
            \le 2T(1+\beta/j-b^{\rm long}_{j,m}).
$$
确实两个端点处 $\log N_{j,m}^X(1)$ 各固定 $j$ 有界，换单位后差在 $\pi$ 下积分为零。二点对数比在 $\pi$ 下为 $4T$ 乘平均磁指数，至多 $4\beta T$，用加性、迭代与滑动幂即可。未假设 $\tau$ 本身不变。

## 同一零向射线

取第一轴正向，令 $q_j=\sum_{m=-j}^j a_{j,m}$，保留原系数，不乘阶乘。由 (2)，
$$
          (\ell_1+\lambda_j D_1)q_j=j q_j .
$$
故
$$
 \boxed{\quad
       \langle q_k,(1-D_1)q_j\rangle
         =\frac{2d}{\lambda_k+\lambda_j}\langle q_k,q_j\rangle .
       \quad}                                                       \tag{5}
$$
任意有限列 $v=\sum_j t_j q_j$，令 $v(s)=\sum_j e^{-s\lambda_j}t_j q_j$。则
$$
          \|(1-D_1)^{1/2}v\|^2=2d\int_0^\infty\|v(s)\|^2\,ds .
$$
特别这些 $q_j$ 线性无关，因为任一关系的右侧恒为零后可逐个取不同指数的系数。令 $v\mapsto v(s)$ 在此张成内作用，按 $(1-D_1)^{1/2}$ 所给范数是衰减至少 $e^{-ds/2}$ 的半群。确实平方范数导数为 $-2d\|v(s)\|^2$，用 $1-D_1\le2$ 即得。没有把此范数当成与原范数等价。

由 [12 定向比较 (1)][compare]，在同一张成内可将 (5) 的积分换成对 $1-4V_1$ 的两向比较，$\mathbf V$ 为物理动量对 $Z$ 的二次项。特别对单个 $q_j$ 有
$$
 \frac{\langle q_j,(1-D_1)q_j\rangle}{\|q_j\|^2}=\frac{d}{j+d},
 \qquad
 \frac{d}{2(j+d)}\le
   \frac{\langle q_j,(1-4V_1)q_j\rangle}{\|q_j\|^2}
       \le \frac{5d}{j+d}.
$$
这里只证明方向读数，对 $1-|D|^2$ 未给正下界。

[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[shift]: ../../20261211-scale-rigidity/mirror/shift.md
[long]: ../../20261211-scale-rigidity/mirror/long.md
[speed]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[gap]: ../../20261211-ising-c4-02-entropy/front/charge.md
[compare]: ../../20261212-ising-12-scale-flow/combination.md
