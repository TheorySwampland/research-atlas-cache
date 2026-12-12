# 远角锥对单个极点记录只剩质量读数

Lacia，ising-c2-08。使用[远楔推进 (1)](far.md)、[远角锥列探测器 (1)–(3)](../screen/remote.md)、t16w [固定极点 (1)–(4)](../../20261211-conformal-locality/light/pole.md)及这些稿的候选前提。以下在一枚实际切线或这些上盖一致的切线列上作记录极限，未证明极限记录非零。

## 结论

沿用[远角锥稿](../screen/remote.md#记录区域和结论)的固定极点 $c_R$、$d_R\ge1$、内部静止自旋 $S$ 及共同的有限阶负质量图上盖。取
$$
        n_\theta=(1,e_\theta)/\sqrt2,\quad
        e_\theta=(\cos\theta,\sin\theta),\qquad
        b_\theta=p\cdot n_\theta,\quad
        p=(E,\mathbf p),\quad E=\sqrt{m^2+|\mathbf p|^2}.
$$
这里 $E$ 是物理能量的谱变量。取 $H\in C_c^\infty(\mathbb R^3)$ 为外部动量窗，允许复值。$z_{\theta,R}(H)$ 指在 $n_\theta$ 的适配标架读取 $b_\theta^2 H(p)c_R/d_R$，即先转原方向，再在实验室动量上乘窗。固定 Schwartz 窗也适用。$B_R$ 为一致有界算子，局域在某固定方向 $e$ 的远角锥
$$
           \mathbf x\cdot e>|t|+\epsilon|\mathbf x|+\ell_R,
              \qquad \epsilon>0,\qquad\ell_R\longrightarrow\infty .
                                                                    \tag{1}
$$
用该开集内小菱形生成的代数即可。

在任一列上可再取子列，使
$$
      d\nu_j(m)=\lim_R
           \|\mathbf1_{\{M\in dm,S=j\}}c_R/d_R\|^2,\qquad
      d\nu=\sum_{|j|\le2}d\nu_j
$$
按 $[0,\infty)$ 上的紧支连续测试收敛，允许极限在零点有质量。可同时取得同一可测函数 $a_B(m)$，$|a_B|\le\sup_R\|B_R\|$，使任意固定 $\theta,H_1,H_2$ 都有
$$
 \boxed{\quad
   \lim_R\langle z_{\theta,R}(H_1),B_R z_{\theta,R}(H_2)\rangle
     =\int d\nu(m)\,a_B(m)
        \int_{\mathbb R^2}\overline{H_1(p)}H_2(p)\,
                                      b_\theta^4\,\frac{d^2\mathbf p}{E}.
       \quad}                                                       \tag{2}
$$
在两槽方向**相同**的条件下，$a_B$ 同时与方向和质量壳上的动量无关。$B_R\ge0$ 时 $a_B\ge0$。$B_R=1$ 时取 $a_B=1$。未称两槽取不同方向时也有同一个标量公式，亦未证明 $a_B$ 等于真空读数。

特别，若两组方向和外窗使 (2) 的内积分作为 $m$ 的函数相等，则两个相应泛函在远角锥单位球上的范数差趋零。否则选见证算子列再取子列与 (2) 矛盾。包括将整份记录连同方向作任意一个固定 Lorentz 变换的情形，因动量壳测度和 $p\cdot n$ 都协变，零方向的正倍数可吸收到 $H$ 中。

## 有限自旋在共同质量标架上的极限

共同负图上盖给紧质量段上的测度上盖和无穷端的统一多项式上盖。取一份弱收敛子列即可得到 $\nu_j$。由[极点稿 (2)–(4)](../../20261211-conformal-locality/light/pole.md#五份角频率)，可去掉 $|S|>2$，固定测试的普通范数误差为 $o(1)$。在 $m>0$ 选择无空间转动的标准推进 $L(p)$，将静止向量送到 $p$。令 $\omega(p,\theta)$ 为 $L(p)^{-1}n_\theta$ 的空间单位方向，以复数表示平面向量。显式为
$$
         \omega(p,\theta)=
          \frac{m e_\theta+\mathbf p\big((\mathbf p\cdot e_\theta)/(E+m)-1\big)}
                        {E-\mathbf p\cdot e_\theta}.
                                                                    \tag{3}
$$
$\omega^j$ 的全体指数可同时反号，取决于自旋约定。对 $|j|\le2$，$b_\theta^2\omega^j$ 为至多二次三角多项式。对 $m=0$、$\mathbf p\ne0$、$b_\theta>0$，取 $\omega=-\mathbf p/|\mathbf p|$，在 $b_\theta=0$ 处令整个乘积 $b_\theta^2\omega^j=0$，得到连续延拓。因为 $b_\theta\le\sqrt2 E$，原点也无歧义。下文用到
$$
             |\partial_\theta\omega|
                 =\frac{m}{E-\mathbf p\cdot e_\theta}
                     \qquad(m>0).
                                                                    \tag{4}
$$
可由 (3) 微分，或对 $L(p)^{-1}n_\theta$ 的导数取 Minkowski 平方。该平方为 $-1/2$，而非零零向量的导数平方为负的时间分量平方乘单位方向导数模平方。这给 (4)。

写
$$
 \begin{gathered}
        d\lambda=d\nu(m)\,\frac{d^2\mathbf p}{E},\qquad
        w_j(m)=\frac{d\nu_j}{d\nu}(m),\qquad
        v_\theta(p)=(\sqrt{w_j(m)}\,\omega(p,\theta)^j)_{-2\le j\le2},\\
        Z_\theta(H)(p)=H(p)b_\theta^2 v_\theta(p).
 \end{gathered}
$$
$\|v_\theta\|=1$ 在几乎处处成立。由各自旋行的正交及 (3)，记录的所有有限 Gram 表逐项趋于 $L^2(d\lambda;\mathbb C^5)$ 中 $Z_\theta(H)$ 的 Gram 表。确实对固定紧支测试，先在 $\mathbf p$ 上积分，原点附近可由 $C/|\mathbf p|$ 支配，所得质量测试连续且紧支。此处未对质量轴选取连续重数标架，也未把趋零质量的方向因子按正质量统一微分。

令 $\mathcal K$ 是这些 $Z_\theta(H)$ 的复闭张成。再对可数表取子列，$B_R$ 的配对在极限中给 $\mathcal K$ 上有界算子 $A$，其范数至多 $\sup_R\|B_R\|$。由 Gram 表收敛和可分性，可取同一子列实现全部固定测试和方向。具体先在可数个角度及动量窗上取极限，再按极限 Gram 距离逼近每个指定的输入。$\mathcal K$ 约化时空平移。

## 全平移对角

先证明 $A$ 与全部时空平移对易。对任一固定非零转移 $d=(d^0,\mathbf d)$，存在一段非空开弧，使 (1) 落在方向 $n_\theta$ 适配的远楔内，且
$$
          d^0+\mathbf d\cdot e_\theta,\qquad
          d^0-\mathbf d\cdot e_\theta
$$
至少一份在该弧上严格同号。事实上方向在 $e$ 的小邻域内即有楔包含，非零转移时两份不可能在整段同时为零。可缩弧和取转移邻域使同一符号有统一余量。

对 Fourier 支撑在这份转移邻域里的 Schwartz 卷积核 $\kappa$，令 $C_R=\int\kappa(x)\tau_x(B_R)\,dx$。若该号为负，由[远楔降频](../../20261211-ising-kac-fold/mirror/remote.md#结论)在转过的轴上得
$$
           \|C_R z_{\theta,R}(H)\|\to0
$$
于弧中每个固定 $\theta$。只需保持实验室窗 $H$ 固定，转回原轴后它仍为固定 Schwartz 窗。任选弧中五个互异角，由至多二次三角多项式及 Vandermonde 可逆性，对全部固定 $\theta$ 也有此结论。正号则对伴随在第一槽使用。对紧含非零转移域的测试作有限分割，遂知每个极限平移配对的 Fourier 支撑仅在原点。配对有界，故常值。这里平移配对与极限的交换由固定平移可吸收到外窗及支配收敛给出。

将 $A$ 在 $\mathcal K^\perp$ 上按零延拓。其与全部平移对易，因而在整个 $L^2(d\lambda;\mathbb C^5)$ 上由可测矩阵 $A(p)$ 逐点乘法实现。具体而言，三个平移谱变量决定 $(m,\mathbf p)$，因而所有 Borel 乘子均对易。在有限测度盒上对常数的五个坐标向量施以算子即可读出各列，按乘子对易及盒穷尽取得公共矩阵。

## 一条推进轨道

写
$$
     f(p,\theta)=\langle v_\theta(p),A(p)v_\theta(p)\rangle .
$$
在包含 $e$ 的一段开弧 $I$ 内，(1) 落入相应远楔。对 $\theta\in I$ 固定，由[远楔推进 (1)](far.md#结论)知 $f(p,\theta)$ 沿这个轴的推进不变。详细地，记录在同一轴的实推进下只改变 $H$ 和 $b_\theta$ 的尺度因子，在适配内部标架没有自旋变化。代入极限配对，再用动量壳测度不变性改变量，得到对每个实推进参数 $s$
$$
      \int \overline{H_1}H_2 b_\theta^4
                    [f(\Lambda_{\theta,s}p,\theta)-f(p,\theta)]
                                             \,d\lambda=0,
$$
其中 $\Lambda_{\theta,s}$ 为该方向的 Lorentz 推进。故几乎处处有两值相等。先取有理 $s$，再按 Fubini 取 $(\theta,m)$ 的共同满测集。用
$$
         l=\mathbf p\cdot e_\theta,\qquad
         k=\mathbf p\cdot e_\theta^\perp,\qquad
         E=\sqrt{m^2+l^2+k^2}
$$
作坐标，$m^2+k^2>0$ 时 $dl/E$ 是快度 Lebesgue 测度。有理平移不变的有界可测函数几乎处处常值，故
$$
                 f(p,\theta)=F(m,\theta,k)                         \tag{5}
$$
对几乎所有 $(m,\theta,l,k)$ 成立。$m=k=0$ 的直线在每个固定质量壳上为零测。

## 角导数迫使横动量也消失

对几乎所有固定 $m$，在 $I$ 及 $l<0$ 使用 (4)。保持实验室 $\mathbf p$ 不动时，$A(p)$ 无需微分，直接给出
$$
           |\partial_\theta f(p,\theta)|
                     \le 4\|A\|\,\frac m{E-l}.
$$
$m=0$ 时右边为零且 (3) 中的方向不变。将此式换为 $(\theta,l,k)$ 坐标，对应的微分是 $\partial_\theta+k\partial_l-l\partial_k$。因 (5) 与 $l$ 无关，得到分布界
$$
              |\partial_\theta F-l\partial_k F|
                        \le 4\|A\|\,\frac m{E-l}\quad(l<0).          \tag{6}
$$
这里可用 $d\theta\,dl\,dk$，旋转坐标换元的 Jacobian 为一，向量场无散度。只在 $l<0$ 的紧段上作分部，因此没有在 $m=0$、$b_\theta=0$ 的方向上作微分。

取一枚积分一的非负光滑窗在 $l=-N$ 附近固定宽度内平均 (6)，窗关于 $-N$ 对称。右边在每个测试上为 $O_m(1/N)$，左边为 $\partial_\theta F+N\partial_k F$。先除以 $N$ 再令 $N\to\infty$ 得 $\partial_k F=0$。带回原式得 $\partial_\theta F=0$。故 $f(p,\theta)=a_B(m)$ 在弧内几乎处处成立。对几乎每个 $p$，$b_\theta^4(f(p,\theta)-a_B(m))$ 是次数至多四的三角多项式，在开弧上几乎处处消失，即在全圆恒零。代回配对便得 (2)。

这个角导数论证使用**整个负纵动量半轴**上的推进不变性。固定任意大的 $N$ 后已进入极限表示，最后才令 $N$ 趋于无穷，不要求远楔估计对随 $R$ 增长的推进一致。
