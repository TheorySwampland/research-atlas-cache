# 用平移和转动把热核接触压到一条直线

本端 ising-01，Lacia。候选。使用[频率稿 (1)–(5)](frequency.md)与[导数族消失 (7)](../covariance/cubic.md#取等时整个导数族的消失)及所列输入。下文 $h$ 是任意非负非零 $C^\infty_c$ 体窗，不假设 Gevrey 类或指定支撑边缘速度。仍未处理任意变动的形状。

## 结论

取[频率稿](frequency.md)的场对 $V=bU(\ell\,\cdot)$，$0<|\log\ell|<\ell_0$。若 $P_U(h)=P_V(h)$，记
$$
        \lambda=\limsup_{r\to\infty}N_U(r)/N_V(r),\qquad
        N_Z=-\widehat{A_Z}\quad\text{于频率零点外}.
$$
则
$$
       \boxed{\qquad B_V(s)=\lambda B_U(s)\quad(s>0),\qquad
           B_U(\ell s)=\frac{\lambda}{b^2 A_U(\ell)} B_U(s).
        \qquad}                                                     \tag{1}
$$
$A,B$ 为[热核稿 (1)–(3)](thermal.md)规定的两枚径向核，第二式由第一式直接换单位。对其它固定 $\ell\ne1$，若另有[频率下盖 (3)](frequency.md)，结论相同。这里的 $\lambda$ 不先指定为任何场的幂指数。另一必要条件见文末 (10)。

## 欧氏运动的导数零空间

令 $S=\operatorname{supp}h$，$O=\{h>0\}$，$\Delta=P_V-P_U$ 亦表其极化。记 $\mathcal D$ 为由平移生成元 $\partial_i$ 和转动生成元 $x_i\partial_j-x_j\partial_i$ 的有限乘积及线性组合构成的算子代数。对 $D_1,D_2\in\mathcal D$ 及 $g\in C^\infty_c(O)$，有
$$
                      \Delta(g,D_1 h,D_2 h)=0 .                    \tag{2}
$$
补充非交换情形的细节。$K(u,v)=\Delta(h,u,v)$ 在 $S$ 上半正定，且 $K(h,\cdot)=0$ 于 $S$，用[频率稿 (6)](frequency.md)之前的条件。取任一刚性运动的无穷小生成元 $X$，记 $h_t=e^{tX}h$。有 $K(h_t,h_t)=K(h,h_{-t})$，右侧所有零点导数为零，因为 $X^j h$ 支于 $S$。设所有长度小于 $m$ 的乘积作用于 $h$ 都在 $K$ 的零空间。对左侧求 $2m$ 阶导数，只有 $\binom{2m}m K(X^m h,X^m h)$ 可能不为零，故该项也为零。由半正定及极化，所有 $m$ 个生成元的全对称乘积作用于 $h$ 均在零空间。任一顺序乘积与其全对称化之差由较短的乘积线性组合给出，逐次换相邻因子即可，因为任意两个生成元的交换子仍为生成元的线性组合。这完成归纳。最后沿共同刚性运动求导，把第一槽 $h$ 上的任一生成元逐个移到另两槽。$g$ 的导数仍支紧含于 $O$，即得 (2)。复系数时按各实、虚部分开延拓。

## 高频二阶型的精确首项

取实 $g\in C^\infty_c(\mathbb R^3)$。将 $N_U,N_V$ 在一枚固定大频率球内改成正的光滑函数，外面保持原值，改后的平方根记为 $n_U,n_V$。由频率稿 (1)、(3) 可以如此选取，且
$$
        n_Z(\xi)^2\asymp w_Z(|\xi|),\qquad
        |\partial^\beta n_Z(\xi)|
             \lesssim_\beta n_Z(\xi)(1+|\xi|)^{-|\beta|}
                                             \quad(|\xi|\ge1).
$$
$w_Z(r)=r^{-3}A_Z(1/r)$，两场的 $w_Z$ 互相可比。以 $D=-i\nabla$ 写 Fourier 乘子。若光滑 $u_j$ 均支在同一紧集内，$\phi_j=n_V(D)u_j$ 在 $L^2$ 有界且弱趋零，则
$$
    6P_Z(g,u_j,\overline{u_j})
                 =\int W_Z^g(x)|n_Z(D)u_j(x)|^2\,dx + o(1),
                                 \qquad W_Z^g=B_Z*g.               \tag{3}
$$
这是单场式。$g$ 可任意固定，误差不声称对一列高频 $g$ 一致。

以下给估计以说明 (3) 没有假定伪微分椭圆性。二阶核 $6P_Z(g,\delta_x,\delta_y)$ 在 $x,y$ 各乘固定光滑紧支截断，截断在 $u_j$ 支撑的一个固定邻域为一。令 $a=x-y$。在 $|a|\le1$，去掉光滑项 $(K_Z*g)(x)+(K_Z*g)(y)$ 及主项 $-A_Z(|a|)W_Z^g(y)$ 后，余核 $R$ 满足
$$
       |\partial_y^\alpha\partial_a^\beta R(y+a,y)|
               \le C_{\alpha,\beta}|a|^{\eta-|\beta|}A_Z(|a|),
                                         \qquad \eta>0              \tag{4}
$$
这里 $\partial_y$ 在 $a$ 固定时取，截断同乘于各项。证明先略去截断，令第三枚点为 $y+c$。全部 $\partial_y$ 只落在 $g(y+c)$。在 $|c|\gg|a|$ 用[热核稿 (4)](thermal.md)，该稿末段按所需任意固定阶取插值阶数充分大，余幂可统一取该稿 (1) 幂的一半。对 $|c|^{-\eta}B_Z(|c|)$ 求积即可。在 $|c|\lesssim|a|$ 用光滑分割，粗费用为 $C |a|^3 K_Z(|a|)$，每次求导至多再付 $C/|a|$。具体在 $|c-a|\ll|a|$ 的分片换成 $c-a$ 作自由变量，移动 $a$ 只改变外腿及光滑因子，热核稿 (5) 的证明给出任意固定阶的外距导数上盖。在 $|c|\ll |a|$ 的分片保留 $c$，同样作外腿。显式二点项 $K_Z(|c-a|),K_Z(|c|)$ 可各自用相同换元直接处理，$A_Z(|a|)B_Z(|c|)$ 也有上述积分费用。全部可比的分片用热核稿 (8)。各截止导数按 $|a|^{-1}$ 计价，$|a|^3 K_Z(|a|)\lesssim |a|^{3-p_+}A_Z(|a|)$。以上步骤在分离紧集上可先挖去两枚碰撞球再按局部可积上盖恢复。远离 $a=0$ 时同样证明局部光滑性。这就得到 (4)。

在 $a$ 上作光滑二幂分层，$y$ 和 $a$ 分别分部积分。对 $R$ 的两槽 Fourier 核有
$$
   |\widehat R(\xi,-\zeta)|\le
      C_N(1+|\xi-\zeta|)^{-N}(1+|\xi|)^{-\eta} n_V(\xi)^2 .       \tag{5}
$$
每个半径 $s\le1$ 层的第二个费用可先取 $C_k s^{3+\eta}A_Z(s)(1+s|\xi|)^{-k}$，按热幂求和即可。将该核除以 $n_V(\xi)n_V(\zeta)$ 后给出紧算子。因为 $n_V(\xi)/n_V(\zeta)\lesssim (1+|\xi-\zeta|)^C$，取 $N$ 大，先切掉大差频再用 $(1+|\xi|)^{-\eta}$ 切掉共同高频，两侧行积分使算子范数误差趋零。剩下的有界频域上是平方可积核。光滑项同理。

主项中可把 $-A_Z$ 换成乘子 $n_Z^2$ 的卷积核，差为光滑函数，因其 Fourier 差是紧支分布。作用在原支撑内时截断为一。于是该项为 $\langle n_Z(D)^2u_j,W_Z^g u_j\rangle$，或其共轭。将 $n_Z(D)$ 的一份移到另一侧，交换误差也给紧算子。确实对任一光滑紧支函数 $\chi$，
$$
          [n_Z(D),\chi]n_V(D)^{-1}
$$
在 Fourier 侧的核由 $\widehat\chi(\xi-\zeta)$ 乘 $(n_Z(\xi)-n_Z(\zeta))/n_V(\zeta)$ 给出。同 (5) 先去大差频，有界差频时该比值在高频趋零。$W_Z^g$ 光滑，可先乘截断。$n_Z(D)u_j$ 在原紧集任一固定邻域之外的二次质量趋零，因为在原支撑上为一的截断与乘子的上述交换子紧。故最终可去掉 $W_Z^g$ 的截断。这证明 (3)。

## 方向与位置

取 $j\to\infty$，
$$
        u_j=\frac{(-\Delta_{\mathbb R^3})^j h}
                    {\|n_V(D)(-\Delta_{\mathbb R^3})^j h\|_2},
        \qquad \phi_j=n_V(D)u_j,\qquad \psi_j=n_U(D)u_j .
$$
$\phi_j$ 为单位向量，频率逃离每个有界集。确实 $h$ 非零紧支，Fourier 变换在任一大频环有正二次质量，比较固定频球与一枚更大的固定环即可。$\psi_j$ 同样弱趋零且一致有界。

在子列上有两份支于 $S\times\mathbb S^2$ 的有限正测度 $\rho,\sigma$，$\rho$ 是概率。若 $\chi$ 光滑紧支，$p$ 为连续球面函数，记 $p_0(D)$ 为符号 $p(\xi/|\xi|)$ 的乘子，则
$$
 \begin{aligned}
        \langle\phi_j,\chi p_0(D)\phi_j\rangle
                             &\longrightarrow\int\chi(x)p(\theta)\,d\rho,\\
        \langle\psi_j,\chi p_0(D)\psi_j\rangle
                             &\longrightarrow\int\chi(x)p(\theta)\,d\sigma,
                  \qquad 0\le\sigma\le\lambda\rho .
 \end{aligned}                                                       \tag{6}
$$
为证，取可数稠密表对角选取，算子范数至多 $\|\chi\|_\infty\|p\|_\infty$。$p_0(D)$ 与光滑紧支乘子的交换子紧，按 (5) 后的同一证明，先取光滑 $p$ 再作一致逼近。故 $\chi,p\ge0$ 时极限非负，可分别取平方根移到两侧。该正双线性型给出积空间上的正测度。具体地，对有限和 $f(x,\theta)=\sum_i\chi_i(x)p_i(\theta)$，把各 $p_i$ 用同一球面非负单位分割下的采样值近似，若 $f\ge0$ 则所得和的极限非负。由正性得上确界范数控制，再在积空间稠密延拓。位置支撑及质量由 (3) 后的交换子论证。又 $\psi_j=(n_U/n_V)(D)\phi_j$，此乘子与空间截断同样可交换到紧误差。任一非负积测试下，用高频 $n_U^2/n_V^2\le\lambda+o(1)$，低频质量趋零，即得 (6) 末项。

对 $\chi=W_Z^h$ 可以乘空间截断后使用 (6)。由 (2)、(3) 在 $g=h$ 的版本，有
$$
          0=\int W_V^h\,d\rho-\int W_U^h\,d\sigma .
$$
这里 $g=h$ 的 (2) 可直接用 $K$ 的零空间，亦可用内截断。由[频率稿 (4)](frequency.md)，$W_V^h\ge\lambda W_U^h$ 于 $S$。又 $W_U^h$ 在 $S$ 上有正下界，因此
$$
         \sigma=\lambda\rho,\qquad
            W_V^h=\lambda W_U^h\quad \rho\text{ 几乎处处}.          \tag{7}
$$

## 转动给出横向位置

在方向、位置变量上写 $l=x\times\theta$。对任意满足 $P(-\theta,-l)=P(\theta,l)$ 的实多项式 $P$ 及 $g\in C_c^\infty(O)$，有
$$
           \int |P(\theta,x\times\theta)|^2
                       (W_V^g-\lambda W_U^g)(x)\,d\rho=0 .          \tag{8}
$$
这里没有使用任意位置乘子保持零空间。对 $P$ 的一枚 $2k$ 次单项式，把每个 $\theta_i$ 换作 $D_i$、每个 $l_i$ 换作 $(x\times D)_i$，任意固定顺序乘起来，作用在 $(-\Delta_{\mathbb R^3})^{j-k}h$ 上，除以 $u_j$ 的同一分母，再按各单项式求和，记为 $v_j$。它仍是 $\mathcal D$ 中的算子作用于 $h$。展开后首项正是把 $P$ 按 $x$ 与 $\theta$ 分开写成有限和，对 $u_j$ 作方向乘子再乘空间多项式，低阶项另带至少一个 $|\xi|^{-1}$。由于原向量支在 $S$，可在总和外乘一枚固定光滑截断。低阶项施以 $n_Z(D)$ 后在 $L^2$ 趋零，具体在 $|\xi|\ge1$ 用高频逃逸和交换子紧性，在 $|\xi|\le1$ 直接用 $\widehat u_j$ 的 $|\xi|^{2j}$ 因子。高阶项施以 $n_Z(D)$ 后则可交换到 $\phi_j$ 或 $\psi_j$ 上。故 (3) 也适用于 $v_j$，其两份测度恰为 $|P|^2\rho, |P|^2\sigma$。用 (2)、(7) 得 (8)。

取 $\rho$ 支撑内任意 $(x_*,\theta_*)$，$l_*=x_*\times\theta_*$。可以用偶多项式同时把 $\theta$ 和 $l$ 限于 $(\theta_*,l_*)$ 与 $(-\theta_*,-l_*)$ 附近。例如取
$$
        P_m=\left(1-\epsilon
         \big(\|\theta\theta^T-\theta_*\theta_*^T\|^2+
                       \|\theta l^T-\theta_*l_*^T\|^2\big)\right)^m
$$
其中矩阵范数取 Frobenius 范数，$\epsilon>0$ 足够小使括号在紧支撑上非负。按 $|P_m|^2$ 重新加权 $\rho$ 并归一，任一弱极限投到位置空间后给一枚支在直线 $x_*+\mathbb R\theta_*$ 上的概率 $\tau$。对两个方向的同时翻号不改变该直线。由 (8) 得
$$
                (B_V-\lambda B_U)*\tau=0
                                       \qquad\text{于 }O.          \tag{9}
$$

## 解析延拓与远侧热核

$B_Z(r)$ 对 $r>0$ 实解析。确实[热核稿 (9) 的层插值证明](thermal.md)给出 $T_Z(\delta e_2,0;s e_1)$ 在每个正紧段上一致正宽度的复邻域，模至多 $C\delta^{-N}$。除以 $A_Z(\delta)$ 后仍为多项式上盖，实轴上逼近 $B_Z(s)$ 的误差为 $O(\delta^\gamma)$。对相邻二幂的差再用该稿的半盘两常数估计，缩小固定比例邻域后绝对可和。因此 (9) 的左边在整条直线之外实解析，因积分测度有紧支撑。直线补集连通，且它与 $O$ 相交，故该卷积在线外恒零。卷积局部可积，于是也作为分布为零。

$B_V-\lambda B_U$ 的 Fourier 变换在穿孔空间是光滑径向函数，由[角向稿 (8) 的证明](angular.md)给出。对任何垂直于 $\theta_*$ 的非零频率 $\xi$，$\widehat\tau(\xi)=e^{-i x_*\cdot\xi}\ne0$。故上述径向函数在每个非零半径为零。差核只能是多项式，又在无穷远衰减，因而恒零。得 (1)。

## 仍须排除的高频集中

由 (6)、(7)，对上面的整个导数列有
$$
        \lim_{j\to\infty}
          \frac{\int |\xi|^{4j}n_U(\xi)^2|\widehat h(\xi)|^2d\xi}
               {\int |\xi|^{4j}n_V(\xi)^2|\widehat h(\xi)|^2d\xi}
                     =\lambda .                                    \tag{10}
$$
因为任意子列均可作同一提取。若另有 $N_U(r)/N_V(r)\to\lambda$ 于 $r\to\infty$，则不可能取等。将两场的 $A_Z(s/R)/A_V(1/R)$ 沿任意 $R\to\infty$ 取极限，负 Fourier 变换之比由该假设和[频率稿 (3)、(5)](frequency.md)确定为 $\lambda$。两条极限核之差扣去此比例只可能是多项式，其严格次线性增长和零值排除此项。故 $A_U(s)/A_V(s)\to\lambda$ 于 $s\downarrow0$。于是 $A_Z B_Z\asymp K_Z$ 的同一倍率比趋一，与[二点迭代 (9)](../covariance/shape.md)矛盾。

所以若仍有光滑紧支取等，必有远腿的精确离散齐次、近腿的频率比振荡和 (10) 的导数质量向上极限集中。这里没有以 (10) 单独推出频率比收敛，也尚未推广到任意奇异测度。
