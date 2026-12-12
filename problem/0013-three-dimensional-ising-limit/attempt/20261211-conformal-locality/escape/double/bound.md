# 由一份双迹矩控制整个截锥压力

采用[线段公式 (1)–(5)](line.md)、[联合估计 (1)](control.md)、[幂参考正型 (3)–(4)](../length/average.md)、[全角修正 (1)–(4)](../far/point.md)、03 [Bessel 尾传播 (6)](../../../20261211-ising-c4-03-even-channel/support/bessel.md#从一个实预解传到每个高斯)、12 [截锥压力 (1)](../../../20261212-ising-12-scale-flow/pressure.md)、[复热窗 (1)](../../../20261212-ising-12-scale-flow/cone/shift.md)及其候选上游。仍适用于原题任意实际切线，不假定已有固定点。

记 $N_\epsilon(X,r)^2=\int_{\mathbb R} e^{-\epsilon|s|}(r e^s)^6 b_X(r e^s)ds$，$Q_X(r,v)$ 为[线段稿](line.md)中用 $\log K$ 修正的双原函数。存在 $\epsilon,\theta>0$ 和共同常数 $C$，使
$$
 \boxed{\begin{aligned}
      |Q_X(r,v)|&\le C [v(1-v)]^\theta N_\epsilon(X,r)^2,\\
      0\le D_X(d)&\le C N_\epsilon(X,2d)^2,\\
      0\le Z_X(S,T)&\le C_I N_\epsilon(X,1/\sqrt S)^2
                                           \qquad (T\in I).
 \end{aligned}}                                                     \tag{1}
$$
$Z_X(S,T)$ 在这里指 12 的复热窗压力，$I$ 可取任意固定实紧段，$Z_X(S,0)=R_X(S)$。第二和第三行左端在任意非固定切线上严格。只需[归一双迹递推 (1)](normal.md)中 $\ell=2$ 的情形。所用常数无须知道非固定切线距固定集的距离。

## 磁二点斜率的局部变化

以 $x=\log r$，$f(x)=\log K_X(e^x)$。有
$$
           |f'(x+h)-f'(x)|\le C_\epsilon N_\epsilon(X,e^x)
                                      \quad (|h|\le1) .              \tag{2}
$$
确实，换单位到 $x=0$。用[共同小球常数 (3)](normal.md#磁腿的共同常数)于 $\ell=0$，两半径取相同的实际孔宽，因此 $q_\epsilon$ 型共同常数相减后消失。对每端的固定小邻域，将各自的磁点平移到同一位置。近迹与磁点合成的奇读数、单磁点为内端，两枚不同距离的远磁点为外端，按[奇行列式 (6)](../../stress/trace.md#磁方向的秩一比较)得两个归一 $h(\cdot;y)$ 在这片的差至多
$$
                   C l^{-3+\zeta}\,w(c l)
$$
其中 $l$ 为到共同磁点的距离。两近磁单位被行列式的传递因子抵消。由[联合上盖稿](control.md#统一单位及局部估计)的 $w(c l)\le C_\epsilon l^{-\epsilon/2}N_\epsilon(X,1)$，体积积分有限。固定中段直接用一份迹上盖，远端各用 $C V^{-3-2\alpha}w(c V)$ 在半径 $V$ 的估计，证明 (2)。

以下以单位半径为基点，写 $N=N_\epsilon(X,1)$。取 $D=-f'(0)/2$。可先限于 $D$ 在 $(1/2,3/4)$ 内某个固定紧段。理由是 $N$ 连续，$N=0$ 时[分离迹判据](../../stress/trace.md)使 $D$ 在 $[\alpha,\beta]\Subset(1/2,3/4)$。选择包含此段于内部的紧段，若 $D$ 在其外，则 $N$ 有共同正下界。此时 (1) 在单位参数由[线段稿端点上盖](line.md#过去修正的两份表示)和 12 复热窗稿 (1) 直接成立，后者用磁质量导数型上盖、$l$ 的共同导数界及非负性。单位变换再给其它参数。

令 $g(x)=f(x)+2Dx,\ F(x)=e^{g(x)}$。任意预定充分小的 $\eta>0$，将 $\epsilon$ 随之减小，(2) 逐单位步望远镜求和给
$$
     |g'(x)|\le C_\eta N e^{\eta|x|},\qquad
     \left|\frac{F(x-l)}{F(x)}-1\right|
            \le C_\eta N e^{\eta |x|} e^{(2\beta-1+2\eta)l}
                                      \qquad(l\ge0).                 \tag{3}
$$
这里 $N_\epsilon(X,e^x)\le e^{\epsilon |x|/2}N$，且 $F(x-l)/F(x)\le C e^{(2\beta-1)l}$，用 $|e^t-1|\le(1+e^t)|t|$ 即可。

## 两种过去修正之差

沿[全角过去稿](../far/point.md)记 $\mathcal P_D=P_X+\mathcal E_D$。写 $\lambda=v(1-v)$，$m=\min(v,1-v)$。对某个 $\theta>0$ 有
$$
   \left|\frac{\mathcal P_D(r,v)}{K_X(r)}-Q_X(r,v)\right|
                   \le C_\eta \lambda^\theta e^{2\eta |x|}N^2 .
                                                                    \tag{4}
$$
说明只需 (3)，不损失半径导数。将 $\mathcal E_D/K_X$ 中的内角变量 $p$ 换为 $4p(1-p)=e^{-2t}$ 后合并两根，权转成
$$
       h_m(t)=\min(2m g_0(t),g_0(t)-1),\qquad
                    g_0(t)=(1-e^{-2t})^{-1/2},\qquad t>0 .
$$
与 $k(t)=2/\sqrt{e^{2t}-1}$ 作过去卷积，记 $H_m=k*h_m$。$H_m$ 非增，且
$$
         0\le H_m(t)\le
                 \min\left(2\pi m,\ \int_t^\infty k(s)ds\right).
$$
确实 $k*g_0=\pi$，故 $H_m=2\pi m-k*[1-(1-2m)g_0]_+$。扣去的卷积随 $t$ 非降，另有 $H_m\le H_{1/2}$ 给第二个上盖。记 $d\mu_m=-d H_m$ 为开正半轴上的正测度。它在任意 $\gamma<1$ 下满足 $\int e^{\gamma t}d\mu_m(t)\le C_{\gamma,\theta} m^\theta$，只须 $0<\theta<1-\max(\gamma,0)$，用上述两个上盖作几何插值再分部。

因 $f''=g''$，两种修正的差等于
$$
        -\frac1{4\pi}\int_0^\infty
            \left[\frac{F(x-t)}{F(x)}-1\right]g'(x-t)\,d\mu_m(t).
$$
确实在卷积中两份二阶导数的差为方括号乘 $g'$ 对 $t$ 的负导数，零端方括号为零，大端由 $2\beta-1<1$ 消去。由 (3) 得 (4)，预先取 $2\beta-1+3\eta<1$。

## 用角平均控制预解窗

[线段式 (5)](line.md#从递推恢复线段)及[联合估计 (1)](control.md)给
$$
       \left|2\int_0^1 Q_X(r,v)\,dv\right|
                            \le C_\eta e^{2\eta|x|} N^2 .
$$
结合 (4)，
$$
       \left|2\int_0^1 \mathcal P_D(r,v)dv\right|
                       \le C_\eta K_X(r)e^{2\eta|x|} N^2 .          \tag{5}
$$
令 $W_u$ 为幂参考参数 $D-1/2$ 的热窗，$W^{\rm r}_p=\int_0^\infty e^{-p u}W_u\,du$。对任意 $R>0$，将 (5) 在 $r=R t$ 按 $t^6 e^{-t^2}dt$ 积分。左侧先去绝对值，按[参考正型平均 (4)](../length/average.md#正型的平均)，等于
$$
           \frac{\sqrt\pi}{4}\int_0^\infty
                       p^{5/2}e^{-pR^2/4}\|W^{\rm r}_p\|^2 dp .
$$
右侧由滑动幂控制为 $C_\eta K_X(R)e^{2\eta|\log R|}N^2$。故可取某个 $p\in[R^{-2},2R^{-2}]$ 使
$$
          \|W^{\rm r}_p\|^2\le
                         C_\eta R^7 K_X(R)e^{2\eta|\log R|}N^2 .
$$
由 03 Bessel 尾传播 (6)，对 $u$ 在任一固定右半面内紧集上，
$$
            \boxed{\quad
           \|W_{R^2 u}\|^2\le
                      C_{u,\eta} R^3 K_X(R)e^{2\eta|\log R|}N^2 .
               \quad}                                              \tag{6}
$$
具体地，在[截断乘子 (3)–(4)](../far/window.md#同一长度上的乘子)中用 $p$ 对应预解剖面作分母。换 $s=R^2 t$ 时两剖面之比等于参数 $u,pR^2$ 对应的比乘 $R^{-2}$，$\sup|h|$ 和 $(\int s|h'|^2ds)^{1/2}$ 都多同一因子。在紧参数集和上述 $D$ 范围内，分母正且零端及无穷端上盖共同。故 (6) 成立。尤其 $R=1$ 时由[截锥平方差 (1)](../far/cone.md#幂参考与外函数参考的精确差)和 $g_X(1)$ 的共同正下界得 (1) 末行在 $S=1$ 的结论。

## 回到任意角

在[全角变换 (4)](../far/point.md#任意切线上的显式修正)取 $r=1$，两份向量用 (6) 于 $R=\sqrt{tv},\sqrt{t(1-v)}$。以 $K_X(\sqrt t)$ 为中介，Cauchy 和滑动幂给
$$
    |\mathcal P_D(1,v)|
       \le C_\eta \lambda^{3/4-\beta/2-\eta/2} N^2
                 \int_0^\infty e^{-1/(4t)}K_X(\sqrt t)
                                   e^{\eta|\log t|}\frac{dt}{t}.
$$
无穷端用 $\eta<\alpha$。和 (4) 合并，适当减小 $\theta$ 即得 (1) 首式。中点用[线段稿 (1)](line.md)得第二行。全部结论按单位变化复原，热参数 $S$ 在长度乘 $r$ 时换成 $S/r^2$。没有在非固定切线集上假定伸缩不变概率。
