# 高斯位置对的全阶尺度控制与宽云端的带号读数

沿用[位置稿](pair.md)的远端磁荷、格胞平均和真实原格输入。写 $D=\partial_{\log R}$，
$$
 \Delta(R)=J_R(\delta_0,1),\qquad
 B(R)=2\Delta(R)-D\Delta(R),\qquad
 f_b(x)=\int\gamma_1(x-bz)\,\mu(dz).
$$
$\mu$ 为支撑在固定半径 $M$ 球中的概率，$b$ 可取实数。下文的常数不依赖于点数、最小权重或点间距。与[宽云稿](spread.md)相同，保留实磁荷作为无穷远自旋归一读数的前提，不对切线预设尺度律。

## 原格结果

存在 $C_M$，对充分大实半径 $R$ 及 $|b|\le1$，
$$
 \boxed{\quad
 |D^m\partial_b^n\mathcal E_R(f_b)|
      \le C_M^{m+n+1}(m!)^2(n!)^{3/2}\qquad(m+n\ge1).
 \quad}                                                          \tag{1}
$$
因此 $\Delta(e^x)$ 是统一的二阶 Gevrey 类。对任意足够晚的 $[A,A+L]$，$L\ge1$，不要求周期性，令
$$
 c_k=\frac1L\int_A^{A+L}\Delta(e^x)
                      e^{-2\pi i k(x-A)/L}\,dx .
$$
则对全部 $\Omega\ge1$ 同时有
$$
 \boxed{\quad
 \left(\sum_{|2\pi k/L|\ge\Omega}|c_k|^2\right)^{1/2}
                \le C e^{-c\sqrt\Omega}+C L^{-1/2}.
 \quad}                                                          \tag{2}
$$
若把读数在两端各一单位内平滑切到零，下文的具体切法可去掉最后一项。估计控制了真实位置对读数在所有晚窗口中的高频振荡。没有把场方差的一阶或高阶导数估计移给磁荷。

另一结果直接读出[宽云端](spread.md#宽云端)的导数。令 $V=\operatorname{Var}(\mu)$，方差用欧氏距离平方。则 $t\ge1$ 且 $L=R\sqrt t$ 充分大时，
$$
 \boxed{\qquad
 H_R(\mu,t)=-\frac V{6t^2} B(L)+O_M(t^{-3}).
 \qquad}                                                         \tag{3}
$$
右边的误差在任意固定次 $\partial_{\log R},\partial_{\log t}$ 求导后仍是同阶，常数可依赖阶数。特别，**同一迹方差的任意两张点表**之差为 $O_M(t^{-3})$。式 (3) 并非直接对 $O_M(t^{-2})$ 的熵误差求导。其证明用 (1) 的混合导数。

## 实磁荷在复参数小盘上的界

对于有限站非负表 $v$，$q(v)$ 是无穷远一点的有场自旋期望除以正的零场二点的极限。这里只需对实严格正坐标知道此极限。在有场站的复变量右半平面乘积中，$q$ 有实部非负的全纯延拓。

证明先在有限图上做。给远端站再加一枚场 $h$，将配分函数写为 $e^h Z_++e^{-h} Z_-$。其余场都在右半平面时，[多变量 Lee–Yang 定理 1.1(a)](https://arxiv.org/pdf/0810.1007#page=1) 给 $Z_+\ne0$ 及 $|Z_-/Z_+|\le1$。前者可令 $h$ 的实部趋于无穷后用 Hurwitz，后者因否则在 $\Re h>0$ 有根。其余无场站的场送到零，仍由 Hurwitz 得有场站的乘积右半平面内 $Z_++Z_-$ 无零点，因在实正场不恒零。故远端期望 $(Z_+-Z_-)/(Z_++Z_-)$ 的实部非负。除以正的归一二点不改变此性质。

对闭右半平面用 Cayley 变换到闭单位盘，先自由耗尽再送远端到无穷。正规族的任一极限在实正表上由给定实极限确定，内点值排除 Cayley 逆变换的极点。实正表上相同由逐坐标唯一性给出全纯延拓唯一。这个推导没有要求无穷站的复外场极限。

一个直接推论是，对固定实正表 $w$ 及任意复表 $w'$，
$$
 |w'_i/w_i-1|\le1/2\quad\text{对所有 }i
        \quad\Longrightarrow\quad |q(w')|\le3q(w).                \tag{4}
$$
将 $\zeta\mapsto q(w+2\zeta(w'-w))$ 在单位盘上先用值 $q(w)>0$ 作 Cayley 归一，再对 $\zeta=1/2$ 用 Schwarz 引理。常数不依赖站数。

下面两次使用同一个初等延拓界。若 $G$ 在单位双圆盘上全纯，模至多 $A$，在实方块 $(-1,1)^2$ 上模至多 $a\le A$，则在半径 $1/2$ 的双圆盘内
$$
                       |G|\le A^{1-\theta}a^\theta              \tag{5}
$$
某个绝对 $\theta>0$。一维时对上下半圆内的 $\log |G|$ 用两常数定理，半径 $1/2$ 内直径的调和测度有统一正下界。先固定第二变量为实数做第一变量，再做第二变量。缩放可用于任意两种半径。

## 在同一截断中去掉磁化单位

固定 $R$、$b_0\in[-1,1]$、格胞位移 $a$。写 $x_i=(i-a)/R$，选 $N\ge 2+2M$，截断集合固定为 $|x_i|\le N$。在截断内置
$$
 v_i(\xi,\beta)=R^{-3}e^{-3\xi}
  \int (2\pi)^{-3/2}
     \exp\!\left[-\tfrac12(e^{-\xi}x_i-\beta z)
                          \cdot(e^{-\xi}x_i-\beta z)\right]\mu(dz),
 \qquad m=\sum_i v_i .
$$
复参数时点积不取共轭。实参数恢复半径 $R e^\xi$、点位移参数 $\beta$。在
$$
             |\xi|\le c_M/N^2,\qquad |\beta-b_0|\le c_M/N          \tag{6}
$$
取充分小的 $c_M$，每个坐标相对于 $v_i(0,b_0)$ 的比与一相差至多 $1/2$。先对每个 $z$ 的高斯比看指数差，由 $C_M(N^2|\xi|+N|\beta-b_0|)$ 控制，再取正权平均。

令 $g=g_R=\sqrt{G(\lfloor R\rfloor e_1)}$，在整个参数盘内保持固定。给截断表定义
$$
 T_N(\xi,\beta)=
     \int_0^\infty
      [g q(sv(\xi,\beta)/g)-m(\xi,\beta)\tanh s]\,\frac{ds}{s^2}.
                                                                    \tag{7}
$$
实参数时这恰为 $E_q(v)+m\log g$。把原始积分在零端先截断再换元即得。$m$ 依赖格胞，必须在此处保留它。

* 在实参数方块中，$m\le C_M$，$Q(v)\le C_M g^2$，用高斯上盖、固定倍率比较与[位置稿的分组估计](pair.md#磁场极限与判据的证明)。由 $s m e^{-s^2 Q(v)/(2g^2)}\le g q(sv/g)\le sm$，$0<s\le1$ 时方括号为 $O_M(s^3)$。在整个复盘内先用 (4) 得 $O_M(s)$，再用 (5)，在半盘内成为 $O_M(s^{1+2\theta})$，故零端可积。
* 在 $s\ge1$ 上，实中心 $g q(sv/g)\le C_M\min(s,N^{3/2})$。第二项用半径 $NR$ 盒内的局部远端一次范数上界和 $g_R/g_{NR}\lesssim N^{3/2}$，与[窄云估计](spread.md#窄云端)相同。由 (4) 传到整盘。

因此 (7) 在 (6) 半盘上全纯，模至多 $C_M(1+\log N)$，一致于 $R,a,b_0$。去掉 $m\log g$ 后再截断会出现依赖 $R$ 的尾误差，以上次序避免了这一项。

## 相邻截断与混合导数

在 (6) 的实方块上，令 $v^+$ 是从截断 $N$ 扩到 $2N$ 新加的表，质量为 $d\le C_M e^{-cN^2}$。实熵的合并损失至多两份质量的二元熵，故
$$
 |T_{2N}-T_N|\le
        |E_q(v^+)+d\log g|+C_M d\log(e/d)
       \le C_M e^{-c' N^2}.                                      \tag{8}
$$
说明末步。若 $d>0$，$w=v^+/d$ 的方差至多 $C_M g^2/d^2$，由非负表单调性和整窗上盖。将 (7) 的实积分用于 $w$，在 $s\le d$ 用线性下盖，在 $d<s\le1$ 忽略非负磁荷，得 $E_q(w)+\log g\ge-C_M-\log(1/d)$。上界用半径 $2NR$ 的局部一次范数，得 $C_M(1+\log N)$。再按齐次式乘回 $d$ 并加 $-d\log d$ 即可。初始截断可取足够大以保证 $d<1$。

在 $2N$ 的半盘内先对两项用 (7) 的模界，再由 (8) 和 (5) 得
$$
       |T_{2N}-T_N|\le C_M e^{-c_M N^2}
           \quad(|\xi|\le c_M'/N^2,\ |\beta-b_0|\le c_M'/N).
$$
由 Cauchy，
$$
 |\partial_\xi^m\partial_\beta^n(T_{2N}-T_N)(0,b_0)|
  \le C_M^{m+n+1}m! n! N^{2m+n}e^{-c_M N^2}.                     \tag{9}
$$
为了逐项微分，在 (6) 之外也需要实邻域内的局部一致性。对 $|\xi_0|\le1/4$、$|\beta_0-b_0|\le1/4$ 作圆心，仍保持同一个格截断集合、同一个 $g_R$，上述估计逐式成立，仅调整常数。故 (9) 在这个实邻域内一致。

从一个固定初始截断开始，按 $N,2N,4N,\ldots$ 求和。原实值极限由[位置稿的高斯尾截断](pair.md#磁场极限与判据的证明)给出。格胞平均后 $\int m\,da=1$，所以补项 $\log g$ 的全部参数导数都消失。二幂求和中
$$
 \sum_N N^{2m+n}e^{-c_M N^2}
    \le C_M^{m+n+1}\Gamma(1+m+n/2)
    \le C_M^{m+n+1}m!(n!)^{1/2}.
$$
第一步在 $[N^2/2,N^2]$ 用积分比较，第二步用 Cauchy 于 Gamma 积分及 $(2m)!\le4^m(m!)^2$。由此得 (1)。这里没有断言在固定复宽度邻域中能直接去掉全部高斯尾。

## 从全阶界到真窗口频率

由[位置稿 (10)](pair.md#相对于纯幂的精确标尺)，$\Delta(e^x)=\partial_x\mathcal E_{e^x}(\gamma_1)$。取固定光滑函数 $\chi$，负半轴为零，$[1,\infty)$ 为一，$|\chi^{(k)}|\le C^{k+1}(k!)^2$。可将 $e^{-1/y-1/(1-y)}\mathbf1_{0<y<1}$ 积分再归一得到。导数估计在半径为距端点的固定小倍数的盘内用 Cauchy，再用 $d^{-k}e^{-c/d}\le C^{k+1}k!$，其中 $d$ 为较近端点距离。

把 $\Delta(e^x)$ 乘 $\chi(x-A)\chi(A+L-x)$ 后作周期延拓，由 (1) 和乘积法则，$k$ 阶导数至多 $C^{k+1}(k!)^2$。周期 Parseval 给阈值 $\Omega$ 以上的均方根至多 $C^{k+1}(k!)^2\Omega^{-k}$。取 $k=\lfloor c\sqrt\Omega\rfloor$ 即得指数项。去掉截断只用 $0\le\Delta\le3$，两端代价至多 $C L^{-1/2}$，得到 (2)。

## 宽云端的首项与反号

把 $\mu$ 平移到均值零，支撑半径增至至多 $2M$。写
$$
 P(L,b)=\mathcal E_L(f_b)-\mathcal E_L(\gamma_1).
$$
关于 $b$ 是偶函数。由[宽云稿 (2) 的切平面估计](spread.md#宽云端)和 (1)，二次 Taylor 项及余项有
$$
          P(L,b)=\frac V6 b^2\Delta(L)+b^4 A(L,b),
$$
其中 $A$ 对 $\log L,b$ 的任意固定阶混合导数一致有界。确实二次系数由切平面计算确定，余项使用四阶导数的积分公式。代入 $L=R\sqrt t$、$b=t^{-1/2}$ 后，$\Phi_R(\mu,t)=P(L,b)$，$t\partial_t=(\partial_{\log L}-b\partial_b)/2$。用 $H_R=2\partial_t\Phi_R$ 即得 (3)。

由 (3) 还有两个直接后果。

* 取 $V\ge v_0>0$ 的全部上述点表。存在固定 $c,\tau,T>0$，对所有充分大的 $R$ 和所有充分晚的对数热时间段 $[x,x+T]$，都存在长 $\tau$ 的子段，在其上同时有 $t^2H_R(\mu,t)\le-c$，这里 $t=e^x$ 的对数变量在子段内变化。因为 $B=2\Delta-D\Delta$，由[宽云稿 (1)](spread.md#高斯对的严格余量)及 $0\le\Delta\le3$，任意足够长的 $\log L$ 区间上 $B$ 的均值有统一正下界。再用 (1) 控制 $D B$，得到一段 $B$ 有统一正下界的固定长度区间。最后对整类点表在 (3) 中统一吸收余项。这只保证每段中存在共同的负号区间。
* 对场切线 $X$，记 $\Delta_X(x)=\lim_j\Delta(R_j e^x)$，其中 $R_j$ 实现该切线。由[位置稿 (9)](pair.md#磁场极限与判据的证明)及 (1)，在紧 $x$ 区间上传递任意固定阶导数。令 $B_X=2\Delta_X-\Delta_X'$。任意两枚切线满足
$$
 \begin{aligned}
 \Delta_X(x)-\Delta_Y(x)
      &=\int_0^\infty e^{-2s}(B_X-B_Y)(x+s)\,ds,\\
 H_X(\mu_\epsilon,t)-H_Y(\mu_\epsilon,t)
      &=-\frac{\epsilon^2 V}{6t^2}
           (B_X-B_Y)(\tfrac12\log t)+O_M(\epsilon^4/t^3)
                         \qquad(t\ge\epsilon^2).
 \end{aligned}                                                     \tag{10}
$$
第一式为有界解公式。第二式重做上面的代换，取 $b=\epsilon/\sqrt t$，其中 $\mu_\epsilon$ 是把点坐标乘 $\epsilon$ 后的分布。因此只要 $\Delta_X-\Delta_Y$ 在两处异号，$B_X-B_Y$ 也必在某两处异号。于是**任意预先给定的非退化点表形状**，把位移缩到充分小，就在两处固定正热时间给出严格反号。这两个时间可同时用于支撑半径至多 $M$、方差至少 $v_0$ 的整类点表，无需随 $\epsilon$ 走向零或无穷。

以上并未排除 $\Delta_X-\Delta_Y$ 的反号。高频抑制也没有控制缓慢的尺度漂移，故未证 C。

## 低频由原始方差指数决定

高频界 (2) 的另一侧可直接用原格读数控制。令
$$
 Q_R=E M_{1/R}(\gamma_1)^2,\qquad
 \alpha(R)=-D\log\sqrt{Q_R},\qquad
 Z(R)=\mathcal E_R(\gamma_1)+\log\sqrt{Q_R}.
$$
[宽云稿 (1) 证明中的均值界](spread.md#高斯对的严格余量)给 $\mathcal E_R(\gamma_1)+\log g_R=O(1)$。$Q_R\asymp g_R^2$，上盖同宽云稿的高斯方差估计，下盖只留两份一范数不超过 $R/4$ 的中心站，用镜面比较 $G(i-j)\ge G(\lfloor R\rfloor e_1)$。所以
$$
 |Z(R)|\le C,\qquad
              \Delta-\alpha=DZ,\qquad B-2\alpha=D(2Z-\Delta).     \tag{11}
$$
这些关系不需已知任一指数存在。

在 $[A,A+L]$ 上用 (2) 的 Fourier 约定，$a_k$ 为 $\alpha(e^x)$ 的系数。则
$$
 \boxed{\quad
 |c_0-a_0|\le C/L,\qquad
 \sum_{k\ne0}\frac{|c_k-a_k|^2}{(2\pi k/L)^2}\le C,\qquad
 \left(\sum_{|2\pi k/L|\le\Omega}|c_k-a_k|^2\right)^{1/2}
                         \le C(\Omega+L^{-1}).
 \quad}                                                         \tag{12}
$$
事实上 $c_k-a_k$ 等于 $[Z(e^{A+L})-Z(e^A)]/L$ 加上 $2\pi i k/L$ 乘 $Z(e^x)$ 的系数。首项除以非零频率后按 $1/|k|$ 平方可和，次项用 Parseval。也可把 $c_k-a_k$ 全部换成 $B-2\alpha$ 的系数。由此磁荷位置对与原始方差额外产生的差在低频端有明确上盖。若两者共同发生低频漂移，(12) 本身不能将其排除。

还可直接积回宽云。固定 $V>0$，令 $1\le u<v$，$r=R\sqrt u$ 足够大，$s=R\sqrt v$。则
$$
 \boxed{\quad
 -\frac3V\int_u^v t H_R(\mu,t)\,dt
   =2\big(\mathcal E_s(\gamma_1)-\mathcal E_r(\gamma_1)\big)
                     -\Delta(s)+\Delta(r)+O_\mu(1/u)
   =\log(Q_r/Q_s)+O_\mu(1).
 \quad}                                                         \tag{13}
$$
第一步在 (3) 中用 $d\log(R\sqrt t)=dt/(2t)$，第二步用 (11)。常数与 $s/r$ 无关。这说明虽然 $\int H_R$ 受有限总熵控制，加一阶时间权的带号积分却跟随方差跨越整段尺度的对数变化。

例如加入[原始球窗稿的斜率下界](curvature-raw.md#结论)和[三阶稿 (3) 的平方泡比较](curvature-cubic.md#平方泡的严格上增长)后，(13) 左边至少为
$$
        \log(s/r)+c\log(B_s^{\rm bub}/B_r^{\rm bub})-C_\mu ,
 \qquad B_r^{\rm bub}=\sum_{\|x\|_\infty\le r}G(x)^2.
$$
这里的球窗 $\gamma_1$ 与所引稿的球窗只差一个固定半径倍数，平方泡在固定倍径可比。此处没有用二点旋转输入。
