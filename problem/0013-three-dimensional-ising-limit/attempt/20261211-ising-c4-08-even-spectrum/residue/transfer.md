# 固定截锥模平移的幂与一条轨道的磁二点

本端 ising-c2-08，Lacia。沿用[单切线刚性](rigidity.md)、[热波的连续性](uniform.md#连续性与零集)中三维临界 Ising 模型及其候选上游。另用 02 [磁权选择 (1)](../../20261211-ising-c4-02-entropy/weight.md)、[磁标量谱比较 (1)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)、[短长度软阈值的等号论证](../../20261211-ising-c4-02-entropy/loss/threshold.md#软阈值)，在内菱形增广网中读，理由同 t16w [单向支撑与涂抹](../../20261211-conformal-locality/light/magnet.md#单向支撑与涂抹)。

若一条实际切线的前向极限集中没有伸缩固定点，则在这条轨道上任意远处还能找到一处起点，从它开始，**同一个正算子的幂**给出的磁点配对比普通二点指数地大。只测试一个预定的倍率、一个预定的磁点。这里直接在原来的物理空间旋转半侧包含中的酉，不要求内部径向生成元有自伴实现、额外的能量可比性或角图上盖。

## 固定参数与结论

采用 $2du\,dv-dy^2$，记 $a,b$ 为 $u,v$ 的正平移动量，$2ba=H+k^2$，真实截锥 $Q=b(Y^2+h)$，$Y=i\partial_k$，$H=M^2,h=\Lambda^2$。选定 $u,v>0$，实参数 $\gamma>1$，写
$$
  \begin{gathered}
    R=2\sqrt{2uv},\qquad \theta=\frac{\gamma-1}{\gamma+1},
       \qquad l=u\theta,\qquad c=\frac{\gamma^2-1}{4u\gamma},\\
    \psi_X(b,k)=e^{-bv-uk^2/(2b)}v_{u/(2b)},\qquad
     v_t=J_X[e^{-tm^2}],\qquad \|\psi_X\|^2=K_X(R),\\
    T_X=e^{-l a} e^{-cQ} e^{-l a},\qquad
    F_n(X)=\langle\psi_X,T_X^n\psi_X\rangle ,
                   \qquad W_n(X)=F_n(X)/K_X(R).
  \end{gathered}
$$
$X$ 为实际磁切线，$K_X(1)=1$。$T_X$ 是正收缩，$\psi_X$ 是磁点 $(-u,v,0)$ 的楔模四分之一圈向量。给定 $X$，记
$$
    \omega(X)=\bigcap_{s\ge0}\overline{\{\sigma_t X:t\ge s\}},
        \qquad
    d_*(X)=\liminf_{r\to\infty}
                    \frac{-\log K_X(r)}{2\log r}.
$$
如 $\omega(X)\cap\mathcal F=\varnothing$，则
$$
 \boxed{\qquad
     \limsup_{s\to\infty}W_1(\sigma_s X)>\gamma^{-d_*(X)} .
 \qquad}                                                            \tag{1}
$$
更具体地，存在 $\epsilon>0$ 及任意大的实数 $s$，使在 $Z=\sigma_s X$ 上有
$$
 \boxed{\qquad
   \liminf_{n\to\infty}
      \left(\frac{F_n(Z)}{K_Z(\gamma^{n/2}R)}\right)^{1/n}
                              \ \ge\ 1+\epsilon .
 \qquad}                                                            \tag{2}
$$
$\epsilon$ 可与所选的这一列 $s$ 无关。$n$ 足够大的门槛可依赖 $s$。同样有
$$
     \limsup_{s\to\infty}
       \frac{F_1(\sigma_s X)}{K_{\sigma_s X}(\sqrt\gamma R)}>1 .
                                                                    \tag{3}
$$
(3) 的证明不需引入 $d_*$。若只需反推至少一枚实际伸缩固定点存在，可以在任一指定切线上排除 (1)、(2)、(3) 之一。作为必要性的核对，若 $X$ 本身固定，三式左边依次为 $\gamma^{-d_*(X)},1,1$。未在实际模型中证明所需上盖。

## 幂的物理读法

令 $W=\{u<0<v\}$，
$$
       U=e^{-il a} e^{icQ} e^{-il a}.
$$
这是保持真空的楔向内酉，$U^n\mathcal W(W) U^{-n}\subset\mathcal W(W)$。取实光滑紧支单位质量近似点窗 $f_j$ 缩向 $(-u,v,0)$，非负且支在 $W$。有
$$
       F_n(X)=\lim_{j\to\infty}
             \langle J_W X(f_j)\Omega,\ U^n X(f_j)\Omega\rangle .
                                                                    \tag{4}
$$
$J_W$ 为楔模共轭。这一等式不要求实际磁场的单粒子空间对真实 $Q$ 不变。

确实 $x_j=X(f_j)\Omega$ 在右楔实空间，$\Delta_W^{1/2}x_j=J_W x_j$。按[图的四分之一次幂](midline.md#图的四分之一次幂)同一虚推进计算，$\Delta_W^{1/4}x_j\to\psi_X$。这里普通点窗已支在楔内，去掉该稿的平移及二次项即可。在窗的共同紧集上，$-u_{\rm point}$ 和 $v_{\rm point}$ 有正下界，正能量管保证真空向量连续到该圈内点。实推进 $B=-\log\Delta_W/(2\pi)$ 将 $a,Q$ 分别乘 $e^{-t},e^t$。将 $t$ 送到 $i\pi/2$ 时，$e^{-il e^{-t} a}$ 和 $e^{ic e^t Q}$ 在所经闭条带均为收缩。故
$$
             \Delta_W^{1/4}U^n x_j
                          =T_X^n\Delta_W^{1/4}x_j .
$$
可先在开条带配对，按实边界唯一性延拓，再取四分之一圈。两端实向量的 Tomita 域已由楔包含给出。对 $x_j$ 移动一次四分之一次幂就得 (4)。

特别把 $l$ 的平移吸收到点，取 $x'_j=e^{-il a}x_j$，$\mathcal N=e^{-icQ/2}\mathcal W(W)e^{icQ/2}$。则另有
$$
           F_1(X)=\lim_j\|\Delta_{\mathcal N}^{1/4} x'_j\|^2 .
                                                                    \tag{5}
$$
这是因为 $J_W e^{itQ}=e^{-itQ}J_W$，故 $J_{\mathcal N}=e^{-icQ}J_W$。$x'_j$ 在 $\mathcal N$ 的实空间，上式也可直接将 $e^{icQ/2}x'_j$ 在右楔转过四分之一圈验证。$\mathcal N$ 的交换子代数为 $J_W\mathcal M(C_{c/2})J_W$，$C_{c/2}$ 是顶点 $(-1/c,0,0)$ 截至 $u=0$ 的未来锥。因此 (3) 只比较一枚过去截锥的交换子模图与普通二点。写 $u'=u+l$，比较距离还可写成 $\sqrt\gamma R=2\sqrt{2u'v(1+cu')}$。对一般 $n$ 没有把 $U^n$ 认作同一三因子式中改换参数。

## 一步磁权比较

取任意非空紧不变集 $D$ 上的磁权概率 $\pi$ 和磁维数 $d$，即
$$
      \int K_Z(e^s) f(\sigma_s Z)\,d\pi(Z)
              = e^{-2ds}\int f\,d\pi .
$$
令 $\delta=d-1/2$。则
$$
 \boxed{\quad
       \int F_1(Z)\,d\pi(Z)\ \ge\ \gamma^{-d}R^{-2d}
                              =\int K_Z(\sqrt\gamma R)\,d\pi(Z).
 \quad}                                                             \tag{6}
$$
如 $\pi$ 未集中在磁维数 $d$ 的整场固定点上，此式严格。

在磁权直积分中，参考单磁的内部质量测度为 $C_\delta m^{2\delta-1}dm$，$C_\delta=1/(2\pi\Gamma(2\delta))$。这由 $\int K_Z(r)\,d\pi=r^{-2d}$ 和 t16w [质量表示 (1)](../../20261211-conformal-locality/light/scalar.md)给出。用 $\mathcal B$ 表 02 参考磁波的质量到长度变换，已把质量权的平方根吸收到输入中。用 $L$ 表从参考长度到真实内部空间的共同等距嵌入。$\Lambda$ 为真实长度，$r$ 为参考长度，单向支撑给
$$
 \begin{aligned}
    \langle Lf,e^{-p h}Lf\rangle
          -\langle f,e^{-p r^2}f\rangle
       =\int_0^\infty 2p x e^{-p x^2}
            \|\mathbf1_{\{\Lambda\le x\}}L
                            \mathbf1_{\{r>x\}}f\|^2\,dx\ge0
                  \qquad(p>0).
 \end{aligned}                                                       \tag{7}
$$
按 $e^{-p y^2}=\int_y^\infty 2p x e^{-p x^2}dx$ 分层，两段正交由等距和小段像的支撑得到。

应用于 $e^{-l a}\psi$。对固定 $b>0$ 取 $t'=(u+l)/(2b)$，
$$
         f(r)=\sqrt{C_\delta}\,(2t')^{-\delta}
                     r^{\delta-1/2}e^{-r^2/(4t')},\qquad p=cb .
$$
横向 $e^{-cbY^2}$ 的期望严格正且在真实与参考侧相同，$e^{-2vb}$ 亦相同。故只需计算参考值。参考侧在 $k$ 和质量上的 Gaussian 分别有指数参数 $t'$，经 $e^{-cb(Y^2+h_{\rm ref})}$ 均改为 $t'/(1+4cbt')$，两振幅因子分别为 $(1+4cbt')^{-1/2}$ 及 $(1+4cbt')^{-\delta}$，见[参考磁波 (3)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)。现在
$$
        1+4cbt'=\gamma,\qquad
         \frac{t'}{\gamma}+\frac l{2b}=\frac u{2b}.
$$
故参考 $T$ 在 $\psi$ 上特征值恰为 $\gamma^{-d}$，证明 (6)。

若 (6) 等号，则对几乎处处 $b>0$，(7) 对相应 Gaussian 等号。取稠密可数的一列这样的 $b$，在共同满测的 $x$ 上，大段投向小段的算子消灭全部对应 Gaussian。按 $b$ 连续及 Laplace 唯一性，这些在 $r>x$ 的截断 Gaussian 张成稠密。故上述算子为零。由单向支撑，$\mathbf1_{\{\Lambda\le x\}}L=L\mathbf1_{\{r\le x\}}$，再由右连续性对所有阈值成立。真实长度平方在磁嵌入上因此有参考作用，
$$
        h v_t=4t(\delta-tH)v_t
$$
在直积分成立。对可数稠密热时同时拆到纤维，得 $g_t=\delta v_t$ 于几乎每条切线的全部热时。由[单切线刚性](rigidity.md#结论)几乎处处整场固定。再由[单倍率稿 (4)](spectrum.md#单倍率的磁压缩)的 $\langle v_s,g_t\rangle=(s+t)n_1(s+t)$ 得每条的 $\delta$ 与共同 $\delta$ 相同。反向在固定点，按[固定点的长度实现](uniform.md#连续性与零集)即有参考特征向量式，故三个阈值达到等号。

## 选取一个不大于该轨道磁指数的维数

取 $D=\omega(X)$。说明 (6) 中的 $d$ 可以选到 $d\le d_*(X)$。在 $C(D)$ 上令
$$
     (\mathscr T_t f)(Z)=K_Z(e^t)f(\sigma_t Z),\qquad
     b_n=\|\mathscr T_1^n\|=\max_{Z\in D}K_Z(e^n),\qquad
     r=\lim_{n\to\infty}b_n^{1/n}.
$$
极限由次乘性存在，$0<r<1$ 由严格滑动幂。若 $n$ 固定，则对任意 $\epsilon>0$，所有充分大的 $s$ 都有 $K_{\sigma_s X}(e^n)\le b_n+\epsilon$，由紧性及前向极限集定义。将 $\log K_X(e^t)$ 逐 $n$ 段相加，首尾有界段代价在除以 $t$ 后消失，故
$$
       -2d_*(X)\le n^{-1}\log b_n,\qquad
                      -\tfrac12\log r\le d_*(X).
$$

为取谱端点处的磁权概率，设 $\lambda>r$，取正算子 $\mathscr R_\lambda=\sum_{j\ge0}\lambda^{-1-j}\mathscr T_1^j$。有 $\|\mathscr R_\lambda1\|\to\infty$ 于 $\lambda\downarrow r$。否则沿一列 $w=\mathscr R_\lambda1$ 满足 $1/\lambda\le w\le C$ 且
$\mathscr T_1 w=\lambda w-1\le(\lambda-C^{-1})w$，迭代与 $1$ 比较就有 $r\le\lambda-C^{-1}$，矛盾。取 $w$ 的最大点 $Z_\lambda$，将 $\mathscr R_\lambda^*\delta_{Z_\lambda}$ 除以其总质量。任何弱星聚点 $\pi_1$ 都满足 $\mathscr T_1^*\pi_1=r\pi_1$，由预解恒等式即可。取 $d=-\frac12\log r$，按 02 磁权稿将 $e^{2dt}\mathscr T_t^*\pi_1$ 在 $0\le t\le1$ 平均归一，即得全流所需概率。

## 一条轨道上的严格性

$F_1,W_1$ 均连续。确实点波乘普通正能量指数可用共同 Schwartz 窗逼近，正能量谱上高能尾有一致指数上盖；$a$ 和 $Q$ 的收缩按 02 [强预解连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/cone.md)强连续。若 $D$ 无固定点，则 (6) 严格。当场得到 (3)，因为达到严格比较的开集被轨道任意晚访问。也由 $\int K_Z(R)d\pi=R^{-2d}$ 得
$$
        \max_{Z\in D} W_1(Z)>\gamma^{-d}
                                      \ge\gamma^{-d_*(X)} .
$$
这证明 (1)。取其右端的严格余量，得任意晚的 $Z=\sigma_s X$ 使 $W_1(Z)\ge(1+\epsilon)\gamma^{-d_*(X)}$。对正收缩 $T_Z$ 的单位向量谱概率用 Jensen 有 $W_n(Z)\ge W_1(Z)^n$。因有限伸缩不改 $d_*$，且固定步长对数网格所漏的有界距离只付共同有界的对数二点差，
$$
           \limsup_{n\to\infty} K_Z(\gamma^{n/2}R)^{1/n}
                              =\gamma^{-d_*(X)} .
$$
合并得到 (2)。

**余项**　只凭楔和截锥的一次包含，(4) 的 $U^n$ 在物理变量上尚无随 $n$ 的指数压缩上盖。$(1)$–$(3)$ 给出缺少的上盖应达到的精度。这里没有把模平移当作已知几何变换。
