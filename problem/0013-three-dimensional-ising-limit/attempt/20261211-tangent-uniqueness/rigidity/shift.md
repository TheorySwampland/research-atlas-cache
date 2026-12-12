# 只删格柱上的一个方向得到轴向谱读数

固定三维最近邻临界零场自由态，沿用[一维越界稿](ladder.md)的 $c_n$，取其中任一固定 $t\ge t_0$。在横截面为 $(\mathbb Z/N\mathbb Z)^2$ 的无限格柱上取[对称传递矩阵](../harnack/transfer.md)，最大特征值归一为一，单位正向量为 $u$。以下 $T$ 表示其在**翻号奇子空间**的限制，所有特征值都在 $(0,1)$。

给定正整数 $n\to\infty$，允许 $N=N(n)$ 任意满足 $N/n\to\infty$。取 $L=\lfloor\sqrt{nN}\rfloor$，在横截面中央取边长 $L$ 的方形 $B$。定义向量和矩阵
$$
 V(\xi)=u(\xi)L^{-1}\sum_{z\in B}\xi_z,\qquad
 K=T^{-1}+T-2I,\qquad U=(T^{-1}-T)^{1/2}V .
$$
$K_\perp$ 表示将 $K$ 正交压缩到 $U^\perp$，即把两端都投影后只在该子空间取矩阵。记
$$
   \Lambda(x)=\exp[-\operatorname{arcosh}(1+x/2)]
               \qquad(x>0).
$$

**结论。** 以下两项均在 $[0,1]$，且与原格轴向系数同时满足
$$
 \begin{aligned}
   \operatorname{Tr}T^n
      -\operatorname{Tr}\Lambda(K_\perp)^n
       &= n c_n+o(1),\\
   \operatorname{Tr}T^n
      -\operatorname{Tr}\Lambda(K+t^{-1}UU^\top)^n
       &= n c_n+o(1).
 \end{aligned}                                                       \tag{1}
$$
故可固定 $N=n^2$。方差归一的二点唯一，等价于任一个所示迹差有极限，指数 $\Delta$ 为 $3/2$ 减去该极限。这给出不需先取无限横截面的判据，尚未证明迹差收敛。与[越界稿](ladder.md)的等价判据相比，(1) 自身无需二点切线的径向性，下面直接用[双侧严格界](upper.md)、[接线单臂](../core/wired.md)及 Fourier 导数估计。

## 有限柱的行列式

写 $H_N(l)=\langle V,T^{|l|}V\rangle$。这是相隔 $l$ 层的两份平面磁窗的协方差，由 Perron 公式得到。其一维谱为
$$
 B_N(\theta)=\sum_l e^{il\theta}H_N(l)
       =\langle U,(K+\omega(\theta) I)^{-1}U\rangle,
       \qquad\omega(\theta)=2(1-\cos\theta).
$$
上式只需对每个 $0<\lambda<1$ 求 $\sum_l\lambda^{|l|}e^{il\theta}$。因此
$$
 \begin{aligned}
 B_N(\theta)&=\|U\|^2
       \frac{\det(K_\perp+\omega I)}{\det(K+\omega I)},\\
 B_N(\theta)+t&=t
       \frac{\det(K+t^{-1}UU^\top+\omega I)}{\det(K+\omega I)} .
 \end{aligned}
$$
正整数 $n$ 时，$\log(x+\omega(\theta))$ 的第 $n$ 个 Fourier 系数为 $-\Lambda(x)^n/n$。用 $x+\omega=\Lambda(x)^{-1}|1-\Lambda(x)e^{i\theta}|^2$ 即得。故 (1) 两个左边分别是 $\log B_N$ 与 $\log(B_N+t)$ 的第 $n$ 个系数乘 $n$。由压缩或秩一扰动的特征值交错，均在 $[0,1]$。以下证明它们与原格系数之差趋零。

## 层间损失只需在中间大小的窗中测量

记 $q(r)=G(re_1)$，$\chi_r=\sum_{|x|_\infty\le r}G(x)$。写 $p_+<2$ 为 $\chi$ 的滑动上指数，取 $\gamma=2-p_+>0$，于是
$$
       q(R)/q(r)\lesssim (r/R)^{1+\gamma}\qquad(R\ge r\ge1).
$$
定义真正的无穷平面差
$$
     H_*(l)=\sum_{z\in\mathbb Z^2}[G(0,z)-G(l,z)]
        = \int_{-\pi}^{\pi}(1-\cos(l\theta))g(\theta,0,0)
                                            \frac{d\theta}{2\pi}.    \tag{2}
$$
该式只对差求和。核验绝对收敛时使用以下梯度界
$$
     |G(x+e_1)-G(x)|\le C q(r)/r,\qquad r=|x|_\infty\ge2 .
$$
由[全环面导数界](walk.md#全环面的乘子估计)作二幂分解即可。在频率 $\asymp 2^j/r$ 的壳上，乘子 $(e^{ik_1}-1)g(k)$ 的绝对积分由 $C(2^j/r)^4\chi_{1\vee(r/2^j)}$ 上盖，$j\ge0$ 时沿最大空间坐标分部积分六次另乘 $C2^{-6j}$。两尾可和，给所需界。因此对 $D\ge l\ge1$，
$$
  \sum_{|z|_\infty>D}|G(0,z)-G(l,z)|
                  \lesssim l\sum_{s\ge D}s q(s)\lesssim lDq(D),    \tag{3}
$$
中间只在二幂壳上求和。等式 (2) 右侧的横频连续性由 $(1-\cos(l\theta))g(\theta,k')$ 的一致可积上盖给出，可在横频取零得到等式。

对每个固定整数 $m\ge1$，有
$$
     H_N(0)-H_N(mn)=H_*(mn)+o_m(\chi_n/n).                           \tag{4}
$$
先比较柱与全格。在两层窗所及的区域内，柱二点和全格二点的绝对差至多 $Cq(N)$。确实，以一只固定比例 $N$ 的完整格盒包住这两窗，使各站到盒边的距离仍为固定比例 $N$。两个宿主的零场二点都由该盒自由二点从下控制，由该盒全正边界二点从上控制。前者用 GKS，后者把边界接成同一个自由点再用 GKS。两界之差至多两端正边界磁化的积，由外场截断协方差比较及[全尺度正臂](../higher/bootstrap.md)至多为 $Cq(N)$。所以归一磁窗的两点差为 $O(L^2 q(N))$。相对 $\chi_n/n\asymp n^2q(n)$ 的费用至多
$$
                     C(L/n)^2(n/N)^{1+\gamma}\lesssim(n/N)^\gamma .
$$

在全格中，两窗的卷积给横向权 $w_L(z)=|B\cap(B-z)|/L^2$。对任意固定 $D\ge m$，在 $|z|_\infty\le Dn$ 上 $1-w_L(z)\le C Dn/L$，该区内两个核的绝对和由 $C_D n^2q(n)$ 上盖，使用 $\chi$ 的滑动下指数大于一。其余区域由 (3) 至多贡献 $C m D^{-\gamma} n^2q(n)$。先取 $n\to\infty$ 再取 $D\to\infty$，证明 (4)。

## 由差恢复尺度频率

设 $\mu_N$ 为 $T$ 在 $V$ 上的谱测度，则
$$
 B_N(\theta)=\int_{[0,1)}
        \frac{1-\lambda^2}{1-2\lambda\cos\theta+\lambda^2}
                          \,\mu_N(d\lambda).
$$
原轴谱 $B_*(\theta)=g(\theta,0,0)$ 也有同样表示，记测度为 $\mu_*$，总量可无穷。这由轴向 Stieltjes 表示逐原子换元给出，分母的参数为 $(1-\lambda)^2/\lambda$，常数项对应 $\lambda=0$。参数零处无极点质量，因为 $\theta^2 B_*(\theta)\to0$ 由 $p_+<2$ 保证。由 (2) 与 Tonelli，
$$
     H_*(l)=\int(1-\lambda^l)\,\mu_*(d\lambda).
$$

将 $\mu_N,\mu_*$ 分别乘 $(n/\chi_n)(1-\lambda^n)$，按 $z=\lambda^n$ 推到 $[0,1]$。所得两份有限测度的总量一致有界，由 (2) 的尺度比较及 (4) 可知。两者的任一固定 $k$ 阶矩之差趋零，这是 (4) 在 $m=k+1$ 和 $m=k$ 的差。因此任一连续测试的差也趋零。固定 $x\ne0$，下列函数在 $0\le z\le1$ 一致收敛
$$
     \frac{1-\lambda^2}{n(1-\lambda^n)
                   (1-2\lambda\cos(x/n)+\lambda^2)}
       \longrightarrow
       \frac{2v}{(1-e^{-v})(v^2+x^2)},\qquad v=-\log z .
$$
右边在 $v=0$ 取 $2/x^2$，$v=\infty$ 取零。确实，左边亦为 $\sinh(v/n)/[n(1-e^{-v})(\cosh(v/n)-\cos(x/n))]$，在 $v$ 有界处连同可去端点作 Taylor 展开，在 $v\ge1$ 用 $C(v^{-1}+n^{-1})$ 上盖。故
$$
             \bigl(B_N(x/n)-B_*(x/n)\bigr)/\chi_n\longrightarrow0 .  \tag{5}
$$
因 $B_*(x/n)\asymp_x\chi_n\to\infty$，任给 $b\in\{0,t\}$，$\log(B_N(x/n)+b)-\log(B_*(x/n)+t)\to0$。

## 取回单个 Fourier 系数

写 $c_{j,N,b}$ 为 $\log(B_N+b)$ 的第 $j$ 个 Fourier 系数，置 $d_{j,n}=c_{j,N,b}-c_j$。由[互补单调性](ladder.md#两列互补的递减系数)，
$$
             |j d_{j,n}|\le1,\qquad
             |(j+1)d_{j+1,n}-j d_{j,n}|\le2/j.                     \tag{6}
$$
取两个固定正数 $u,v$。用实参数分别为 $e^{-u/n},e^{-v/n}$ 的圆盘 Poisson 核对两个对数谱之差作积分，再相减，得到
$$
                \sum_{j\ge1}(e^{-uj/n}-e^{-vj/n})d_{j,n}\to0.       \tag{7}
$$
确实，在 $\theta=x/n$ 用 (5)。正 Stieltjes 函数 $B$ 有 $B(z_1)/B(z_2)$ 介于 $1$ 和 $z_2/z_1$ 之间，故对数差减去其在 $x=1$ 的值后由 $C(1+|\log|x||)$ 上盖，换元后的 Poisson 核有 $C_{u,v}/(1+x^2)$ 上盖。两者之积可积，常数项在相减中消去。

由 (6)，函数 $\lfloor nr\rfloor d_{\lfloor nr\rfloor,n}$ 在 $r>0$ 的每个紧区间局部一致可抽取，取极限 $D(r)$。用 (6) 控制两尾，(7) 给
$$
             \int_0^\infty(e^{-ur}-e^{-vr})D(r)\frac{dr}r=0 .
$$
对 $u$ 微分，得 $D$ 的 Laplace 变换恒为零。由唯一性及连续性 $D=0$。特别地在 $r=1$ 得 $n d_{n,n}\to0$，证明 (1)。此步骤保留了一个确定的序号，没有再作宽带平均。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
