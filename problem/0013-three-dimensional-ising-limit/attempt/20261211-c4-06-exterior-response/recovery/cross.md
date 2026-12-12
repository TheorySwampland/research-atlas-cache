# 一次端点多项式足以通过双腿混合差

Lacia，ising-06，2026-12-12，第一版。采用本目录[软端 (8)](soft.md)、[单腿距离 (1)–(2)](lever.md)、主端[反向位移](../jet/hyperbola.md)、[双楔拼合](../jet/product.md)、[独立热时 (1)–(6)](../jet/affine.md)及[实时间格 (1)–(10)](../jetcheck/strip.md)和相应上游候选输入。这里用实时间格的核分解、基本积分、尾估计及其记号。以下在一枚实际切线上，不在内部空间作尺度平均。

## 全横轴公式

两横窗 $I<J$ 相距正。点的横坐标为 $y,z$，$Y=i\partial_k$ 为横质心。记 $b$ 为当前光面动量，$a$ 为法向动量，$E=1+a+b$。对两枚磁点 $x_i=y,z$ 分别以 $a_i$ 表单腿法向位移生成元。$\Psi_\eta$ 为中心化双磁波，用实光滑 $\eta$ 在 $I\times J$ 内紧支测试。$\zeta_\eta$ 为去掉 $b$ 的内部截面。$g$ 为实光滑有界剖面，各阶导数有界，先设在两窗邻域分别仿射。写
$$
 \begin{gathered}
    d_g=\frac{g(z)-g(y)}{z-y},\qquad
    D_i g=g'(x_i)-d_g,\qquad
    \Delta_g=G_g-g(y)-(Y-y)d_g,\qquad G_g=\mu(g(Y+x)),\\
    U=(Y-y)(z-Y),\qquad
    T^{[1]}_\eta=-Y^2 T_\eta+
                Y T_{(y+z)\eta}-T_{yz\eta}.
 \end{gathered}
$$
$T$ 为依赖磁窗的线性读数。最后一行是 $U$ 的有序写法，$Y$ 在热乘子以后，$y,z$ 先乘到磁窗上。$U$ 在端点处的两个一次零点都用到。

设 $0<b_0<R$，取 $\xi$ 支在 $b\in[b_0,R]$ 和任意固定有界横区 $Y\in K$；$K$ 可以包含两端点。令 $N_n(\xi)=\sum_{j=0}^n\|E^{1/2} k^j\xi\|$。对任意固定正紧段内的 $t_y,t_z$，有 $\gamma>0$ 和整数 $n$ 使
$$
 \boxed{\begin{aligned}
 \left|\left\langle\xi,
     \left[b\Delta_g (e^{-\epsilon t_y a_y}-1)
             (e^{-\epsilon t_z a_z}-1)\Psi\right]^{[1]}_\eta
                          \right\rangle\right|
           &\le C\epsilon^{1+\gamma} N_n(\xi),\\
 \left|\left\langle\xi,
    \left[b\Delta_g a_i e^{-\epsilon(t_y a_y+t_z a_z)}\Psi
                    -\Psi_{\partial_i((D_i g)\,\cdot)}\right]^{[1]}_\eta
                          \right\rangle\right|
           &\le C\epsilon^\gamma N_n(\xi) .
 \end{aligned}}                                                      \tag{1}
$$
首行成立时只需 $g$ 在当前两腿均有上述仿射式。两行均可对 $t_y,t_z$ 作任意固定次微分，常数可依赖微分次数。第二行的微分 $\partial_i$ 作用于整个磁窗，故须保留 $T^{[1]}$ 的次序。下面证明第一行。把单腿距离稿 (1) 乘另一份距离即给单腿的相同加权式，与第一行相加后对 $t_i$ 微分即得第二行。

## 实时间格内的波

沿用实时间格的双楔实核。先处理第 $i$ 腿的真空波，其位置在 $I_i$，另一腿 $j$ 的位置在 $I_j$。$g$ 在 $I_i$ 的仿射式为 $F$。取 $s,t>0$ 为两腿实时间的量级，符号分别为 $\sigma,\tau$。$h(l)$ 光滑紧支在 $(-2,2)$，实际时间为 $\sigma s e^l$。令
$$
 \begin{gathered}
    Q(x)=\int h(l)e^{i\sigma e^l x}\,dl,\qquad d=s/(2b'),\\
    U_d(k)=\widehat f(k)\,J_X[Q(d(k^2+N^2))],\\
    W_s=b'(G_g-F(Y')) U_d .
 \end{gathered}
$$
这里 $f$ 为第 $i$ 腿横窗，$J_X$ 为单磁嵌入，$N$ 是磁质量，$b',Y'$ 是真空槽的外变量。$G_g$ 的外变量亦取 $Y'$。可在这条腿保留纵向涂抹，此时只多一个 $b'$ 的有界标量。常数只花 $h$ 的固定有限阶半范数，下略。下文各估计先限制 $b'\le C_0$，$C_0$ 是足够大的固定常数，稍后处理无穷尾。取 $\chi\in[0,1]$ 在 $I_i$ 邻域为零、$I_j$ 邻域为一，置 $L=b'G_\chi$。有
$$
 \begin{aligned}
      \|W_s\|&\le C s^{1-\delta/2},&
      \|E^{1/2} W_s\|&\le C s^{1/2-\delta/2},\\
      \|\sqrt L W_s\|&\le C s^{3/2-\delta/2},&
      \delta&=\beta-1/2<1/4 .
 \end{aligned}                                                       \tag{2}
$$
这里 $0<s\le1$，且三式均在包含任意小正 $b'$ 的整个有界带上使用。

先核对 $d\le1$。记 $D_F=G_g-F(Y')$，$K_*^2=M^2+k^2$。在 $I_i$ 小邻域内，
$$
       |D_F|\le C\Lambda^2,\qquad
       G_\chi\le C\Lambda^2,\qquad
       G_{(g'-F')^2}\le C\Lambda^2,
$$
由质心零及剖面在邻域内实际仿射。对 $U_d$ 沿用实时间格 (3) 的 Taylor 展开，保留项支在 $I_i$，余项在任意固定横向矩及 $M^a$ 下为 $O(d^{H-(a+\delta)/2})$，$H$ 可任取，$a=0,1$。对各保留项的偶质量波，把实时间格 (4) 的余弦分片用在 $\Lambda^j$ 上，费用至多 $C_j d^{j/2-\delta/2}$，$j$ 任意固定非负整数。估含 $D_F$ 的项时只把长度权用在保留项上，余项用 $|D_F|\le C(1+|Y'|),\ G_\chi\le1$。得到
$$
 \begin{aligned}
       \|D_F U_d\|&\le C d^{1-\delta/2},&
       \|D_F^2 U_d\|&\le C d^{2-\delta/2},\\
       \|\sqrt{G_\chi}D_F U_d\|&\le C d^{3/2-\delta/2},&
       \langle U_d,G_{(g'-F')^2}U_d\rangle&\le C d^{1-\delta}.
 \end{aligned}
$$
全质量型恒等式给
$$
   \|K_* D_F U_d\|^2
      =\Re\langle K_*^2 U_d,D_F^2 U_d\rangle
                           +\langle U_d,G_{(g'-F')^2}U_d\rangle
      \le C d^{1-\delta}.
$$
其中 $\|K_*^2U_d\|\le C d^{-1-\delta/2}$。型恒等式是内部方差加横导平方，$F(Y')$ 的线性项在横向求导，可先在大盒截断再由上述横向矩上盖去掉。因此固定 $b'$ 纤维三式的费用分别为
$b'd^{1-\delta/2}$、$b'd^{1-\delta/2}+\sqrt{b'}d^{1/2-\delta/2}$、$(b')^{3/2}d^{3/2-\delta/2}$。皆可按 $s/2\le b'\le C_0$ 积平方，因为 $\delta>0$。

当 $d\ge1$ 时，实时间格 (5) 给 $\|(1+|Y'|)U_d\|\le C d^{1/4-\delta_-/2}$，$\delta_-=\alpha-1/2>0$，多一次 $K_*$ 的各项也可用此上盖。故在 $b'\asymp B\le s/2$，普通及半阶图费用至多 $C B d^{1/4}$ 与 $C\sqrt B d^{1/4}$。加 $\sqrt L$ 只需在第一项上多付 $C\sqrt B$。三项的二幂和均给 (2)。

## 正转移的输出荷

在 $t'=0,\tau t$ 处令 $W'=e^{-it'a}W_s$。由 (2)，
$$
      \|\sqrt L W'\|
         \le C s^{1-\delta/2}\big(\sqrt s+t/\sqrt s\big).           \tag{3}
$$
确实完整位置概率下 $\sqrt{G_\chi+\rho}$ 的速度型有一致上盖，$\rho>0$，因 $|\chi'|^2\le C\chi$。在 $b'$ 纤维给乘子 $\sqrt{b'}(\sqrt{G_\chi+\rho}-\sqrt\rho)$ 加实指数相位，$a=K_*^2/(2b')$ 共轭后二次系数一致有界。按质量型正性比较一次项，得此乘子与 $a$ 的一重交换子在对角上由 $C\|v\|\|\sqrt a v\|$ 控制。为取得 (3) 需对 $\langle v,L v\rangle$ 微分。直接对 $L=b'G_\chi$ 作同一指数共轭，其二次系数是 $b'G_{(\chi')^2}/2\le C L$。故
$$
       |\langle v,[a,L]v\rangle|
                         \le C\|\sqrt L v\|\|\sqrt a v\| .
$$
在 $b'$ 固定有界带，$L$ 有界并保型域。先对普通算子域中的热平滑近似沿实群积分，再由型域收敛，得
$\|\sqrt L e^{-it'a}v\|\le\|\sqrt L v\|+C|t'|\|\sqrt a v\|$。这给 (3)。

取另一腿的零面磁窗 $B(0)$，纵向转移 $p=b'-b$。记 $B_+(0)$ 为加乘 $p_+$ 的窗。取 $s_+=1/7$，故 $s_+>\delta/2$ 且
$$
              \nu=1/2-\delta/2-2s_+>0 .
$$
主张
$$
 \left|\langle B_+(0)e^{-it'a}\xi,W'\rangle\right|
      \le C\|E^{1/2}\xi\|
         \left(s^{1+\nu}+t^{\,1-2s_+}s^{1/2-\delta/2}\right).
                                                                    \tag{4}
$$
在 $p\asymp D>0$ 用光滑二幂窗。由磁点型的 $P=b-L$ 群不变性，输出必须在 $L\ge c D$，同[单腿距离稿 (8) 后](lever.md#分开两个转移方向)。可在 $W'$ 上乘 $Q_D=q(L/D)$，$q$ 在零附近为零并在 $[c,\infty)$ 恒一。于是 (3) 给普通范数
$$
    \|Q_D W'\|\le C D^{-1/2}
                     s^{1-\delta/2}(\sqrt s+t/\sqrt s).
$$
由固定有界 $b'$ 带的光面乘子上盖，
$\|E^{1/2} Q_D W'\|\le C D^{-1}s^{1/2-\delta/2}$，因为 $D$ 有固定上界，在 $1-q$ 上可用普通 Fourier 反演。两式插值至 $s_+$ 后，按[单腿距离稿 (7)](lever.md#分开两个转移方向)应用任意转移界。频窗 $p$ 在此段有 $O(D)$ 的 Fourier 逆变换一次范数。结果是
$$
     C D^{1/2-s_+}\|E^{1/2}\xi\|\,
           s^{1-\delta/2-s_+}(\sqrt s+t/\sqrt s)^{1-2s_+}.
$$
对 $D$ 求和即证 (4)。这里没有把 $L$ 与 $e^{-it'a}$ 交换。


## 横向距离移过实磁点

按独立热时稿 (4) 把 $b\Delta_g$ 的作用分成 $bD_F$ 和局部切向平移。后者仍是该稿 (5)，只多了 $U$，按定义展开成有限份有界横窗测试，原有的格上盖照用。前者在这一实时间格中的配对是
$$
                    \langle (B(\tau t)-B(0))\xi,W_s\rangle ,
$$
现在必须插入 $U$。先在 $\xi$ 端吸收 $b^{-1}$ 和 $U/(Y-x_i)$，剩余权就是 $b(Y-x_i)$。吸收的因子只改变固定横盒内测试的有限阶半范数和磁窗；仍用 $\xi$ 表示新测试。对乘积磁窗作以下计算，再由光滑张量展开求和。

令 $A_i=b(Y-x_i)$，$B(t')$ 的磁点位于 $x_j$。在型意义有
$$
 B(t') A_i=A_i B(t')-(x_j-x_i)[b,B(t')]
                                 +i t'\partial_{x_j}B(t') .         \tag{5}
$$
先保留纵向实涂抹。确实 $e^{ilA_i}$ 在位置上给出
$(u,v,x)\mapsto (u,v+l(x-x_i)+l^2 u/2,x+l u)$，对实 $l$ 微分即得。也可在紧带间用弱导数，$\partial_{x_j}$ 移到磁窗上。$b$ 的交换子在未涂抹的频率侧正好是 $p$。取差时令 $t'$ 分别为 $\tau t,0$。三项按下列方式估计。

* 第一项把 $A_i$ 移至 $W_s$。$D_F$ 不依赖 $x_i$，与外部 $b'(Y'-x_i)$ 对易。裸点热波在实时间 $u=\sigma s e^l$ 上有 $b'(Y'-x_i)=-iu\partial_{x_i}$ 的作用，见独立热时稿 (4) 后。这次微分可移给磁窗，$e^l$ 吸入实时间格的核。故只多一份 $s$。在 $b'\le C_0$ 上用两时刻各自的任意转移界及 (2) 插值，费用至多 $Cs^{2-\delta/2-s_+}\|E^{1/2}\xi\|$。
* 中间项对正转移用 (4)。对负转移，令 $B_-(0)$ 表乘 $(-p)_+$ 后的读数，$B_-(t')=e^{it'a}B_-(0)e^{-it'a}$。取 $\delta/2<\lambda<(1-\beta)/2$，区间非空。由[软端 (8)](soft.md)，
    $$
         \|\mathbf1_{\{b'\le C_0\}}(B_-(t')-B_-(0))\xi\|
                       \le C t^\lambda\|E^{1/2}\xi\|.
    $$
    输出差用 $\mathcal E_\lambda$，输入差用 $B_-(0):\mathcal E_{1/2-\lambda}\to\mathcal E_0$。特别 $1/2-\lambda>\delta/2$，所用 $b$ 窗在实时间演化中保持不变。故与 (2) 合用只付 $Cs^{1-\delta/2}t^\lambda\|E^{1/2}\xi\|$。$x_j-x_i$ 只是磁窗的光滑因子。
* 最后一项对 $\partial_{x_j}$ 分部，直接用任意转移及 $t$ 的显因子，费用为 $Ct s^{1-\delta/2-s_+}\|E^{1/2}\xi\|$。

在 $b'>C_0$ 的外段，以上分项可统一略去任意固定幂的误差。给出理由以免在大端偷用内段条件。$x_i,x_j$ 的两磁窗有固定间距。将 $e^{-it'a}W_s$ 在 $b'\asymp B>C_0/2$ 上限在第 $i$ 窗的稍大邻域，其余部分由实时间格 (6) 后的横向展开得 $C_H s^{-C_*} B^{C_*}((s+t)/B)^H$ 的半阶图上盖，$H$ 任取。此处 $s,t$ 均在 $[\epsilon^{2-c},\epsilon^c]$ 内的固定倍数，$0<c<1/4$。在保留的部分，$B(0)$ 的固定点零旋转强制 $b'(Y'-x_j)=b(Y-x_j)$。左边模至少 $c_1 B$。取 $C_0$ 大到使 $\xi$ 的原横盒不满足此条件。按[实时间负转移 (4)](../jet/transfer.md#位置截断的误差)，$e^{-it'a}\xi$ 在 $|Y|\gtrsim B$ 上的半阶图费用为 $C_H t^H B^{-H}N_{n_H}(\xi)$，因对横向自由群可截 Taylor 至任意固定次，质量部分与 $Y$ 对易。额外的 $p$ 在此大端只多一次 $B$。故取 $H$ 足够大后，任意转移估计的全部多项式损失都可吸收，和为 $O(\epsilon^3 N_n(\xi))$。该步只用了 $K$ 有界，没有用它与端点分离。保留或撤去纵向涂抹都可用同一估计，在固定带上按点型收敛即可。若使用实时间格的紧支核，先对每个变量作光滑乘积展开，分部所需的窄格半范数依赖仍为固定阶。式 (5) 各项的弱定义也可先在两端 $b$ 带和能量带核验，再用相同的型估计与右槽的普通图上盖解除截断。

## 求和和恢复

对 $\log s,\log t$ 取单位格，设 $s,t$ 暂表格中心。记
$$
             w=\tfrac12\log(st/\epsilon^2),\qquad
             v=\tfrac12\log(s/t).
$$
格权上盖是 $C(1+|T|)^m e^{-c_0 w^2-|v|}$，$T$ 为共同热时对数频率。算子系数 $N_n(\xi)$ 及该多项式先略去。除原有的切向平移上盖外，需加的各项为
$$
    s^{2-\delta/2-s_+},\qquad
    s^{1+\nu},\qquad
    t^{1-2s_+}s^{1/2-\delta/2},\qquad
    s^{1-\delta/2}t^\lambda,\qquad
    t s^{1-\delta/2-s_+},\qquad \epsilon^3 .
$$
三种含 $s,t$ 的乘积中，两幂之和大于一，差的模小于一。于是按 $s=\epsilon e^{w+v},\ t=\epsilon e^{w-v}$ 直接求和，得 $\epsilon$ 的严格高于一次的幂。对前两项 $s^{1+\theta}$ 用中央格 $s\le C\epsilon^c$，在 $\theta>0$ 部分多得 $\epsilon^{c\theta}$，一次项至多有对数损失。切向平移及中央格以外的真实混合差按独立热时稿 (5) 后的原估计，因 $U$ 已为有限个有界横窗和磁窗的和，仍有 $O(\epsilon^{1+\gamma})$ 上盖。该求和在 $t_y,t_z$ 各自的固定正紧段一致。

对大 $|T|$ 按实时间格 (10) 及独立热时稿的双权图证明作任意固定次分部，插入 $U$ 的各项也有 $C_m(1+|T|)^{-m}$ 的粗上盖。小频率用上述严格幂和固定多项式，在 $|T|\le\epsilon^{-\kappa}$ 先取 $\kappa$ 足够小，再在补段选分部次数足够大，反演即得 (1) 首行及所需导数。结合[单腿距离稿](lever.md)得次行。原证明在 $r<1/2$ 的图上使用双权时，可固定介于 $\delta$ 和 $1/2$ 之间的指数，所有相应费用均由本页的半阶上盖支付。


## 静止转动及线段平均

写 $K_*^2=M^2+k^2$，$E_t=e^{-tK_*^2}$，静止转动 $J=MS$。在刚才的输入之外，使用主端[局部推进 (2)–(4)](../jet/boost.md)的换轴及零壳前提。用该稿定义的
$$
       Q_g\eta=\sum_i
              \left(\zeta_{x_i(D_i g)\partial_i\eta}
                           -Y\zeta_{(D_i g)\partial_i\eta}\right).
$$
则在任意固定的有界横区和 $\psi$ 支在该区时，
$$
  \boxed{\quad
     \left|\left\langle\psi,\left[\Delta_g J E_t\zeta-Q_g
                                   \right]^{[1]}_\eta\right\rangle\right|
      \le C t^\gamma\sum_{j\le n}\|(1+K_*^2)^{1/2} k^j\psi\|.
    \quad}                                                          \tag{6}
$$
证明是将 (1) 次行分别换磁窗为 $\eta,x_i\eta$ 再作求和，沿用该稿 (3)–(4) 的计算。$T^{[1]}$ 中端点系数在微分之前，$Y$ 在整个热波之后，所以可在各式得到时将整个式子取 $[1]$，没有让 $Y$ 穿过热波。取内部截面用 $1\le b\le2$ 的任意二次窗和一次 $\log b$ 导数，同实时间格的取值步骤。此处仍允许 $g$ 在两窗分别取任意仿射式。

特别取 $\chi_1$ 左零右一，$\omega$ 为两闭窗凸包邻域上恒一的实光滑紧支窗。取内部 $V$ 在 $M^3,(1+M)J$ 的域内，定义
$$
 \begin{aligned}
   C_t(V,\eta)
      &=\langle G_{\chi_1}\omega V,(E_t J\zeta)^{[1]}_\eta\rangle
               -\langle G_{\chi_1}\omega J V,(E_t\zeta)^{[1]}_\eta\rangle,\\
   I_V(r)&=\int (Y-y)(z-Y)\,
                            \langle V,\zeta_{y,z}(Y)\rangle\,dY .
 \end{aligned}
$$
$I_V$ 按磁窗读取，由共同平移只依赖 $r=z-y$。若 $V$ 是横反射偶，则
$$
       \lim_{t\downarrow0} C_t(V,\eta)
             =\int\eta(y,z)\, r^2\,\partial_r
                            \big(I_V(r)/r^2\big)\,dy\,dz .           \tag{7}
$$
导数按分布。确实仿射端点项和 $JV$ 项按[转动流 (4)](current.md#端点导数消元)消去。余下的是 $(Q_{\chi_1})^{[1]}$ 的配对。因 $D_i\chi_1=-1/r$，$(x_i-Y)\partial_i U=U$，且横反射偶性使
$$
   \int U (x_i-Y)\langle V,\zeta_{y,z}(Y)\rangle\,dY
                        =\begin{cases}
                              -r I_V/2,&x_i=y,\\
                               r I_V/2,&x_i=z ,
                          \end{cases}
$$
其值为 $\int I_V\big((\partial_y-\partial_z)\eta/2-2\eta/r\big)dy\,dz$。分部即得 (7)。

再取 $V_e=J_t[H_0(eM)]$，其中 $H_0$ 是光滑紧支实偶窗的 Fourier 变换，$H_0(0)=1$。用 02 [端点仿射扣除 (6)](../../20261211-ising-c4-02-entropy/front/profile.md#端点的仿射扣除)及其候选输入。因 $U$ 两端为零，$\partial_Y^2 U=-2$，可在 (7) 右端先分部再送 $e\downarrow0$，得到
$$
  \boxed{\quad
    \lim_{e\downarrow0}\lim_{t\downarrow0} C_t(V_e,\eta)
        =\int\eta(y,z)\,r^2\partial_r
                        \int_0^1P_X(r,w)\,dw\,dy\,dz .
        \quad}                                                       \tag{8}
$$
这是没有共同热时平均的两端式。它与[转动流 (7)](current.md#线段平均)不同，平台只用一份，右端多一次距离导数。在 (8) 的极限对全部非负磁窗非负的附加条件下，$r\mapsto\int_0^1P_X(r,w)dw$ 单调不减。因其绝对值至多 $C K_X(r)$，在无穷处趋零，故本身非正。若每枚切线上都满足这个条件，按[线段平均归约](../../20261211-conformal-locality/escape/length/average.md)可接至 Comparator C。

**范围。** 这里的 $U$ 在热截断后插入，是端点参数和输出横坐标组成的多项式。没有把它替换为 $\Lambda^2$ 的一次幂。(8) 尚无符号证明，两个极限也没有交换。只有 (1) 第二行和 (6) 才需要单腿展开，其中仿射条件仍在使用。

## 版本

直接核对的主端反向位移、双楔、独立热时、实时间格、实时间负转移及局部推进的 Git blob 依次为 `b7b46f11ab08`、`5cb189905c10`、`d9cdd9ec84ce`、`47abdc157a71`、`c5927e4caf22`、`18a215e345d8`。本目录用软端第二版、单腿距离和转动流第一版。
