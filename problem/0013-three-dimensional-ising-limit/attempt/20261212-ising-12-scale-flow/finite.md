# 真长度低谱与有限静止自旋交的稠密性

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态的任一实际磁切线，增广网。输入为[单向锐低谱 (1)](sharp.md)、[全角 Casimir (1)](casimir.md)、t16x [全角图 (1)–(6)](../20261211-ising-kac-fold/mellin/whole.md)、[角零图 (4)–(5)](../20261211-ising-kac-fold/mellin/ball.md)、t16y [光向增长 (1)–(6)](../20261211-scale-rigidity/sphere/indicator.md)、[临界时间窗 (1)](../20261211-scale-rigidity/sphere/window.md)、[质量余弦传播 (2)](../20261211-scale-rigidity/sphere/rest.md)及其各自候选前提。使用 $u=t-x,\ v=t+x$，正动量 $a,b$，$E=a+b,\ 4ab=k^2+M^2$。$S$ 表有号静止自旋，$M>0$ 为质量，$\Lambda$ 为内部实际长度，$Y$ 为横动量 $k$ 的对偶位置。取正质量部分，按上述输入去掉真空即是此部分。

## 结论

对每个 $r>0$，记
$$
             \mathcal D_r=\overline{\bigcup_{j<\infty}
                 (E_{\Lambda\le r}\mathcal K
                                \cap E_{|S|\le j}\mathcal K)} .
$$
则
$$
      \boxed{\quad
        \bigcap_{\epsilon>0}\mathcal D_{r+\epsilon}
                       =E_{\Lambda\le r}\mathcal K,\qquad
        E_{\Lambda<r}\mathcal K\subset\mathcal D_r
                       \subset E_{\Lambda\le r}\mathcal K .
          \quad}                                                     \tag{1}
$$
由 02 [真长度无正原子](../20261211-ising-c4-02-entropy/front/slope.md#稠密性)的内部二重交换子输入，全部 $r>0$ 有 $E_{\Lambda=r}=0$。故进一步有
$$
         \boxed{\quad \mathcal D_r=E_{\Lambda\le r}\mathcal K
                                     \quad(r>0).\quad}               \tag{1a}
$$
单取 (1) 无须无原子。对翻号奇偶可分别应用。这里的两空间是交，未把两个谱投影依次作用。下文还给出固定微分图的逼近版本。没有得到逼近的自旋上界或与阶数无关的 06 [低质量余项](../20261211-c4-06-exterior-response/disk/short.md)。

## 长度的另一个谱族

先令 $\mathcal K_*=\overline{\bigcup_{r>0}\mathcal D_r}$。该空间约化 $M$。事实上 $\cos(tM)$ 将 $\mathcal D_r$ 送入 $\mathcal D_{r+|t|}$，因为质量余弦波对原来的长度有速度一，且它保持每一个有限静止自旋带。由自伴性及 Gaussian 平均即得约化。楔反酉的内部共轭 $\mathfrak j$ 保持 $\mathcal D_r$ 和 $\mathcal K_*$。

其实 $\mathcal K_*=\mathcal K$。对每个共同有限谱的物理向量先取一枚固定总角。按 Casimir 稿 (1)，每个全角稿 (5) 的横向系数 $w$ 乘 $\chi_h(M)$ 后在 $\mathcal K_*$ 中。这里 $\chi_h(M)=\chi_0(hM)$，$\chi_0$ 是支在 $(-1,1)$ 的实偶 Gevrey 概率窗的 Fourier 变换，快降指数大于 $1/2$。对正紧质量带令 $h\downarrow0$，得 $w$ 在每个这样的带上都属 $\mathcal K_*$。实壳振幅在固定 $b,k$ 处的各部分和只多乘 $M$ 的函数。按全角稿的正壳展开，紧能量和正紧质量截断上恢复原向量，故其内部值几乎处处在 $\mathcal K_*$。也可先乘一枚 Gevrey 时间窗，再把窗缩回零。总角正交求和，最后用 t16y 共同有限谱稠密即得断言。

定义非负自伴 $\Lambda_*$ 的低谱为
$$
       E_{\Lambda_*\le r}\mathcal K
                          =\bigcap_{\epsilon>0}\mathcal D_{r+\epsilon}.
$$
它约化 $\mathfrak j$，且有
$$
  E_{\Lambda_*\le r}\le E_{\Lambda\le r},\qquad
       \cos(tM)E_{\Lambda_*\le r}\mathcal K
                     \subset E_{\Lambda_*\le r+|t|}\mathcal K .      \tag{2}
$$
首式只指谱序。从现在起，固定一根光轴，设
$$
    D=(Y^2+\Lambda_*^2)^{1/2},\quad Q_*=bD^2,\quad
    K_s^*=U(u=s,v=-s,y=0)e^{iQ_*/(2s)}K(W)
                                    \qquad(s>0).
$$
$U$ 是物理平移，$K(W)$ 为右楔真空标准实空间。星号在这里只标记新空间。它由酉搬运定义，记 Tomita 算子为 $S_s^*$，模算子为 $\Delta_s^*$。两者的星号不表伴随。无须先构造对应的局域代数，也不使用它与真实菱形的包含。

## 单向图的目标

取 $v\in\mathscr B=\bigcup_\lambda\mathcal B_\lambda$，$v^\natural$ 为 t16x 全角稿的反向波，$\widehat f(E)=\int f(t)e^{itE}dt$，$f$ 是紧支在 $(-s,s)$、快降指数大于 $1/2$ 的 Gevrey 时间窗，可复。将证明
$$
     \boxed{\qquad
       \widehat f(E)v\in\operatorname{Dom}S_s^*,\qquad
       S_s^*\widehat f(E)v=\widehat{\bar f}(E)v^\natural .
               \qquad}                                              \tag{3}
$$
右端仍是原来的反向波。重要的是任意小 $s$ 上使用原来半径，不扩大常数。

## 单项的半圈

按全角稿 (4)–(5)，先固定总角及一项 $E^q k^e(2b)^{-l}w$，$q\ge0,e=0,1$，允许 $l$ 为负整数。先以 $\chi_h(M)w=w_h$ 替代，故 $\Lambda_*\le h$。$E^q$ 放到时间窗的导数。分实虚和补上相位后只需考虑 $\mathfrak j w_h=(-1)^{q+e+l}w_h$，正如角零稿 (4) 前。设 $f$ 实，支在 $[-s_0,s_0]$，$s_0<s$。另用两份实光滑概率窗 $i_h(Y),j_h(v)$，支在 $(-h,h)$，横向的 $k^e$ 可放进 $i_h$ 的导数。令
$$
      R_{l,\delta}(z)=z/(z+i\delta)^{l+1}\quad(l\ge0),\qquad
           R_{l,\delta}(z)=z^{-l}\quad(l<0),\qquad\delta>0 .
$$
在对数 $b$ 的上半圈 $z=b e^{i\theta}$，$0<\theta<\pi$，反移 $K_s^*$ 定义中两份酉后，时间 $t$ 的被积向量为
$$
    \widehat j_h(z)R_{l,\delta}(z)\, e^{iz(s+t)}
         e^{-izD^2/(2s)} e^{-\,i(s-t)(k^2+M^2)/(4z)} x_h ,
                  \qquad x_h=k^e\widehat i_h(k)w_h .                \tag{4}
$$
这里省去 $2^{-l}$、$E^q$ 移导后常相位及实测试 $f^{(q)}(t)$。先乘右侧的热核，再乘长度指数。大负幂由 $\delta$ 固定，零端有至少一次零。取 $\Im z=y>0$。

记 $L=(k^2+M^2)^{1/2}$。由 (2)，
$$
                  \cos(\tau L)x_h
                     \in E_{D\le|\tau|+\sqrt2 h}\mathcal H_{\rm tr}
$$
在 $\mathcal H_{\rm tr}=L^2(dk;\mathcal K)$ 中成立。证明用 $\tau>0$ 时 $\sin(\tau L)/L$ 的横向卷积核
$$
 \tfrac12\,{\bf1}_{|Y|<\tau}J_0(M\sqrt{\tau^2-Y^2}).
$$
对 $Y$ 作 Fourier 可由二球面上一份平面波的平均直接验证，$J_0$ 则是一圈余弦波的平均。故从任一 $|Y_0|\le h$ 出发，内部长度至多为 $h+\sqrt{\tau^2-(Y-Y_0)^2}$，欧氏三角不等式给出目标半径。以差商对 $\tau$ 微分，再令支撑余量趋零，即得余弦式。

现在设 $\beta=i(s-t)/(4z)$，实部正。由 Gaussian 公式
$$
       e^{-\beta L^2}x_h
         =\frac1{\sqrt{\pi\beta}}\int_0^\infty
                       e^{-\tau^2/(4\beta)}\cos(\tau L)x_h\,d\tau .
$$
乘 (4) 的指数后，积分中波的范数除常数和 $\sqrt{|z|}\|x_h\|$ 外，至多
$$
        \exp\!\left[y\left(-(s+t)+h+
                    \frac{(\tau+\sqrt2 h)^2}{2s}
                            -\frac{\tau^2}{s-t}\right)\right]
                         \le e^{-c y(1+\tau^2)} .                  \tag{5}
$$
这里已计入 $|\widehat j_h|\le e^{hy}$。因 $s-t\le s+s_0<2s,\ s+t\ge s-s_0$，可先取 $h$ 足够小，$c>0$ 依赖 $s,s_0$。该绝对积分界允许先截 $D$、再以闭性去截断。也可在 $\widehat j_h$ 中分部积分，取得任意固定幂的 $|z|$ 大端衰减而不改变 $e^{hy}$。

为严格读实边，先在 (4) 最左乘 $E_{D\le A}$，$A$ 固定。$y\ge1$ 用 (5)，积分只多 $C\sqrt{|z|/y}$。$y\le1$ 直接用有限指数界 $e^{A^2/(2s)}$ 和右侧热核收缩。于是该向量在上半面全纯，按 $db/b$ 在整个半圈一致二次有界，强连续到两条实半轴。负边由 $z=-b$ 给出，$R_{l,\delta}(-b)=(-1)^l\overline{R_{l,\delta}(b)}$，横反射 $k\mapsto-k$，与 $i^q$ 或 $i^{-q}$ 的导数相位共同给楔反酉 $J_W$。该截断与楔推进及反酉交换。按楔标准实空间的半圈公式，截后正边属于 $K(W)$。送 $A\to\infty$ 只需使用实边普通二次收敛及 $K(W)$ 闭性。搬回两份酉，得单项正则波在 $K_s^*$。复系数按实虚两份组合，反序波由换 $(E,b,k)\mapsto(-E,-b,-k)$ 再作内部共轭给出。

最后令 $h\downarrow0$ 再令 $\delta\downarrow0$。实轴 $|R_{l,\delta}(b)|\le b^{-l}$，故正反两端均由全角稿在真壳上的绝对和估计支配，用闭图取极限。对每个固定总角，有限负 Laurent 项同样由原稿的实壳上盖处理。再由全角稿 (1) 的反向一致上盖和固定总角的正交求和，得到 (3)。用到的幂级数分解和反向符号都来自同一全角稿，只在单轴半圈把长度改成了 (2)。

## 临界时间窗确定谱上端

记
$$
      d(v)=\limsup_{R\to\infty}
          \frac{\log^+\|{\bf1}_{R\le E<R+1}v^\natural\|}{2\sqrt R}.
$$
这就是 t16y 光向增长稿的全能量读数。由 (3)，
$$
               \boxed{\quad q_v^*(n)\le d(v)^2\quad}              \tag{6}
$$
其中 $q_v^*(n)$ 是 $Q_*$ 在基准光轴 $n$ 上的谱上端。具体地，令 $T_s=(s/\pi)\log\Delta_s^*$。由酉搬运及 $e^{iu B}Q_*e^{-iuB}=e^u Q_*$，$B$ 为楔推进生成元，
$$
       e^{itT_s}=U_s e^{i(1-e^{-2st})Q_*/(2s)}
                                   e^{-2istB}U_s^*
                 \longrightarrow e^{itQ_*}\quad\text{强},
$$
$U_s$ 为 $K_s^*$ 定义中的小平移，故 $T_s$ 强预解趋 $Q_*$。给定 $A>d(v)^2$，取 $d(v)^2<L<\tau A<A$。用 t16y 临界时间窗 (1) 的 $f_s$，$\widehat f_s(E)v\to v$，由 (3) 有
$$
       e^{-\pi A/(2s)}\|S_s^*\widehat f_s(E)v\|
        \le C e^{-\pi(A-L/\tau)/(2s)}
                                  \|e^{-2\sqrt{LE}}v^\natural\|
        \longrightarrow0 .
$$
右端范数由分单位能带有限。故 $T_s>A$ 在 $\widehat f_s(E)v$ 上的投影范数趋零，换回 $v$ 得 $Q_*\le A$ 的谱支撑。下降 $A$ 即得 (6)。

只作同轴实推进，使 $b$ 变为 $\rho b$，写 $v_\rho$ 为所得波。它仍属于某个共同有限谱带。$Q_*$ 按光标架的齐次性给 $q_{v_\rho}^*(n)=\rho q_v^*(n)$。t16y 光向增长稿 (5) 后的极限是 $d(v_\rho)/\sqrt\rho\to\sqrt{q_v(n)}$，其中 $q_v(n)$ 为**原**光荷谱上端。对 $v_\rho$ 用 (6) 后送 $\rho\to\infty$，得
$$
             q_v^*(n)\le q_v(n)\qquad (v\in\mathscr B).             \tag{7}
$$
由[单向锐低谱 (1)](sharp.md)，(7) 给 $E_{Q\le l}\le E_{Q_*\le l}$。反向由 (2) 与 $b,Y$ 外变量的直接积分成立。故 $Q=Q_*$，在 $b>0$ 上用各自的 $b(Y^2+\Lambda^2)$ 表示，得 $\Lambda=\Lambda_*$。这证明 (1)。证明对 $Q_*$ 不要求相异方向的 Lorentz 协变，只用同轴推进。

## 图逼近及局限

若 $w\in E_{\Lambda\le r}\mathcal K\cap\operatorname{Dom}(1+M)^k$，则对任意 $\epsilon>0$ 可在该质量图中由 $E_{\Lambda\le r+\epsilon}\cap E_{|S|\le N}$ 内向量逼近，$N$ 可依精度。事实上先用 (1) 在 $r+\epsilon/2$ 以内作普通逼近，再施加固定的 $\chi_h(M)$，$h<\epsilon/2$。该乘子由余弦传播至多增加 $h$ 的支撑，保持有限静止自旋，且从普通二次空间到该图有界。最后送 $h\downarrow0$。若要求同时逼近静止自旋导数，则此论证本身没有给出。

特别，原来 06 短长度稿所说的两个闭子空间的角度退化不能阻止逐向量、允许任意大自旋上界的逼近。对随红外尺度移动的输入，(1) 还没有保证其 (8) 所需的统一自旋预算。原同轴反例涉及无自旋上限的统一紧性，不与此处相冲突。

**核验范围。** 单向虚拟图使用与全角稿相同的两份反向波。检查了 (5) 的 $2s$ 极值、$db/b$ 两端和变动锐门槛的方向。候选依赖以页首为准。没有证明全部自旋常数一致，也没有证明 Comparator C。
