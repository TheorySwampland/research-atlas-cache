# 圆线强场余项的幂速与非匀剖面的常数项消去

## 1　带二次弦距的强场幂速

取任意实际磁切线 $X$，单位圆 $z(\theta)$，弦距 $r=|z(\theta)-z(\psi)|$，$C_f$ 用[两弧总量 (1)](lineentropysum.md)。沿用该稿、[弯曲管稿 (1)](lineentropycurve.md)的候选输入。以下为纸面候选。存在统一 $\xi>0$ 使
$$
   \boxed{\qquad t^2\int r^2 C_{t}(d\theta\,d\psi)
           \le C t^{-\xi},\qquad t\ge1 .\qquad}                     \tag{1}
$$
由 GHS，$C_t$ 可以换成任何 $f\ge t$ 的 $C_f$。

固定大 $t$，取 $a=C_0 t^{-1/(1-\alpha)}$，$C_0$ 充分大。把圆分为长度介于 $a$ 和 $2a$ 的小弧。$r\lesssim a$ 区域以 $G_X\le C r^{-2\beta}$ 上盖，付 $C t^2 a^{3-2\beta}\ll1$，对 $a$ 的净指数为 $1+2\alpha-2\beta>0$。对间隔 $k$ 个小弧的两块 $A,B$，$k$ 大于固定常数，按短路计数，下证
$$
                        t^2 C_t(A\times B)\le C k^{-2-2\eta'} .    \tag{2}
$$
在格上给其余圆弧加剂量 $t$，$A,B$ 上各自在 $0$ 到 $t$ 之间积分。将弧长推到最近格点作为离散测度。由 GHS，所积混合二阶导下盖于终点值，积分是加这两块场的对数配分交叉比。后者由两块之间全资料对数密度上盖控制。

具体地，两块各以半径 $O(aR)$ 的格盒包住，向外预测至半径 $c k a R$ 的两张互离壁，$c>0$ 充分小。在所用的两个开环中，纵坐标每个切片上有一枚站场至少为 $c' t/(R g_R)$，因轴向长度一格的截面由有界多个格点接收至少一格的弧长，切向在局部图中有统一正的轴投影。取 $C_0$ 充分大，由滑动幂达到[弯曲管稿 (1)](lineentropycurve.md)的下界。圆的局部扁平性由 $c$ 保证。在两端分别对任意归一正读数使用该稿，再由条件独立如[沿线谱稿 (4)](lineentropygap.md)，两因子相乘即得 $C k^{-2-2\eta'}$。固定比例缓冲另给概率比下界，故可转为对数。先对每固定 $t$ 送格极限，按两弧稿传终点协方差，得 (2)。

每个 $k$ 有 $O(1/a)$ 对，乘弦距平方后求和至多
$C a\sum_{k\le C/a} k^{-2\eta'}$，证得 (1)。

## 2　任意真实切线的非匀压力

记 $P_X(f)=\log Z_X(z_*(f\,d\theta))$，定义
$$
 \begin{split}
    \mathcal P_X(f)&=P_X(f)+\tfrac12 K_X(f,f),\\
      K_X(f,f)&=b_X\int f^2\,d\theta-\tfrac12
       \int G_X(z(\theta)-z(\psi))
              (f(\theta)-f(\psi))^2\,d\theta\,d\psi .
 \end{split}
$$
$b_X$ 可取任意常数，以下差不依赖它。对任一正的 Lipschitz 线剖面 $f\ge c>0$，
$$
 \boxed{\quad
   \mathcal P_X(tf)
     -\frac1{2\pi}\int \mathcal P_X(t f(\theta)\mathbf1)\,d\theta
                     =O_f(t^{-\xi}) .\quad}                        \tag{3}
$$
关键在于付出**两次**剖面差，避免一阶弦距积分的临界问题。

把圆按等弧长分为 $N$ 片，先令 $f_i$ 为每片中点值，$f_N$ 为对应阶梯函数。上述二次型对它有限，因跳点处跨边积分只需 $2\beta<2$。记 $\mathcal P_X$ 限制到这 $N$ 个变量后为 $P$，不同坐标的混合导数 $P_{ij}$ 就是两片的 $C$ 质量，非负且逐坐标递减，可由互离截短再单调取极限。旋转不变性给常数表 $\mathbf u=u\mathbf1$ 上 $P_i(\mathbf u)=N^{-1}\frac{d}{du}P(\mathbf u)$。

取 $0<b<c/2$，$w_i=f_i-b$，$F_i(s)=b+s w_i$，沿 $0\le s\le1$ 积分。比较 $P_i(tF(s))$ 和 $P_i(tF_i(s)\mathbf1)$，在两者之间作直线插值。则
$$
 \begin{split}
 &P(tf_N)-\frac1N\sum_iP(t f_i\mathbf1)\\
 &\quad=t^2 \int_0^1ds\int_0^1du\ s
           \sum_{i\ne j} w_i(w_j-w_i)H_{ij}^{\,i}(s,u),\\
 &H_{ij}^{\,i}(s,u)=
     P_{ij}\!\left(t[u F(s)+(1-u)F_i(s)\mathbf1]\right).
 \end{split}                                                       \tag{4}
$$
将 $i,j$ 与 $j,i$ 的两项合并。写 $d_{ij}=|w_i-w_j|$，除去外面的 $s$，所得绝对值至多
$$
        d_{ij}^2 P_{ij}(tb\mathbf1)
           + C_f d_{ij}|H_{ij}^{\,i}(s,u)-H_{ij}^{\,j}(s,u)|.
$$
第二项还可通过 $s$ 积分再赢一次 $d_{ij}$。确实两背景在同一个 $s$ 时每坐标之差至多 $t d_{ij}$，而各自沿 $s$ 的速度逐坐标至少 $tc/2$。故由 GHS，一条曲线上的 Hessian 值被另一条在 $s\pm 2d_{ij}/c$ 的值夹住。边界条带用 $P_{ij}(tb\mathbf1)$；中间对单调函数的平移差作积分得
$$
          \int_0^1|H_{ij}^{\,i}-H_{ij}^{\,j}|\,ds
                    \le C_f d_{ij}P_{ij}(tb\mathbf1).
$$
大位移时直接用平凡界同样成立。于是 (4) 的绝对值至多
$$
          C_f t^2\int (f_N(\theta)-f_N(\psi))^2
                                  C_{tb}(d\theta\,d\psi).
$$

固定 $t$ 送 $N\to\infty$。在弧距大于一片长度处，剖面差至多 $C_f r$。更近时只有跨片点对，差至多 $C_f/N$，由真空核上盖，其二次差积分至多 $C_f N^{2\beta-3}$。故二次型及右端积分收敛，$P_X$ 项由[有限线源 (3)](lineentropyfield.md)连续。用 (1) 即证 (3)。

## 3　固定端的普适常数

若 $X=Q$ 是伸缩固定端，取[圆线稿 (1)](lineentropycircle.md)的有限部分，即 $b_Q=K(\mathbf1,\mathbf1)/(2\pi)$。该稿 (2) 和此处 (1) 给
$$
  |\log g(R)+B_Q|+|D\log g(R)|\le C R^{-p\xi},
                   \qquad p=1-d .
$$
再用该稿第 4 节的一维积分，$H(R)+c_Q R+B_Q$ 和 $DH(R)+c_Q R$ 也有同一余幂。故由 (3) 及[真实直线压力 (3)](lineentropypressure.md)，
$$
 \boxed{\qquad
       \mathcal P_Q(tf)+\int_0^{2\pi}\mathcal T_Q(t f(\theta))\,d\theta
                   =-B_Q+O_f(t^{-\xi}).
          \qquad}                                                  \tag{5}
$$
这个有限常数不随沿线局部正磁化强度的光滑调制改变。式 (3) 对移动体切线同样有效，留下的恰是各点在**均匀圆场**下的标量压力。尚未控制这一标量有限部分随体尺度的变化方向。
