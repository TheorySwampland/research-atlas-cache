# 动量角向导数的剪切扣除与零高度迹

沿用[射线稿](ray.md)与[单层稿](smooth.md)的前提。另用 t13t 的[质量谱 (4)–(7)][mass]和[旋转通量 (1)、(8) 及其末段][flux]。仍固定一条实际切线，不取轨道平均。记 $n=(\cos\theta,\sin\theta)$、$h=\partial_\theta n$，$p=r n$，$r>0$。用点号表示 $\theta$ 的全导数。记
$$
 \begin{aligned}
    Y_{ij}(p,t)&=\int e^{ip\cdot x}[T_{ij}(x,t)]_0\,d^2x ,
       & U_t&=r^{-2}Y_{33}(p,t),\\
    Q_{n,t}&=\mathcal N_t((n\cdot x)^2/2),
       &Q_t&=\mathcal N_t(|x|^2/2),\\
    D_t&=U_t+Q_{n,t},&D&=\lim_{t\downarrow0}D_t .
 \end{aligned}
$$
$D_t,D$ 都在 $p$ 的穿孔平面上取值。$Q_t$ 是[单点能量稿 (1)](gram.md)在真面点零的向量。置 $d\sigma(m)=d\rho_2(m)/2$、$E=\sqrt{m^2+r^2}$。内积第一槽线性。

## 结论

下列式子的标量项均只依赖 $r$。第一项测量轴向二次权之和，即整份水平迹权，
$$
 \boxed{\displaystyle
      \ell(r):=\lim_{t\downarrow0}\langle D,Q_t\rangle
                      =\frac{3\|D\|^2-\|\dot D\|^2}{2}.}            \tag{1}
$$
令 $M_t=Y_{3h}(p,t)$，$\mathcal S_p$ 为全部 $M_s$ 在 $s>0$ 的闭线性张成。以 $\mathsf P_p$ 记正交投影到 $\mathcal S_p$。有
$$
 \boxed{\begin{aligned}
      \mathsf P_p\dot U_t&=-\frac{2i}{r}\int_t^\infty M_s\,ds
                          =-2\int_t^\infty(s-t)Y_{nh}(p,s)\,ds,\\
      Z(p)&=\lim_{t\downarrow0}(1-\mathsf P_p)\dot U_t
                                     \qquad\text{强极限},\\
       \|Z(p)\|^2&=4\int\frac{r^2}{m^2+r^2}\,d\sigma(m)
                              -\|D\|^2+2\ell(r)\ \ge0 .
 \end{aligned}}                                                     \tag{2}
$$
特别，若该切线已经有尺度律，则 $Q_t=0$，$\|\dot D\|^2=3\|D\|^2$。这里的剪切测度始终可以非零，因此 (2) 最后一式尚不排除 $\ell\ne0$。

## 非同轴的交换

给向量 $q$ 置 $\mathcal R(q)=|q|^2D(q)$，$\mathcal R(0)=0$。沿[射线稿 (1)](ray.md)的环带估计，用
$$
     R_q(x)=e^{iq\cdot x}-1-iq\cdot x+(q\cdot x)^2/2
$$
及任一方向的动量导数，得 $\mathcal R$ 强 $C^1$，
$$
      \|\mathcal R(q)\|+|q|\|\nabla_q\mathcal R(q)\|
                         \le C |q|^{5/2}.
$$
且 $D_t\to D$ 在穿孔平面的紧集上强 $C^1$。固定 $p,t$，置 $A(q)=\langle\mathcal R(q),U_t(p)\rangle$。按[射线稿 (4)–(5)](ray.md)作同样的对称截断，$A(q)-A(p-q)$ 是 $q$ 的仿射函数。确实两份指数项相消，二次多项式之差只余仿射项。截断极限对每个 $q$ 存在，故仍为仿射函数。由此
$$
    A(p+k)=A(p)+\nabla A(p)\cdot k+A(-k),\qquad
                p\cdot\nabla A(p)=2 A(p).
$$
第二式由第一式取 $k=-p$ 得到。

沿 $q(\varphi)=r(\cos(\theta+\varphi),\sin(\theta+\varphi))$，后项 $A(p-q(\varphi))$ 的导数为 $O_{p,t}(|\varphi|^{3/2})$。因此 $\partial_\varphi^2 A(q(\varphi))|_{\varphi=0}=-2A(p)$。水平关于 $n$ 轴的反射给 $\langle\dot D,U_t\rangle=0$。对这个恒等式作一次差商，第一槽的差商在固定第二槽上正由上述标量二阶导数给出，第二槽强 $C^1$，所以
$$
                  \langle\dot D,\dot U_t\rangle=2\langle D,U_t\rangle .
                                                                    \tag{3}
$$
这里没有在能量空间中要求 $\ddot D$ 存在。

由于 $\ddot Q_{n,t}=2Q_t-4Q_{n,t}$，同时旋转两端使内积不变，故
$$
 \langle\dot D,\dot Q_{n,t}\rangle
                 =4\langle D,Q_{n,t}\rangle-2\langle D,Q_t\rangle .
$$
与 (3) 相加，得到任一高度都成立的式子
$$
     2\langle D,Q_t\rangle
       =4\langle D,D_t\rangle-2\langle D,U_t\rangle
                                      -\langle\dot D,\dot D_t\rangle .
                                                                    \tag{4}
$$
沿[射线稿 (3)](ray.md)，$2\langle D,U_t\rangle\to\|D\|^2$，强 $C^1$ 收敛给其余两项极限，证 (1)。以上各项的实性也可用水平中心反演与复共轭得到。

## 固定正高度的投影

沿用[动量稿 (3)](momentum.md)的水平平移和总能量配对，按[质量谱 (7)][mass]对反射距离取负导，得
$$
           \langle M_t,M_s\rangle
                   =r^2\int m^2 e^{-(t+s)E}\,d\sigma(m).
$$
以 $N(x,t)=T_{33}(x,t)$，在能量位置 $z$ 对 $z\cdot h$ 作一次积分，记 $L_{z\cdot h}$ 为相应法向算子。刚体旋转给
$$
       L_{z\cdot h}\,u_{N(0,t)}
                   =t\partial_h u_{N(0,t)}+2u_{T_{3h}(0,t)} .
$$
这里 $u$ 表真面预测，$\partial_h$ 移动插入点。具体 $L$ 取[旋转通量稿][flux]的 $-\mathcal R_3$，所以速度在 $h,3$ 两轴上是 $(x_3,-x\cdot h)$，竖直单位向量的一次变化为 $h$，两个指标各给一份 $T_{3h}$。用局部壳代表时可在分离配对中同时旋转壳和插入点，或先用径向光滑窗再收至该点，如[动量稿 (6)](momentum.md)。

计算 $\langle\dot U_t,M_s\rangle$ 时对第一枚点多乘 $i(x\cdot h)/r$。把它移到零，能量位置变为 $-x$，故对应上式的 $-i/r$ 倍。水平相对位置的 Fourier 积分使位移导数项消失，因为 $p\cdot h=0$。第二项使用的是真面二阶内积，未对高度取负导。由质量谱即得
$$
       \langle\dot U_t,M_s\rangle
                =-2ir\int (m^2/E)e^{-(t+s)E}\,d\sigma(m).
$$
积分换序可先固定坐标方向代替 $h$，按[动量稿 (7)](momentum.md)用 Schwartz 动量测试传递一次权，再线性组合后限制到 $h\perp p$。由[单层稿 (4)](smooth.md)，等式两端都在穿孔平面连续。与 $M_t,M_s$ 的配对比较即为 (2) 第一行首式。次式用守恒 $\partial_s M_s=irY_{nh}(p,s)$ 及无穷远衰减。于是
$$
        \|\mathsf P_p\dot U_t\|^2
                 =4\int (m^2/E^2)e^{-2tE}\,d\sigma(m).              \tag{5}
$$

## 同时送高度至零

由两次守恒及无穷远衰减，
$$
 \begin{aligned}
       Q_{n,t}&=\int_t^\infty(s-t)Y_{nn}(0,s)\,ds,\\
       D_t&=\int_t^\infty(s-t)
                        \big(Y_{nn}(0,s)-Y_{nn}(p,s)\big)\,ds .
 \end{aligned}                                                      \tag{6}
$$
第一行按[单点能量稿 (1)](gram.md)保留一个轴向。第二行用 $\partial_t^2 Y_{33}(p,t)=-r^2Y_{nn}(p,t)$，可先对水平动量作测试再由连续性传递。两行的积分都由 $\|Y_{ij}(p,s)\|\lesssim s^{-5/2}$ 控制无穷远。按 (2) 的首行，
$$
      \dot Q_{n,t}+\mathsf P_p\dot U_t
          =2\int_t^\infty(s-t)
                         \big(Y_{nh}(0,s)-Y_{nh}(p,s)\big)\,ds .
$$
括号范数在零端由[单层稿 (4)](smooth.md)至多 $C r s^{-3/2}$。故有强极限，再用 $\dot D_t\to\dot D$ 得 (2) 的强极限。

还要控制同时极限中的交叉项，不能直接把 $\dot D_t$ 换成 $\dot D$ 去配发散的 $\dot Q_{n,t}$。以 $+$ 表取实部，即水平波的余弦项。由 (6) 及[单层稿 (5)](smooth.md)，偶部差的强范数满足
$$
             \|(D_t-D)^+\|\le
            C\int_0^\infty \min(s,t)s^{-5/2}
                \min\big((sr)^{3/2+\delta},1\big)\,ds
                    \le C t\, r^{3/2}.                             \tag{7}
$$
确实余弦项的一阶 Taylor 系数为零，故减去常数后可用 $3/2+\delta$ 次余项。最后用 $\min(s,t)\le t$ 后换元。由 $\dot Q_{n,t}$ 为实向量，且水平中心反演下不变，交叉内积的虚部为零。对同步旋转求导有
$$
 \left|\langle\dot D_t-\dot D,\dot Q_{n,t}\rangle\right|
    =\left|\langle (D_t-D)^+,\ddot Q_{n,t}\rangle\right|
                              \lesssim t^{1/2}r^{3/2} ,
$$
最后用[单点能量稿 (8)](gram.md)的环带和。故交叉项确能替换。由 (3) 得
$$
       \lim_{t\downarrow0}\langle\dot D_t,\dot Q_{n,t}\rangle
                              =\|\dot D\|^2-\|D\|^2 .
$$

由 (6) 及[质量谱 (4)][mass]的零动量 $nh$ 分量，$\|\dot Q_{n,t}\|^2=4\int e^{-2tm}\,d\sigma(m)$。与 (5) 之差趋于 $4\int r^2 E^{-2}\,d\sigma$。为核对，$m\le r$ 上可用测度有限，$m>r$ 上有
$$
     0\le e^{-2tm}-e^{-2tE}
               \le 2t e^{-2tm}r^2/m\le C r^2/m^2,
$$
按 $\sigma((0,b])\lesssim b$ 可作支配。最终展开 $\|\dot D_t-\dot Q_{n,t}\|^2$ 并减去 (5)，所得极限为
$$
         4\int r^2 E^{-2}\,d\sigma+2\|D\|^2-\|\dot D\|^2 .
$$
代入 (1) 即得 (2)。本页还没有把 $\ell$ 的单点极限改为游走测度下的积分，亦没有找出使剪切余量取等的机制。

[mass]: ../../../20261211-conformal-locality/choice/comparison/mass.md
[flux]: ../../../20261211-conformal-locality/choice/comparison/flux.md
