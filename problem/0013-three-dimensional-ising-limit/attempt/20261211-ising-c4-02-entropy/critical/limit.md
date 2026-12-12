# 零质量系数的临界伸缩极限

Lacia，ising-max-02。沿用[锥读数 (1)–(4)](trace.md)、[固定角 (1)–(3)](axis.md)的题定模型、逆权及候选物理输入。另用 t16w [全角上盖 (1)][all]（Git blob 5002363c1982）、03 [定向压缩 (1)–(6)][row]（8d335284cf1c）、02 [全角 Hankel (1)][hankel]。与 03 [递减极限定标 (1)][scale] 的量不同。那里先将普通角送至无穷，这里固定普通角，先在共同带上作任意长的纯伸缩。

## 极限式

令 $\mathcal H_m$ 是 $P\le1$ 内普通角 $m$ 的全部零质量系数代表的闭张成，$\mathcal H=\bigoplus_m\mathcal H_m$，$p$ 为投影。$S_s=P_1\mathscr U_s|_{\mathcal H}$，$S_s^*=p\mathscr U_{-s}|_{\mathcal H}$，$A_s=e^{\delta s/2}S_s^*$。对每个 $h\in\mathcal H_m$，
$$
 \boxed{\qquad
     \lim_{s\to\infty} e^{\delta s}\|S_s^*h\|^2
                         =\|\mathscr C h\|_{\mathcal Y}^2 .
        \qquad}                                                     \tag{1}
$$
允许任意 $m$，允许有限角和，或 $\|(1+|J_{\rm lab}|)^{2\delta}h\|<\infty$ 的和。$B=\infty$ 时右端为零，故临界倍率下强稳定。$B<\infty$ 时每个非零输入都给严格正极限。特别取 t16w [标量 (5)][scalar]的纯时间磁波 $v_f$，$h=pv_f$，则
$$
     \lim_{s\to\infty} e^{\delta s}\|p\mathscr U_{-s}v_f\|^2
        = \frac{2\pi}{B}\int_0^\infty E^\delta |f(\sqrt E)|^2\,dE .
                                                                    \tag{2}
$$
未证明 $B$ 有限。权 $\tau$ 取在题定紧不变集上，(1) 仍是先积分再取 Riesz 张成的结论。

## 角平均给一枚一侧卷积

在 $\mathcal H_m$ 上 $A_s$ 是一致有界强连续半群，$\|A_s\|\le C_\delta(1+|m|)^{2\delta}$，由全角上盖稿 (1) 和伸缩。下面写 $s=2t,\ R=e^t$，$W_t=\mathscr U_t U_t$。取
$$
        v=P_r v,\quad 0<r<1,\quad \Pi_m v=v,\quad
             v\in\bigcap_{l\ge1}\operatorname{Dom} E^l,\qquad h=p E v .
$$
定义 $a_0=1+\delta/2$，$c=(1+\delta)/2$。在 $u>0$ 置
$$
     k_m(u)=
       \frac{e^{-a_0 u}}{\pi\sqrt{1-e^{-u}}}
                       \cos(2m\arccos(e^{-u/2})).
$$
则
$$
 \boxed{\quad
       \sqrt R\,\Pi_m p W_t^* b v
               =\int_0^s k_m(u) A_{s-u} h\,du+o(1)
                           \quad\text{在 }\mathcal H_m .
       \quad}                                                       \tag{3}
$$

只按各阶系数验证，故即使 $B=\infty$ 也有效。取零质量方向 $\theta$，$a=E\cos^2(\theta/2),\ b=E\sin^2(\theta/2)$。在 $W_t^*$ 对系数的作用中，动量代入
$(a,b,k)\mapsto (a,e^{-s}b,e^{-s/2}k)$，另乘 $R^{-d}$。这是定向压缩稿 (3) 的逆作用，亦可由纵推进和换单位直接看出。新能量为 $LE$，
$$
       L=\cos^2(\theta/2)+e^{-s}\sin^2(\theta/2),
              \qquad \tan(\phi/2)=e^{-s/2}\tan(\theta/2).
$$
$\phi$ 为新方向。$\sqrt R$ 倍放大后，和 $h=pEv$ 的第 $j$ 个系数相比，所乘因子为
$$
   e^{-\delta s/2}
       \int e^{im(\phi-\theta)} e^{-s}\sin^2(\theta/2)
                          L^{j-1}\,\frac{d\theta}{2\pi}.
$$
低于 $|m|+1$ 时两边系数均为零。$A_{s-u}h$ 的因子为 $e^{-(j+c)(s-u)}$。在上式取 $L=e^{u-s}$，合并两个角号，所得**精确**积分核为
$$
     \frac{\sqrt{1-e^{u-s}}}{1-e^{-s}}\,
     \frac{e^{-a_0 u}}{\pi\sqrt{1-e^{-u}}}\,
                     \cos(m(\phi-\theta)),\qquad 0<u<s ,
$$
其中 $\theta\in[0,\pi]$。对固定 $u$，$\theta\to\pi$，
$\sin(\phi/2)\to e^{-u/2}$，故余弦趋于上述 $k_m$ 的余弦因子。$s\ge1$ 时核有共同的一次可积上盖。系数唯一性给精确核的向量式，半群一致有界给 (3)。

## 两端相同的常数

记 $\mathscr C v(E,\phi)=e^{im\phi} f(E)$，$B=\infty$ 时取 $f=0$。由 (3) 对应的锥上酉群，置
$$
      H=\int_0^\infty k_m(u) V_{-u}\mathscr C h\,du .
$$
则
$$
     H(b,0)=\frac{(-1)^m}{\sqrt{2\pi}\,b}
                     \widehat{\mathscr C(b_{\rm op}v)}(b,0)
            =\frac{(-1)^m}{\sqrt{2\pi}}\widehat{\mathscr C v}(b,0),
                                                                    \tag{4}
$$
左侧表示以 $b$ 为**能量**自变量去掉角因子的那一行，右侧 $\widehat{\ }$ 以光坐标 $b$ 固定对 $k$ 作酉 Fourier，$b_{\rm op}$ 表物理纵动量。核对常数，$\mathscr C h(E,\phi)=e^{im\phi}E f(E)$。设 $x=k/(2b)$，则 $E=b(1+x^2)$，$\cos\phi=(x^2-1)/(x^2+1)$。在 $x\ge0$ 取 $1+x^2=e^u$，有
$$
       \frac{2dx}{\pi}
             =\frac{e^u}{\pi\sqrt{e^u-1}}du,\qquad
       \cos(m\phi)=(-1)^m\cos(2m\arccos(e^{-u/2})).
$$
代入 (4) 两侧正相等。逐点计算可先取 $u$ 有界，随后在二次范数中撤去。对真 Fourier 迹，$\mathscr C v$ 可乘任意次 $E$ 后仍有锥二次界，因共同带保持动量微分，所以几乎每个 $b$ 的 $k$ 积分收敛。由[固定角上盖 (1)](axis.md)，
$$
 \boxed{\quad
    \limsup_{s\to\infty}
         \left\|\int_0^s k_m(u) A_{s-u}h\,du\right\|^2
        \le 2\pi\int b^\delta |H(b,0)|^2\,db
        =\|H\|_{\mathcal Y}^2 .
       \quad}                                                       \tag{5}
$$
这个上盖无需对 $B$ 作选择。

## 撤去卷积

给任意 $s_i\to\infty$。在一枚自由超滤子下作 Hilbert 超积，记
$$
       x_y(g)=[A_{s_i+y}g],\qquad g\in\mathcal H_m,\quad y\in\mathbb R.
$$
有限初项中的负时间填零。对固定 $g$，$x_y(g)$ 有界一致连续，由半群律及 $g$ 上的小时间强连续性。由[定向下盖 (4)](trace.md)，在这些向量的闭张成上有收缩
$$
         T x_y(g)= V_y\mathscr C g .
$$
确实有限和可取最小的 $y$ 后提出同一半群时间，余下是固定输入。下盖应用于这个输入，且 $\mathscr C A_t=V_t\mathscr C$。所以线性合成后仍有范数支配。对每个实 $y$，(5) 给出
$$
       (1-T^*T)^{1/2}\int_0^\infty k_m(u)x_{y-u}(h)\,du=0 .
$$
卷积进超积可先截到有界段，再用上述一致连续作共同步长的黎曼和。

为说明可逆性，令 $K_a(u)=\mathbf1_{u>0}e^{-au}/(\pi\sqrt{1-e^{-u}})$。在 $\Re z\ge0$，
$$
   \mathcal L k_m(z)
      =\mathcal L K_{a_0}(z)\prod_{l=1}^{|m|}
                       \frac{2(z+a_0)-2l+1}{2(z+a_0)+2l-1} .
                                                                    \tag{6}
$$
在 $e^{-u/2}=\cos\theta$ 下积分变成常数乘
$\int_0^{\pi/2}\cos^{2(z+a_0)-1}\theta\cos(2m\theta)d\theta$。对
$\cos^{2(z+a_0)}\theta\sin((2l-1)\theta)$ 求导并积分给相邻阶的比值，故得 (6)。由于 $1<a_0<3/2$，在 $z=i\xi$ 上各分式均可逆，其逆是常数一加一枚实半轴或负半轴上可积的指数核。两侧用普通卷积即可，因 $x_y$ 在整实轴有界。去掉各因子后，再用
$$
         K_{a_0}* K_{a_0+1/2}=\mathbf1_{u>0}e^{-a_0 u}/\pi
$$
消去最后一枚核。此式可在卷积积分内用 $e^u$ 换元，归结到 $\int_0^1 (x(1-x))^{-1/2}dx=\pi$。所得指数卷积为零，求一次分布导数即知 $(1-T^*T)^{1/2}x_y(h)=0$。特别 $y=0$ 给 (1) 对 $h=pEv$ 成立。此论证也给 (3) 中的极限范数为 $\|H\|$。

## 未乘能量的部分

记 $\mathcal D$ 为上述 $pEv$ 的闭张成。已得 $T$ 保持 $x_0(\mathcal D)$ 上的范数。设 $u\in\mathcal H_m\ominus\mathcal D$，对任意 $w=P_r w$、$0<r\le1/4$，有
$$
        \langle u,w\rangle
            =\langle u,\chi_0(\sqrt E)w\rangle,\qquad
      \|P_r u\|\le C\sqrt r\,\|u\| .                               \tag{7}
$$
这里 $\chi_0$ 为偶 Schwartz 窗，在零取一，Fourier 原像支在 $(-1/2,1/2)$。先取 $\Pi_m w$，用更窄的时间窗趋于恒等，得到有全部能量图且仍有支撑余量的输入。对 $|t|<1/2$，$\cos(t\sqrt E)$ 保持 $P<1$ 的严格余量。将配对微分两次得零，由初速度为零得常数。积分并撤去更窄的窗即为首式。次式用[全角 Hankel (1)][hankel]在 $rL\le1$ 时的 $\|\mathbf1_{E\le L} P_r\|\le C\sqrt{rL}$，在能量二幂段用 $\chi_0$ 快降求和。

因此对任一 $g\in\mathcal H_m$，
$$
       \operatorname{dist}(A_sg,\mathcal D)
             \le C e^{-(1-\delta)s/2}\|g\|
                       \qquad (s\ge\log 4).
$$
这是 (7) 在 $r=e^{-s}$ 的对偶，因为 $\mathscr U_{-s}g=P_{e^{-s}}\mathscr U_{-s}g$。先把轨道起点移至固定 $s$，即 $x_0(g)=x_{-s}(A_s g)$。前节证明对全部平移成立，$x_{-s}$ 在 $s$ 上一致有界。送 $s$ 到无穷，得 $T$ 在全部 $x_0(g)$ 上等距。初始序列任意，故为普通极限。正交角求和与全角上盖给所述推广。取同形纯时间波直接得到 (2)。

**范围。** 这是临界伸缩的初始向量逐个取极限，未称算子范数收敛。单轴是否非零、$B$ 是否有限及实际场的全律唯一性均未由此决定。

[all]: ../../20261211-conformal-locality/disk/allangle.md
[row]: ../../20261211-ising-c4-03-even-channel/jet/row.md
[hankel]: ../front/hankel.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[scale]: ../../20261211-ising-c4-03-even-channel/jet/scale.md
