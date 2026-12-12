# 从反向波的光锥边界精确读取单向谱上端

固定一枚实际切线，使用[共同谱带 (1)–(5)](../traceprobe/band.md)、[能量平方根传播 (1)–(5)](../traceprobe/tube.md)、12 [两方向预算 (1)–(2)][triangle]、t16x [全角真菱形图 (1)–(2)][whole]及其各自上游的候选输入。另用[临界时间窗 (1)](window.md)。$E$ 是物理能量，$\mathbf p$ 为空间动量，$M$ 为质量，$\mathscr B=\bigcup_{\lambda>0}\mathcal B_\lambda$。以下均去掉真空。

## 单向读数

给定非零 $v\in\mathscr B$，$w=v^\natural$ 是 t16x 的反向波，在每个有限能带上为普通向量。记
$$
  q_v(n)=\inf\{l:\mathbf1_{Q_n\le l}v=v\},\qquad
      Q_n=b(Y^2+\Lambda^2),\quad
      b=(E-\mathbf p\cdot n)/2,\quad a=E-b .
$$
$n$ 是任意水平单位方向，另一根轴为 $-n$，均按 12 的约定。以零向极点附近的指数增长定义
$$
  h_v(n)=\lim_{\delta\downarrow0}
              \limsup_{R\to\infty}
      \frac{\log^+\|\mathbf1_{\{R\le E<R+1,\ b\le\delta E\}}w\|}
                  {2\sqrt R},\qquad \log^+0=0.
$$
则
$$
           \boxed{\qquad h_v(n)^2=q_v(n).\qquad}                     \tag{1}
$$
此外对任一未来因果向量 $u=(u^0,\mathbf u)$，令 $H_u=u^0 E-\mathbf u\cdot\mathbf p$，$t\in\mathbb R$，
$$
     \boxed{\quad
     \sqrt{q_{\cos(t\sqrt{H_u})v}(n)}
         =\sqrt{q_v(n)}+\frac{|t|}2\sqrt{u^0-\mathbf u\cdot n}.
       \quad}                                                       \tag{2}
$$
这是[平方根传播](../traceprobe/tube.md)谱上端的取等。只对共同有限谱向量作断言。它没有把不同方向的荷识别为同一组可交换平移。

## 一份临界增长率

记
$$
     d(v)=\limsup_{R\to\infty}
       \frac{\log^+\|\mathbf1_{\{R\le E<R+1\}}w\|}{2\sqrt R}.
$$
由 t16x (1)，$v\in\mathcal B_\lambda$ 时，对任意 $0\le m\le1$，
$$
       \|\mathbf1_{\{R\le E<R+1,\ M\le mE\}}w\|
                   \le C\sqrt\lambda\,
             e^{2\sqrt{\lambda(1+m)(R+1)}}\|v\| .                   \tag{3}
$$
此处按角正交再积质量，扇形投影可在左侧进一步缩小。特别 $d(v)\le\sqrt{2\lambda}$。对任意 $L>d(v)^2$ 分单位带即有 $e^{-2\sqrt{L E}}w\in\mathcal H$。

写 $D_s$ 为半径 $s$ 的真零时盘、$S_s$ 为其 Tomita 算子。记 $R_{s,A}=(1+e^{-\pi A/s}\Delta_{D_s})^{-1}$。有
$$
  \boxed{\qquad
       A>d(v)^2\quad\Longrightarrow\quad
       R_{s,A}v\to v\quad(s\downarrow0),\qquad
                 \sup_n\sqrt{q_v(n)}\le d(v).
       \qquad}                                                      \tag{4}
$$
事实上取 $d(v)^2<L<\tau A<A$，用时间窗 $\widehat f_s$。第一槽 $\widehat f_s(E)v\to v$。由 t16x (2)，第二槽
$$
        e^{-\pi A/(2s)} S_s\widehat f_s(E)v
                =e^{-\pi A/(2s)}\overline{\widehat f_s(-E)}w\to0 ,
$$
其范数至多 $C e^{-\pi(A-L/\tau)/(2s)}\|e^{-2\sqrt{LE}}w\|$。实 Hilbert 图投影的第一块即 $R_{s,A}$，得强收敛。由共同谱带稿 (3)，其任意弱聚点上盖为共同 $A$ 带投影，故 $v\in\mathcal B_A$，再降 $A$。

## 反向与实 Lorentz 变换

对正时向连通 Lorentz 变换 $g$ 有 $(U(g)v)^\natural=U(g)w$，按局部能带读。确实取 Gevrey 紧支时空测试，用 t16x (2) 得局域图中的一对。整体搬运将它送到变换后盘的图，包含在某个较大盘的图中。用同一变换后测试和 $U(g)v$ 在较大盘直接取图，第一槽相同，第二槽相等。Tomita 图在区域包含下相容，因自伴实空间相容。用趋向原点点质量的测试，在每个有限能带消去 Fourier 窗。$U(g)v$ 仍在 $\mathscr B$ 由平方根传播稿 (5)。

取 $r\ge1$ 的同轴推进，使原波上每个动量的 $a,b$ 在新波上变为 $a/r,rb$。记新波 $v_r$，新能量 $E_r=a/r+rb$。由适配表示或荷的协变性，
$$
   q_{v_r}(n)=r q_v(n),\qquad q_{v_r}(-n)=q_v(-n)/r,\qquad
   v_r\in\mathcal B_{\lambda_r},\quad
            \lambda_r=r q_v(n)+q_v(-n)/r .                          \tag{5}
$$
末式用 12 两方向预算。

## 取零向边界

在原锥 $b\le\delta E$ 上有
$$
       r^{-1}\le E_r/E\le r^{-1}+r\delta,\qquad
            M/E_r\le 2r\sqrt\delta .
$$
用 (3) 于 $v_r$，把原单位能带在新能量下覆盖为 $O_r(1+R)$ 个单位带，先送 $R\to\infty$ 再送 $\delta\downarrow0$，得 $h_v(n)^2\le\lambda_r/r$。送 $r\to\infty$ 得一侧。

反过来固定 $\delta>0$，记定义 $h_v(n)$ 的内层上极限为 $h_\delta$。新单位能带在原锥 $b\le\delta E$ 内只需 $E\le r(E_r)$，在补集则 $E\le E_r/(r\delta)$。把各段还原成原能量的单位带，有限低端和覆盖的多项式损失无碍，得
$$
       \sqrt{r q_v(n)}\le d(v_r)
          \le \max\big(\sqrt r\,h_\delta,\ d(v)/\sqrt{r\delta}\big).
$$
第一式是 (4)。先送 $r\to\infty$ 再送 $\delta\downarrow0$，证 (1)。也证得 $d(v_r)/\sqrt r\to\sqrt{q_v(n)}$。

## 恰以给定速度传播

由平方根传播稿 (2)，$v'=\cos(t\sqrt{H_u})v\in\mathscr B$。反向满足
$$
                 (v')^\natural=\cosh(t\sqrt{H_u})w .                \tag{6}
$$
可用 t16x (2) 而无须交换角和谱截断。先在紧支 Gevrey 时空测试上，对 $\cos$ 展开至有限阶。多项式乘子在第一槽给相应测试的导数，另一槽自动换 $H_u$ 为 $-H_u$，因为 $\widehat{\bar f}(p)=\overline{\widehat f(-p)}$。各测试支撑不变。绝对和由 $e^{C_t\sqrt E}$ 上盖，(3) 和 Gevrey 指数大于 $1/2$ 给两槽普通收敛。用闭图及同一测试作用于 $v'$ 得 (6)。对固定 $n$，当 $b/E\to0$，$\mathbf p/E\to n$ 一致，故 $H_u/E\to u^0-\mathbf u\cdot n$。$Q_n$ 在去真空空间无零向量，因 $b>0$ 且 $Y^2$ 无零本征向量。因此 $h_v(n)>0$。在 (1) 的读数中用 $\frac12e^{|t|\sqrt{H_u}}\le\cosh(t\sqrt{H_u})\le e^{|t|\sqrt{H_u}}$，下盖可取达到正指数的一列。于是 $v'\ne0$ 且得 (2)。

[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[whole]: ../../20261211-ising-kac-fold/mellin/whole.md
