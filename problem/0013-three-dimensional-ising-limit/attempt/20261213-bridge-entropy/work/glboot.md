# 扭线上单磁最低主场、正块分解与严格的上端排除

## 1　单磁可见的结果

采用[轴反演 (1)](gtwist.md)、[扭线径向空间 (1)–(2)](gstate.md)、[角比较 (1)–(4)](ftangle.md)、[过面键序 (2)](ftorder.md)、[严格磁损失](ftloss.md)及候选依赖。只论任一题定实际伸缩固定端，真空二点 $G(\rho)=\rho^{-2d}$，$1/2<d<3/4$。以下为纸面候选。物理扭线的磁场用 $\phi$，轴向坐标为 $u$，横截面极坐标为 $r,\theta$。本页的谱和最低能量限于**一枚体磁点所能制备**的部分。

$\theta$ 取实角，每圈反号。对两体点设
$$
    X=\cosh h=\frac{(u-v)^2+r^2+s^2}{2rs},\qquad
    q=e^{-h},\qquad \varphi=\theta_1-\theta_2 .
$$
当 $h>0$ 时
$$
 \boxed{\begin{split}
   E[\phi(u,r,\theta_1)\phi(v,s,\theta_2)]
      &= (rs)^{-d}\sum_{j\in\mathbb Z+1/2} e^{ij\varphi} f_j(X),\\
       f_j(X)&=\sum_\lambda b_{\lambda,j} B_\lambda(q),\\
       B_\lambda(q)&=q^\lambda
           \sum_{k\ge0}\frac{(1/2)_k(\lambda)_k}
                              {k!(\lambda+1/2)_k}\,q^{2k},
            \qquad b_{\lambda,j}=b_{\lambda,-j}\ge0 .
 \end{split}}                                                       \tag{1}
$$
$(a)_k$ 为上升阶乘。每个固定半整数 $j$ 都有无穷多不同的正权主块。各和绝对收敛，有限能量段上仅有限个 $j,\lambda$。记 $\lambda_j=\min\{\lambda:b_{\lambda,j}>0\}$，$\widehat d=\min_j\lambda_j$。则
$$
 \boxed{\qquad
     \widehat d=\lambda_{1/2}=\lambda_{-1/2},\qquad
                  d+\delta\le\widehat d\le d+1-\eta
                      \quad(\delta,\eta>0).
       \qquad}                                                      \tag{2}
$$
两个余量对全部实际固定端通用。这里右边的严格改善用到**第一枚非零轴向后代**、磁角比较和两种颜色中 $P$ 的平移序。即使还有别的角动量恰好在 $\widehat d$ 出现，首系数也严格小于半角的首系数。未主张排除这种简并，亦未给出全部扭线算子的首激发。

## 2　径向投影和主块正性

沿轴平移、伸缩和球反演作用在 $(u,r)$ 上，保持 $X$，且在等双曲距离的有序点对上传递。具体可将通过两点、正交于实轴的半圆的一端送到无穷远，两点即在同一竖线上，竖线本身无需这步。磁点乘 $r^d$ 后消去局部长度因子。取角 Fourier 系数用 $d\theta/(2\pi)$ 在任一长 $2\pi$ 区间积分，得到 (1) 第一行的形式。角镜射给两号相等，正距时角变量解析。

令 $V_j(u,r)$ 是单位球内的 $r^d\phi_j(u,r)$ 在径向反射空间制备的向量，$\phi_j$ 取 $e^{-ij\theta}$ 的积分。先取圆环附近光滑体窗再趋于环，因与反演像有正距，范数极限存在。取 $\xi=u/r,\ \zeta=v/s,\ p=rs$。反演内积为
$$
   (V_j(r\xi,r),V_j(s\zeta,s))=
    f_j\!\left(\frac{1-2\xi\zeta p+(1+\xi^2)(1+\zeta^2)p^2}{2p}\right).
                                                                    \tag{3}
$$
不同 $j$ 正交。伸缩半群将两坐标同比缩小，故对任一有限组 $\xi,\zeta$，在 $p$ 充分小时右侧是
$\sum_E p^E K_{E,j}(\xi,\zeta)$，每个 $K_{E,j}$ 为半正定核。确实先以共同小半径制备，投影到能量 $E$，再除以该半径的 $E$ 次幂就得到不依赖半径的向量。迹类和角正交保证每一有界能量段仅有限组非零核。特别
$$
      f_j(\cosh h)=\sum_E a_{E,j}e^{-Eh},\qquad a_{E,j}\ge0 .
$$
此式对所有 $h>0$ 成立，取 $r=s=\sqrt q$。全角度绝对收敛也可由角零处的有限范数和 Parseval 直接看出。

下面以幂级数证明每个主块的正性，避免对无界群生成元预设共同作用域。记
$$
  P_n^\lambda(x)=[w^n]\big(1-2xw+(1+x^2)w^2\big)^{-\lambda}.
$$
若 $X$ 是 (3) 括号中的量，$q(X)=X-\sqrt{X^2-1}$，则在小 $p$ 有加法式
$$
  B_\lambda(q(X))
       =\sum_{n\ge0}p^{\lambda+n}
          \frac{n!}{(2\lambda)_n}P_n^\lambda(\xi)P_n^\lambda(\zeta).
                                                                    \tag{4}
$$
验证如下。对 $(u,r),(v,s)$ 两组变量，(3) 括号里的 $X$ 满足
$$
          \partial_u X=[(v^2-s^2)\partial_v+2vs\partial_s]X
$$
和交换两端的关系。$X$ 的任一函数也满足。把级数写成 $\sum p^{\lambda+n}L_n(\xi,\zeta)$，第一条关系给
$$
 \partial_\xi L_n=
    [2(\lambda+n-1)\zeta-(1+\zeta^2)\partial_\zeta]L_{n-1},
                           \qquad L_{-1}=0 ,
$$
另一条给 $\partial_\zeta$。所以每级只需再定 $L_n(0,0)$。生成函数直接给
$$
   (P_n^\lambda)'=(2\lambda+n-1)P_{n-1}^\lambda,\quad
   [2(\lambda+n)x-(1+x^2)\partial_x]P_n^\lambda=(n+1)P_{n+1}^\lambda .
$$
故 (4) 右侧满足这两条递推。在零处 $P_{2k+1}^\lambda(0)=0$，
$P_{2k}^\lambda(0)=(-1)^k(\lambda)_k/k!$，所得系数正是 (1) 的级数。两边在固定有界 $\xi,\zeta$ 上除去 $p^\lambda$ 后均在零附近解析，得 (4)。

把 $f_j$ 的能量级数按增加的指数逐项扣去首项系数乘 $B_\lambda$。指数表可先取原谱加非负整数，仍局部有限。比较 (3)、(4) 中能量 $E$ 的系数，得到
$$
   K_{E,j}(\xi,\zeta)=
          \sum_{\lambda+n=E} b_{\lambda,j}
                \frac{n!}{(2\lambda)_n}P_n^\lambda(\xi)P_n^\lambda(\zeta).
                                                                    \tag{5}
$$
这是逐有限能量的恒等式。要比较至 $E$，只需将轴上 $q$ 级数截到 $E$，尾为 $o(p^E)$，因为固定 $\xi,\zeta$ 时 $q(X)=p(1+O(p))$。多项式 $P_n^\lambda$ 的首系数为 $(2\lambda)_n/n!$，故同一 $E$ 下所有这些多项式次数不同，线性独立。在有限组自变量上作线性组合，令一项的评价为一、其余为零。由左侧半正定，右侧每一系数都非负。若 $E$ 本身无谱，左侧为零，故也没有虚构的主项。轴上逐幂相等且系数非负，重排即证 (1)。式 (5) 同时给出一条主块的轴向各后代在该磁制备子空间内的正交坐标。

## 3　无穷多主块与最低支

令 $h\downarrow0$。按[角比较 (1)](ftangle.md)，在 $0\le\varphi\le\pi$，归一磁核与
$(2\cosh h-2\cos\varphi)^{-d}$ 的差绝对值至多 $(2\cosh h+2)^{-d}$。故每个固定 $j$ 都有
$$
   f_j(\cosh h)\sim a_d h^{1-2d},\qquad
   a_d=\frac1\pi\int_0^\infty(1+x^2)^{-d}dx .
$$
换元 $\varphi=h x$，用 $2d>1$ 即得。每个固定 $\lambda$ 的 $B_\lambda$ 在 $q\uparrow1$ 至多对数增长，因为级数第 $k$ 项系数为 $O_\lambda((1+k)^{-1})$。故每个 $j$ 都有无穷多主块。连同后代还有
$$
             \sum_{E\le L}a_{E,j}
                 \sim \frac{a_d}{\Gamma(2d)}L^{2d-1}.
$$
确实令 $p_0=2d-1$，把 $L^{-p_0}\sum a_{E,j}\delta_{E/L}$ 乘 $e^{-x}$，推到 $y=e^{-x}\in[0,1]$，各非负整数矩趋于 $a_d(n+1)^{-p_0}$。这是 $a_d e^{-x}x^{p_0-1}dx/\Gamma(p_0)$ 相同推前的矩，多项式稠密给弱收敛。在 $x\le1$ 撤去 $e^{-x}$ 即得。

由[第一角支严格主导](ftangle.md)，$f_{1/2}>f_j$ 对 $|j|>1/2$ 成立，可取相等横径和正轴距实现任一 $h>0$。故最小能量必在 $\pm1/2$ 出现。用[严格磁损失 (5)](ftloss.md)在横径一、轴距 $T\to\infty$ 的两点，$q\sim T^{-2}$，得
$$
                          d+\delta\le\widehat d\le d+1 .
$$
写 $a_j=b_{\widehat d,j}$，只对正 $j$，并记
$$
       L(\varphi)=2\sum_{j>0}a_j\cos(j\varphi).
$$
为有限和。原归一角核除以 $q^{\widehat d}$ 在 $q\downarrow0$ 时一致趋于它，因可用任一固定 $q_0<1$ 时全角零的正和控制尾部。$L$ 非零、在 $[0,\pi]$ 非负非增且 $L(\pi)=0$。对这个多项式按[角比较第 3 节](ftangle.md)的正弦严格不等式分部积分，仍有 $a_j<a_{1/2}$ 对 $j>1/2$，因 $-L'$ 在某个开段严格正。

## 4　假设上端取等时，两种角约束不相容

反设 $\widehat d=d+1$。一方面
$$
              \sum_{j>0}j^2a_j\ge d .                              \tag{6}
$$
确实真空归一核为 $q^d(1-2q\cos\varphi+q^2)^{-d}$。由[角比较 (1)](ftangle.md)对零角和 $\varphi$ 的差，除以 $q^{d+1}$ 后取小 $q$ 极限，得 $L(0)-L(\varphi)\ge 2d(1-\cos\varphi)$，再令 $\varphi\to0$。

另一方面，取两上半点角度 $a,b\in(0,\pi)$、横径 $r,s$、轴距 $T\to\infty$。对折叠的 $P$ 色二点乘 $T^{2\widehat d}$，极限为
$$
         \frac{rs}{2}[L(a-b)-L(a+b)]
                   =2rs\sum_{j>0}a_j\sin(ja)\sin(jb).
$$
这里 $P=(\sigma-\tau)/2$，用了 $q\sim rs/T^2$ 和反设。由[过面键序第 2 节](ftorder.md)，两点同时沿正 $x$ 移动时此表达式非增，先对有限位移取极限即可。对此光滑有限和微分，除以 $2s$ 并令 $r/s\downarrow0$，得到
$$
      \sum_{j>0}a_j[\cos a\sin(ja)-j\sin a\cos(ja)]\sin(jb)\le0 .
$$
先除以 $a^3$ 令 $a\downarrow0$，再除以 $b$ 令 $b\downarrow0$，得
$$
                  \sum_{j>0}j^2(j^2-1)a_j\le0.
$$
因 $j\ge3/2$ 时 $j^2-1\ge5/4$，而 $j=1/2$ 的系数为 $-3/16$，故
$\sum_{j>0} j^2 a_j\le (1/4+3/20)a_{1/2}$。结合 (6)，
$$
                           a_{1/2}\ge5d/2.                         \tag{7}
$$

现在只取半角和第一个非零轴向后代。由 (1) 和[真空上盖](ftangle.md)，取 $q=3/4$，
$$
   a_{1/2}\left(1+\frac38 q^2\right)
       \le U(d):=\frac{2}{\pi q}\int_0^1
                           [(1-q)^2+4q x^2]^{-d}dx .                \tag{8}
$$
确实块内 $q^2$ 系数为 $(d+1)/(2d+3)\ge3/8$，真空上盖对半角系数可用，因为 $\cos(\varphi/2)$ 在主区间非负，换元 $x=\sin(\varphi/2)$。$U(d)/d$ 对数凸，由 Hölder 和 $1/d$ 的对数凸性。两个端点直接估计，
$$
 \begin{split}
      U(1/2)&=\frac{8}{3\pi\sqrt3}\operatorname{arsinh}(4\sqrt3)
                  <\frac{8\log14}{3\pi\sqrt3},\\
      U(3/4)&\le\frac{16}{3\pi\sqrt3}
                     \left(1+\int_1^{4\sqrt3}x^{-3/2}dx\right)
                      =\frac{16(3-3^{-1/4})}{3\pi\sqrt3}.
 \end{split}
$$
二者各除以相应 $d$ 后均小于 $(5/2)(1+27/128)$。例如用 $\pi>3.14,\sqrt3>1.73,\log14<2.65,3^{-1/4}>3/4$ 即可。故 (8) 与 (7) 冲突。这样排除了右端取等。

最后余量可统一。若有实际固定端列使 $\widehat d_n-d_n\to1$，由实际切线紧性和[扭线整列恢复](glsew.md)，可取极限固定端及相应扭线，$d_n\to d$。每个固定 $0<q<q_0<1$，正谱给
$$
       f^{(n)}_{1/2}(\cosh h)
       \le(q/q_0)^{\widehat d_n} f^{(n)}_{1/2}(\cosh h_0).
$$
由分离磁核连续传极限，迫使极限端的最低可见能量至少 $d+1$，与刚证结论矛盾。得 (2)。

## 5　最低主场的制备

对任一 $j$，$\lambda=\lambda_j$，设 $b=b_{\lambda,j}>0$。在径向空间中
$$
              \psi_j(0)=\lim_{r\downarrow0}r^{d-\lambda}\phi_j(0,r)
$$
存在，反射范数平方为 $b$，因其向量正是 (3) 在 $\xi=0$ 的最低投影极限。对其它轴点先平移球心。与远离该点的任意固定体窗多项式的配对也存在，取足够小的分隔球，用径向反射和 Cauchy 即可。以下只用一轴点和一体点，或显式两轴点极限。按 (1) 的首项，
$$
 \begin{split}
   \langle\psi_j(0)\phi(v,s,\theta)\rangle
       &= b\,e^{-ij\theta}\frac{s^{\lambda-d}}{(v^2+s^2)^\lambda},\\
   \langle\psi_j(u)\psi_{-j}(v)\rangle
       &= b |u-v|^{-2\lambda}\qquad(u\ne v).
 \end{split}
$$
在保持轴的平移、伸缩、反演生成的变换下，它按轴上初级插入、维数 $\lambda$ 变换。确实局部尺度因子为 $\omega$ 时，半径变为 $\omega r+O(r^3)$，轴向坐标偏移 $O(r^2)$。如此偏移后仍有 $\xi\to0$，由 (3) 的最低投影及固定较大半径处的共同范数界，极限不变。磁点带 $\omega^d$，半径换算再给 $\omega^{\lambda-d}$。这里论证的是反射空间和分离配对，没有断言在轴上逐样本取裸磁点。

