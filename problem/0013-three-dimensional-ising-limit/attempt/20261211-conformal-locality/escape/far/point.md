# 线段全角的过去修正和逐点短距极限

第一节不要求短距端有尺度律。采用[长度窗 (3)–(6)](../length/upper.md)、[两槽参考项 (3)–(5)](../length/average.md)、[单条线段 (1)](../../light/single.md)、02 [全角修正 (1)–(4)](../../../20261211-ising-c4-02-entropy/ray/matrix.md)及各自候选上游。短距结论再用[热窗极限 (1)–(2)](window.md)。以 $v\in(0,1)$ 为线段坐标，$\lambda(v)=v(1-v)$。

## 任意切线上的显式修正

任取 $D>1/2$，写 $F_D(x)=e^{2Dx}K_X(e^x)$，$x=\log r$，
$$
           k(l)=\frac{2}{\sqrt{e^{2l}-1}},\qquad
           G(v,p)=\min(v(1-p),(1-v)p).
$$
定义
$$
 \boxed{\quad
    \mathcal E_D(r,v)=\frac{r^{-2D}}{4\pi}
      \int_0^\infty k(l)\int_0^1\frac{G(v,p)}{\lambda(p)}
                F_D''\left(x-l+\tfrac12\log(4\lambda(p))\right)dp\,dl .
      \quad}                                                        \tag{1}
$$
令 $\mathcal P_D=P_X+\mathcal E_D$。则
$$
          (a+b)^{3/2}
              \mathcal P_D\left(\sqrt{a+b},\frac{a}{a+b}\right)
                                        \quad(a,b>0)                 \tag{2}
$$
为实正半定核。在任一非固定切线上，任取互异正参数所得有限矩阵均正定。若某个有限矩阵退化，则切线按 $D$ 有尺度律。另有
$$
       -\partial_v^2\mathcal E_D(r,v)
          =\frac{r^{-2D}}{4\pi\lambda(v)}
                \int_0^\infty k(l)
                     F_D''\left(x-l+\tfrac12\log(4\lambda(v))\right)dl .
                                                                    \tag{3}
$$
右侧只使用距离不超过 $2r\sqrt{\lambda(v)}$ 的磁二点。

记 $W_u$ 为[两槽参考项 (3)](../length/average.md#正型的平均)的热窗，采用 $D-1/2$ 为参考参数，内积包括对截断变量 $T$ 的积分。将证明
$$
       \mathcal P_D(r,v)
          =\frac{\sqrt\pi}4\int_0^\infty t^{-5/2}e^{-r^2/(4t)}
                      \langle W_{tv},W_{t(1-v)}\rangle\,dt .         \tag{4}
$$
在 (4) 中取 $t=(a+b)u$，乘回 $(a+b)^{3/2}$，得到 $W_{au},W_{bu}$ 的 Gram 以共同正权积分，故 (2) 半正定。

### 过去积分

按 02 全角修正稿，右端减 $P_X$ 就是参考项的同一变换。先取磁谱 $d\rho_\eta=m^{2\eta-1}dm$，$0<\eta<\min(D-1/2,1/4)$。以 $K_\eta$ 表相应二点，$\sigma=D-1/2-\eta$。由该稿参照热波段，所得为
$$
      K_\eta(r)\,\frac{2\sigma}{\mathrm B(\sigma,\sigma)}
                     \int_0^1 G(v,p)\lambda(p)^{\sigma-1}dp .
$$
另一方面 $F_D$ 正比于 $e^{2\sigma x}$，
$$
        \int_0^\infty k(l)e^{-2\sigma l}dl
                         =\mathrm B(\sigma+1/2,1/2),\qquad
        \frac{4^\sigma\sigma^2}{\pi}\mathrm B(\sigma+1/2,1/2)
                         =\frac{2\sigma}{\mathrm B(\sigma,\sigma)} .
$$
所以以上正是 (1)。

单点质量核的 Mellin 唯一性照 02 全角修正稿 (4) 的证明，只需固定 $0<v<1$。具体地，左侧参考谱修正的长度窗与质量导数由该稿 (3) 的幂上盖分别控制，大 $t$ 有可积的 $t^{-3/2-\delta_-}$，小 $t$ 用指数。右侧在固定 $v$ 时 $G(v,p)/\lambda(p)\le1$，按 $\rho_\eta$ 在质量上取绝对值积分，二次对数导数的代价由减半磁距离支付，故对 $l,p$ 有上述 Beta 积分的支配。单点核在正质量上连续，取质量内紧段可在小距离直接用 $K_m(u)=2\pi e^{-mu}/u$ 的对数导数，左侧用 02 全角修正稿在正质量带上的同一支配。故单点核相等。对实际谱积分时，右侧按严格滑动幂至多多付 $e^{(2\beta-2D)l}(4\lambda(p))^{D-\beta}$，而 $2\beta-2D<1$。这就给出 (4)，再由 Dirichlet Green 核得 (3)。

### 严格正定

若有限矩阵退化，则存在互异 $a_i>0$、不全为零的 $c_i$，使几乎所有 $u>0$ 上都有 $\sum_i c_i W_{a_i u}=0$。在固定的这些 $u$ 上，相应参考长度剖面是非零常数乘
$$
            \varphi(s;u)=s^{\zeta-1}\sum_i
                c_i a_i^{-\zeta}\exp[-s/(4a_i u)],\qquad
                               \zeta=D-1/2.
$$
对每个 $s>0$，该和作为 $1/u$ 的函数非恒零，由不同指数的线性无关性。因此每个 $s>0$ 都有邻域及同一份可用的 $u$，使剖面在此邻域处处非零。将[热窗乘子 (3)](window.md#同一长度上的乘子)应用于这个剖面，可知任意支撑在该邻域内的光滑紧支剖面的窗均为零。这里只在一枚固定切线上做积分分部，乘子为紧支光滑函数，底剖面为有限热波组合，不要求快速支及 (2) 的热窗上盖。用有限分割即得任意支在正半轴内的光滑紧支剖面均有此性质。

最后对任一热剖面取乘子 $h_n(s)=\chi((\log s)/n)$，$\chi$ 光滑紧支，零附近为一。新窗恒零，而 (3) 的乘法项按支配收敛趋向原窗，积分项由 $\int s|h_n'|^2ds=\|\chi'\|_2^2/n$ 趋零。故原窗为零。由[一处等号](../length/upper.md#一处等号)即得 $K_X(r)=r^{-2D}$ 及整场固定。

## 快速短距端的逐点极限

现在以 $Q$ 为短距尺度固定点，$\Delta,\delta=\Delta-1/2$ 为其磁参数，$K_X(r)\sim A^2r^{-2\Delta}$。设 $w(u)=O_X(u^a)$，$a>1$，取 $D=\Delta$。令 $\beta_{5/2}$ 表 $\mathrm{Beta}(5/2,5/2)$ 概率密度。则
$$
 \boxed{\qquad
        \frac{P_X(r,v)}{r K_X(r)}
               \longrightarrow B H_Q(1)\,\beta_{5/2}(v),
                          \qquad r\downarrow0 .
        \qquad}                                                     \tag{5}
$$
极限在闭段一致，在开段局部 $C^\infty$。还可以对整个比值取任意固定次数的对数半径导数，正阶极限为零，收敛方式相同。因而[线段密度](../../light/single.md#结论)也有开段局部光滑极限，
$$
      \frac{\Lambda_{X,\mathfrak a}(r,rv)}{K_X(r)}
                  \longrightarrow -B H_Q(1)\,\beta_{5/2}''(v).
                                                                    \tag{6}
$$
$\mathfrak a$ 表迹接触约定。$B H_Q(1)=\Delta\mathcal B_X/(8C_{T,Q})$，与[全部调和矩 (3)](../length/descendant.md#结论)一致。若 $X$ 非固定，则 (6) 在 $v=1/2$ 正，在两端附近的固定内点负。

先看 (1)。由[磁二点 (4)](pressure.md#在真实空间取得幂余量)及导数插值，有某个 $\nu>1$ 使 $F_\Delta(x)-A^2$ 及任意固定阶导数在 $x\le0$ 为 $O_X(e^{\nu x})$。代入 (1) 和 (3)，有
$$
        |\mathcal E_\Delta(r,v)|\le C_X r^{-2\Delta+\nu},\qquad
        |\partial_v^2\mathcal E_\Delta(r,v)|
                    \le C_X r^{-2\Delta+\nu}\lambda(v)^{-1+\nu/2} .
$$
同样有任意对数半径阶的上盖，开段上再以 (3) 取角导数即得所需局部估计。

在 (4) 取半径 $r/P$，以 $t/P^2$ 换元，得
$$
  \frac{P^{-2\delta}}{A^2}\mathcal P_\Delta(r/P,v)
       =\frac{\sqrt\pi}4\int_0^\infty
              t^{-5/2}e^{-r^2/(4t)}
                   D_P^+(tv,t(1-v))\,dt .
$$
由[热窗 (2)](window.md#结论)，对正内紧 $r$ 有共同上盖
$C_X\lambda(v)^{3/4-\delta/2}t^{-1-\delta}e^{-c/t}$，在 $t$ 两端可积。于是可用该稿 (1) 取极限，在开段上可带固定阶导数，小复邻域上同一支配即可。角端点由上述 $\lambda$ 的正幂一致控制。极限为
$$
      \frac{\sqrt\pi\,4^\delta\Gamma(\delta) C}{4\Gamma(\tau)}
                       r^{-2\delta}\beta_{5/2}(v)
               =B H_Q(1) r^{-2\delta}\beta_{5/2}(v) .
$$
这里 $C=4B h_Q(1)$，$\tau=7/2-\delta$，最后等号也可直接用[全部调和矩 (3)](../length/descendant.md#结论)的零次多项式核对。扣回 (1)，用磁二点同一幂余量，即得 (5) 和 (6)。
