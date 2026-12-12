# 非磁重数在远质量窗上的必要条件

Lacia，ising-11。固定[短长度可达性](reach.md)所用的题定三维临界最近邻实际切线、增广网、幂二点、时间轴有限宽及上游。以下把该稿 (3) 中的指数质量图大幅放宽。这里用的 Fourier 观察先独立证明。

## 频率缺口和对数积分

设 $\nu$ 是实线上非零有限复测度，取 Fourier 相位 $e^{itx}$，有 $\widehat\nu(t)=0$ 于 $|t|<T$，$T>0$。对任意两两不交的区间 $I_j=[x_j-l_j,x_j+l_j]$，$8\le l_j\le |x_j|/2$，记
$$
              d_j=|\nu|(I_j)/\|\nu\|_{\rm TV}.
$$
则
$$
        \boxed{\qquad
           \sum_j \frac{l_j}{1+x_j^2}
               \min\left\{l_j,\log\frac1{d_j}\right\}<\infty .
                         \qquad}                                    \tag{1}
$$
约定 $\log(1/0)=+\infty$。可以只取负频率区间，或只取正频率区间。

把测度归一为总变差一，令 $F(z)=\int(x-z)^{-1}\,d\nu(x)$。在两个半面将核写成正或负半光线上的 Laplace 积分，由缺口给
$$
                  |F(z)|\le|\Im z|^{-1}e^{-T|\Im z|}.
$$
两个半面中至少有一个不恒为零，否则两侧相减得到每个 Poisson 平滑均为零。反射坐标后可设上半面不恒为零。其在高度一的读数满足
$$
                 \int_\mathbb R
                        \frac{-\log|F(x+i)|}{1+x^2}\,dx<\infty .
                                                                    \tag{2}
$$
事实上 $F(z+i)$ 在上半面有界且模至多一，取一个非零点作圆心，用映到单位盘的分式变换。在每个同心小圆上 $-\log$ 模的平均至多为圆心的值，取 Fatou 即得实轴上对该点调和测度的有限积分。调和测度与 (2) 的权可比。下半面则用高度负一。

从 $F$ 去掉 $I_j$ 中的测度得 $F_j$，它在 $|z-x_j|<l_j$ 全纯。在半径 $l_j/2$ 的圆周上，$|\Im z|=(l_j/2)|\sin\theta|$，有
$$
        \log |F_j(z)|
              \le \log 2-\log |\Im z|-
                     \min\left(T|\Im z|,\log(1/d_j)\right).
$$
取圆内 $|z-x_j|\le l_j/4$ 的 Poisson 上盖，其核相对圆周均匀分布有固定正上下界。$\log(1/|\sin\theta|)$ 可积，在 $|\sin\theta|\ge1/2$ 上最后一项给固定比例的损失。遂有
$$
     |F_j(z)|\le C l_j^{-1}
           e^{-c_T\min(l_j,\log(1/d_j))} .
$$
在 $|x-x_j|\le l_j/8$ 处取 $z=x+i$ 并补回删去的测度，代价至多 $d_j$，仍有
$$
     |F(x+i)|\le C e^{-c_T'\min(l_j,\log(1/d_j))} .
$$
在各个缩短后的不交区间上用 (2)，并用 $\sum_j l_j/(1+x_j^2)<\infty$，得到 (1)。这里只用 Laplace 表示及一次圆盘平均。

## 应用于奇次项

记 $\mathcal T_r,\mathcal N,P_\perp$ 同[可达性稿](reach.md)。设某个普通空间角零输入有非零质量奇次项，门槛按该稿。任取 $r>0$，任取普通内部向量 $h$ 使
$$
              h\perp\mathcal T_r,\qquad h_0=J^*h\ne0 .
$$
令 $h_1=P_\perp\mathbf1_{S=0}h$。取[该稿 (4)](reach.md)任一对短波
$$
             JH,\quad M JH+u,\quad u\in\mathcal N,\qquad
                  H\not\equiv0,\quad 0<a<r .
$$
**两份非磁向量都受限制**。给定任意互不相交的正质量窗 $I_j=[x_j-l_j,x_j+l_j]$，$8\le l_j\le x_j/2$，有
$$
       \boxed{\quad
       \sum_j\frac{l_j}{1+x_j^2}
          \min\left\{ l_j,
            \log^+\frac1{
                 \|\mathbf1_{I_j}(M)h_1\|\,\|\mathbf1_{I_j}(M)u\|}
                    \right\}<\infty .
             \quad}                                                 \tag{3}
$$
$h_1,u$ 不能有一个为零。更精确地，分母还可用复测度
$\langle h_1,\mathbf1_{dm}(M)u\rangle$ 在 $I_j$ 的全变差代替。

事实上 $\langle h_0,\cos(tm)H\rangle=0$ 在 $|t|<r-a$，微分后有 $\langle h_0,m\sin(tm)H\rangle=0$。第二枚短波给
$$
       \langle h_0,m e^{itm}H\rangle
                    +\langle h_1,\cos(tM)u\rangle=0
                                           \qquad(|t|<r-a).
$$
因此可取
$$
   \nu=\overline{h_0(m)}\,mH(m)\,d\rho(m)
                +\tfrac12(\gamma+\check\gamma),\qquad
   d\gamma(m)=\langle h_1,\mathbf1_{dm}(M)u\rangle ,
$$
第一项和 $\gamma$ 均只在正轴上，$\check\gamma$ 指反射推前，不作复共轭。此测度非零，因为奇部由第一项给出，而 $d\rho$ 无原子、$H$ 为非零整函数、$h_0\ne0$。在 $-I_j$ 上全变差只由 $\gamma/2$ 给出。用 (1) 和谱投影的 Cauchy 不等式即得 (3)。归一化常数只加有限项。

## 单窗列与闭包

任取固定 $0<c<1/2$。由 (3) 的不交子列可知
$$
       \log^+\frac1{\|\mathbf1_{[(1-c)L,(1+c)L]}(M)h_1\|}
                   =o(L) \qquad(L\to\infty),                       \tag{4}
$$
对 $u$ 亦然。因而只要存在一枚满足 $h\perp\mathcal T_r,\ J^*h\ne0$ 的 $h$ 和某列任意稀的 $L\to\infty$，在这列正质量窗上有 $\|\mathbf1_{[(1-c)L,(1+c)L]}(M)h_1\|\le C e^{-\epsilon L}$，其中 $\epsilon>0$ 固定，就排除全部质量奇次项。甚至在 $L=2^j$ 时只需指数 $\epsilon L/j$，并允许仅在一组调和级数发散的 $j$ 上成立。此处可先把 $c$ 缩到 $1/4$ 保证不交。每个窗以外的质量没有快降要求。

等价地，若有非零奇项，$B$ 为任意正质量集合，且其补集包含上述无穷多个相对正宽窗口，则
$$
        L^2(d\rho)\oplus0\ \subset\
           \overline{\{(J^*w,\mathbf1_B(M)P_\perp w):
                                             w\in\mathcal T_r\}} .
                                                                    \tag{5}
$$
证明对闭包取正交补，第二槽延为仅支在 $B$ 的向量，取 $h=Jh_0+\mathbf1_B(M)h_1'$。在 $B$ 的补集所含各窗口上应用 (4) 即可。可以取只留下很稀疏的删除窗，在其余全部质量上要求非磁逼近误差趋零。未得到普通范数有界的逼近，亦未给实际切线构造出所需的 $h$。
