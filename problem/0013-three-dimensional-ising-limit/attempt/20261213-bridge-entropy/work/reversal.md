# 两种具有相同协方差和四阶矩的散度环境给出相反压力符号

## 1　结论

全空间最近邻键为 $\beta_c+2t^2$，场为[全空间稿](quenched.md)的无序散度，$h=0$，$t>0$。采用该稿和[六键星](dipole.md)的候选输入。下面把全空间稿 (4) 的四阶费用算到首项。给出的常数也出现在[临界幅度稿 (2)](crossover.md)。

取第一列为 $\mathbf1/\sqrt6$ 的固定正交矩阵，在此正交基底下取六个独立随机数。后五个都取 $\chi$，$\Pr(\chi=\sqrt3)=\Pr(\chi=-\sqrt3)=1/6$，余下为零。第一个以概率 $1-a$ 取 $\chi$，以概率 $a$ 取 $\psi$，$0\le a\le1$。$\psi$ 取方程 $x^2=1+\sqrt2 x$ 的两根，按均值零赋概率。因此
$$
 E\psi^2=1,\qquad E\psi^3=\sqrt2,\qquad E\psi^4=3.
$$
站与站独立。各种 $a$ 下的向量都有零均值、单位协方差和**完全相同的 Gaussian 四阶矩张量**，$\nu=a\sqrt2/6^{3/2}$。线性组合所得实际外场的相应联合矩也全相同。$a$ 改变三阶及某些更高矩。

记
$$
 \begin{split}
  F(t,a)&=P_{\rm q}(t,a)-P(\beta_c,0)-6t^2,\\
  p(h)&=P(\beta_c,h)-P(\beta_c,0),\qquad
  \gamma=\frac{\sqrt2\,\ell(D_0^3)}{6^{5/2}}\ne0,\\
  B&=\tfrac14\sum_{y\in\mathbb Z^3}\sum_{v,v'\in V}
                 (E_{\rm crit}D_{0,v}D_{y,v'})^2\in(0,\infty).
 \end{split}
$$
$6t^2$ 是同一局部背景，来自[六键星 (1)](dipole.md)的常数。存在固定 $\eta>0$，在 $a\in[0,1]$ 一致有
$$
 \boxed{\quad
       F(t,a)=p(\gamma a t^3)-B t^4
                +O\!\left(t^\eta[p(\gamma a t^3)+t^4]\right).
       \quad}                                                       \tag{1}
$$
特别
$$
      F(t,0)\sim-B t^4,\qquad
      F(t,a)\sim p(\gamma a t^3),\quad
            p(\gamma a t^3)/t^4\to\infty\quad(a>0\text{ 固定}).       \tag{2}
$$
非零 $a$ 时 $F(t,a)=o(t^3)$，却不存在四阶 Peano 展开。

**不用临界指数定义的翻转点。** 用正半轴反函数记
$$
               a_*(t)=\frac{p^{-1}(B t^4)}{|\gamma|t^3}.
$$
所有充分小的 $t$ 下 $F(t,\cdot)$ 在 $[0,1]$ 有根，所有根都满足
$$
 \boxed{\quad
       a=a_*(t)(1+O(t^\eta)),\qquad
       a_*(t)\asymp\frac{1}{t^3 M_{t^{-4/3}}}\longrightarrow0 .
       \quad}                                                       \tag{3}
$$
这里 $M_r=r^3g_r$。仅看无序压力在同一键强上的符号翻转位置就能读到磁臂的量级。没有由 (3) 得到 $g_r$ 的正则变化。

## 2　混合表上一致的偶极线性响应

下标 $i=(x,v)$，$D_i=D_{x,v}$，$K_{ij}=E_{\rm crit}D_iD_j$。$K$ 的行列绝对和有界，因两端磁差分给 $C(1+|x-y|)^{-2-2\alpha}$。在有限 $\Lambda$ 内任取一部分站用 $W_x$，其余站用 $\log\mathbf E e^{W_x}$。记 $\pi$ 为在无限原临界律 $\mu$ 上加这些作用所得概率，$b_{x,v}$ 在实际站取该环境分量，在已平均站及盒外为零。以下均对**每份**有界环境及选择成立。记 $n=|\Lambda|$。有
$$
     \sum_{x\in\Lambda,v}
         \left|\pi D_i-t\sum_j K_{ij} b_j\right|^2
                                  \le C n t^{2+\delta}             \tag{4}
$$
对某个 $\delta>0$。没有用微扰律中的平移不变性。

按[全空间稿 (5)](quenched.md)有 $\operatorname{Ent}(\pi\mid\mu)\le C n t^2$，这里只用 $h=0,J^0=\beta_c$，无需宏观 $R$。取二幂 $r\asymp t^{-1/200}$，记 $V_i=Q_r^{(x)}D_i$，$U_i=D_i-V_i$，条件均值均在 $\mu$ 下取。用[六键星 (6)–(7)](dipole.md) 从 $r$ 开始作二幂和，$V$ 的线性组合有次高斯范数 $\le C r^{1/2-\alpha}\|\cdot\|_{\ell^2}$，这里右边范数作用在系数上。以熵不等式及协方差 Cauchy 分别得
$$
 \begin{split}
 \sum_{x\in\Lambda,v}|\pi V_i|^2 &\le C r^{1-2\alpha} n t^2,\\
 \left\|\left(\sum_j\mu(V_iD_j)b_j\right)_i\right\|_2
                                     &\le C r^{1/2-\alpha}\sqrt n .
 \end{split}                                                       \tag{5}
$$
第二式对 $D$ 用无 $r$ 增益版本。$\alpha>1/2$ 在这里不可改成等号。

给定 $r$ 盒外，$U_i$ 的原律均值为零。作用相对于原律的一阶项是 $t\sum b_j D_j$，只须计与盒相交的星，其余项在盒内总振幅 $O(t^2 r^3)$。因 $t r^3=o(1)$，有
$$
       \pi U_i=t\pi A_i+O(t^2r^6),\qquad
       A_i=Q_r^{(x)}\left(U_i\sum_{j\ {\rm 近盒}}b_jD_j\right).
$$
近盒取所有读到盒内站的星。$A_i$ 只读半径 $r+O(1)$，无穷范数 $\lesssim r^3$，且 $\mu A_i=\sum_j\mu(U_iD_j)b_j$，因为盒外项原本正交。将 $\pi A_i$ 与 $\mu A_i$ 比较，先给定半径 $l\asymp t^{-1/6}$ 盒外。局部作用振幅 $O(t l^3)$，原律相对混合给另一份误差，故
$$
            |\pi A_i-\mu A_i|\le
                   C r^3(t l^3+(r/l)^\alpha)=O(t^{\delta_1}).
$$
这里 $A_i$ 偶，偶混合实际给更高幂。合以 (5) 得 (4)。相同的大盒比较给每站固定邻域的任意有界读数 $H$ 以
$|\pi H-\mu H|\le C_H t^{\delta_1}$。$\delta_1$ 可减小。

逐站替换还要用删去本星的均值。设 $m_x=(\pi^{(-x)} D_{x,v})_v$。在同一份表上同时作这些定义。写 $K_{xy}$ 为六乘六块，则
$$
     \sum_{x\in\Lambda}
        |m_x-t L_x|^2\le C n t^{2+\delta},\qquad
             L_x=\sum_{y\ne x}K_{xy}b_y .                          \tag{6}
$$
事实上加回本星使均值改变 $tK_{xx}b_x+O(t^{1+\delta_1}+t^2)$，由本星有限 Taylor 及刚证的固定邻域比较。这一点避免把 (4) 分别用于 $n$ 张不同表后再相加。

## 3　淬火分母的四阶费用

照[全空间稿 (4)](quenched.md)使用 Bernoulli 混合，实际站概率记 $u$，以区别于环境参数 $a$。令 $Z$ 为所有星均实际时的相对配分比。给定其余环境，置 $Y_x=\pi^{(-x)} e^{W_x}$，此处给本星另抽一个独立向量 $\zeta'_x$。均匀有
$$
 Y_x=1+t\zeta'_x\cdot m_x+
       \frac{t^2}2
        (\zeta'_x{\zeta'_x}^{\!\top}-I):
                         \pi^{(-x)}(D_{x,\cdot}D_{x,\cdot}^{\top})
                  +O(t^3).
$$
在对所有站求和的二次均值中，$Y_x-1$ 可换成
$$
             t^2 T_x=t^2\left(\zeta'_x\cdot L_x+
               \tfrac12(\zeta'_x{\zeta'_x}^{\!\top}-I):K_{xx}\right).
$$
误差平方和 $O(n t^{4+\delta})$，由 (6) 及固定邻域比较。又 $|Y_x-1|\le C t$，故各站 $\log\mathbf E_xY_x-\mathbf E_x\log Y_x$ 的和在平均以后为
$$
           \tfrac12 t^4 \sum_x \mathbf E T_x^2
                          +O(n t^{4+\delta'})
$$
对某 $\delta'>0$。确实二阶展开后的余量以 $Ct\sum \mathbf E|Y_x-1|^2$ 控制，方差的替换用 Cauchy，$T_x$ 对新向量的均值为零。一次项与二次项的交叉在 $\mathbf E L_x=0$ 后消失，不要求三阶矩零。用新向量的四阶张量和不同站独立，
$$
      \mathbf E T_x^2=
       u\sum_{y\in\Lambda,\ y\ne x}\|K_{xy}\|_{\rm HS}^2
                                 +\tfrac12\|K_{xx}\|_{\rm HS}^2 .
$$
对 $u$ 从零积到一，先送盒宽到无穷，得
$$
       \lim_{\Lambda}\frac{\log\mathbf E Z-\mathbf E\log Z}{n}
                         =B t^4+O(t^{4+\delta'}).                  \tag{7}
$$
这里对数期望与期望对数次序固定。$B$ 是纯二点给出的严格正常数，与 $a$ 无关。

## 4　平均项和翻转尺度

同一份四阶张量使环境向量的四阶累积量为零。故对每站
$$
        \log\mathbf E e^{W_x}
                 =a\frac{\sqrt2}{6^{5/2}}\,t^3D_x^3+O(t^5) .
$$
总均匀误差除以体积仍为 $O(t^5)$。$a=0$ 时主项为零。$a>0$ 时取首个二幂 $R$ 使 $a t^3 M_R\ge1$。相邻二幂可比。将 $D^3$ 换成 $m\sigma$ 的压力误差为 $O(R^{-3-\epsilon})$，直接用[六键星 (5)–(8)](dipole.md) 针对三次余项的部分和[全空间稿 (6)](quenched.md)的实插值，那里只需这一项的系数 $\lesssim 1/M_R$，不再有二次交叉项。这个换元没有用 $t\lesssim M_R^{-1/3}$，只有 $a t^3\lesssim M_R^{-1}$。

由[全空间稿第 5 节](quenched.md)的单站上下界与凸性，在 $h M_R$ 为正紧量时 $p(h)\asymp R^{-3}$，下界可在 $[h/2,h]$ 积分。又 $R\gtrsim t^{-1}$。所以该误差为 $O(t^\epsilon p(\gamma a t^3))$，合并 (7) 得 (1)。固定 $a>0$ 时 $R^3 t^4\lesssim R^{-1+4\beta/3}\to0$，且 $p(h)=o(h)$。这给 (2)。

最后 $F(t,a)$ 对 $a$ 连续，逐站用公共随机数耦合两种选择给 $C|t||a-a'|$ 的压力上盖。故有根，(1) 在根上给 $p(\gamma a t^3)=B t^4(1+O(t^\eta))$。$p$ 在正半轴严格递增且凸，$p(0)=0$，所以相对误差传到正反函数只会缩小到同阶。对 $r=t^{-4/3}$，$p(1/M_r)\asymp r^{-3}=t^4$，同样用凸性得 (3)。右端趋零由 $r^{3/4}g_r\to\infty$。没有断言 $F$ 在整个 $a$ 区间单调，也没有把翻转点叫作相变点。
