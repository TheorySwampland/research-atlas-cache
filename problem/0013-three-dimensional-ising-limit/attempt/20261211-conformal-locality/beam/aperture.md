# 磁片和梯度片采用不同的宽度

Lacia。取题定三维最近邻临界零场无限体积自由态。接 t16v [换面窄条 (2)–(5)][start]、[单梯度 (2)–(5)][one]、[固定角带 (2)–(5)][band]、[联合谱 (1)–(5)][mellin]和[角带首项 (2)][shell]，另用本端[窄条 (2)–(3)](../shellflux/strip.md)、05 [质量截断 (3)、(6)][cut]。均按这些手稿的候选前提，尤其是实际面梯度、换面及回归测度的条件。这里先用高阶修正让载频包络宽至 $R^{1-\epsilon}$，再把需保留的梯度片和磁片分开选，远处但贴右端的部分使用已知角带上界。

## 结论

若完整 Comparator C 失败，取所引回归测度 $\pi$，$\mu$ 是联合谱稿在单点能量空间中由 $D(-e_2)$ 生成的旋转、对数伸缩联合谱，按
$$
         D(-p)\ \longleftrightarrow\
         |p|^{1/2} e^{ij\varphi+i\lambda\log|p|},\qquad
                p=|p|(-\sin\varphi,\cos\varphi)
$$
约定符号。$D$ 在此处是向量值梯度余项，$\lambda$ 为实数，$j$ 为整数。$1/2<\alpha\le\beta<3/4$ 为磁滑动幂。则对每个非空有界开区间 $S\Subset(0,\infty)$、任意 $c,\eta>0$，
$$
 \boxed{\quad
      \lim_{R\to\infty}R^{4\beta-1+\eta}
          \mu\{j/R\in S,\ |\lambda|\le cR^\sigma\}
                     =\infty
           \qquad\left(\sigma>\frac{4\beta-2}{3}\right).
       \quad}                                                       \tag{1}
$$
可取严格小于 $1/3$ 的 $\sigma$。在相对角带总质量 $\asymp R^{-1}$ 面前，(1) 只给出一个可能趋零的必留份额。t16v [射线消散 (2)][escape]只排除了固定宽度内保留正比例，尚无法和 (1) 直接矛盾。

## 先保持原法向读数

可取 $\sigma<1/2$。取很小的 $0<\nu<\sigma$，令
$$
   L=R^{-1+\nu},\quad B=c_0 R^{-1+\sigma},\quad
   H=R^{-1+\delta},\qquad 0<4\delta<\nu ,
$$
$c_0$ 充分小于 $c$，$\delta$ 稍后还会缩小。三段按固定角带稿 (3) 严格选在 $I<U<J$。取有限正 $\pi$ 测度的集合 $E$，使线段密度测试有共同的严格下盖。用联合谱稿的同一组
$$
 \begin{aligned}
  g_R(x)&=\chi_1(x_1)G(x_2/L)e^{iRx_2},\\
  P_R&=(\xi_0\otimes\xi_0)
   \big(a_1(y_1,z_1)B_0(y_2/L,z_2/L)
                        e^{-iR y_2}b(R(z_2-y_2))\big).
 \end{aligned}
$$
这里 $G,B_0,b$ 用光滑紧支窗，$b$ 的 Fourier 变换在所需份额段非零。$A$ 是真面时间能量，$W=\chi_0(M)\ell$ 为 05 的固定质量截断，$\ell=M^{-2}\Theta$。按窄条稿和联合谱稿 (2) 的换元，
$$
        \|P_R\|_2\lesssim \sqrt L R^{2\beta-5/2},\qquad
        \liminf_{R\to\infty}\frac R L
                     |E_X[(A W(g_R))P_R]|>c_1\quad(X\in E).         \tag{2}
$$
这里只用 $RL\to\infty$ 有正幂速度，故任意上述 $\nu$ 均可。第一式中的无序四点只按固定的左右分离片对边际积的上盖使用。

令 $\psi\in C_c^\infty(1,2)$ 为概率窗。在 $z=1$ 将 $z e^{u z}$ 取到 $m$ 阶 Taylor 多项式 $T_m(u,z)$，定义
$$
    f_R(t,x)=R\psi(Rt)\,
           T_m\!\left(Rt,\frac{-i\partial_2}{R}\right) g_R(x) .
$$
这与原窗同支撑，是有限个相同形式的窗之和，各项在第二坐标包络 $x_2/L$ 上有共同光滑上盖。置 $n$ 为初始法向，$n_\theta=n\cos\theta+e_1\sin\theta$，$Q_{X,n}$ 为逐面逆质量迹。则 $m$ 充分大时，
$$
  \begin{aligned}
      E_X[Q_{X,n}(f_R)P_R]&=R^{-1}E_X[(A W(g_R))P_R]+o(L R^{-2}),\\
      E_X[Q_{X,n_H}(f_R)P_R]&=O_N(R^{-N}) .
  \end{aligned}                                                       \tag{3}
$$
首式按原稿用质量截断消去实解析余项，每次分部至少省 $(RL)^{-1}$。在 $p_2\in[R/2,2R]$，若 $a=(m_0^2+|p|^2)^{1/2}$，$m_0$ 为谱质量，则
$$
    |e^{-u a/R} T_m(u,p_2/R)-a/R|
      \le C_m\big[\, |(p_2-R)/R|^{m+1}
                                +(m_0^2+p_1^2)/R^2\,\big].
$$
乘 $W(g_R)$ 后由质量截断的快降和 $d^2p\,d\rho_0/(2a)$，二次范数至多
$C_m\sqrt{L/R}\big((RL)^{-m-1}+R^{-2}\big)$。频带外按包络给任意逆幂，低动量的对数可积。乘 (2) 首式，相对误差为
$O(R^{2\beta-1}((RL)^{-m-1}+R^{-2}))$。故只须 $(m+1)\nu>2\beta-1$。第二式按换面窄条稿 (4) 在斜面作分部，代价至多每阶 $C(H^{-1}+L^{-1})$，严格小于 $R$ 一幂。

## 三段梯度

采用单梯度稿 (2)–(3) 的平滑、留空档及极限顺序，记 $g_{\theta,s}$ 为 $f_R$ 在斜时间 $s$ 的面窗，
$$
     J_g=\mathcal D_X(x_1g)-w_1\mathcal D_Xg,\qquad
     V_s=\sum_l a_l u_{l,s}\nabla v_{l,s}.
$$
$w$ 为能量发生位置，$\mathcal D_X$ 的乘子是 $D_X(-p)$。$s$ 范围长 $O(H)$。对 (3) 两式之差，取绝对值后可用两倍的
$\int_0^H\int|\langle J_{g_{\theta,s}},V_s\rangle|ds\,d\theta$
上盖，先在每个 $X$ 作空档极限。全域有 $\|V_s\|_{L^2(ds)}\lesssim\sqrt L R^{2\beta-5/2}$，按该稿的预测鞅式。带正余量用同一上盖的上极限，$P_R$ 的原时间磨光最后撤去。以下空间限制均作为内积中的分区，不要求分区后的 $V$ 仍是梯度。

位置分为三处，取 $J'$ 是右磁片的第一坐标区间的固定增厚，仍保留 $w_1-x_1\in S$ 的严格余量。下两项中 $w_1\in J'$。

* 在 $w_1\notin J'$，有
  $$
       \|(1+|w|)V_s\|\lesssim_\kappa
                  L R^{\beta-3/2} H^{3/2-\beta-\kappa}.
  $$
  这是联合谱稿 (3) 的环求和只取半径有固定下界的部分。配未限角的两份梯度余项，在 $ds\,d\pi$ 的二次范数中各至多 $C R\sqrt L$。用一次位置权承担 $w_1$。两次时间积分后相对 $LR^{-2}$ 的费用至多
  $C_\kappa \sqrt L R^{\beta+3/2}H^{3-\beta-\kappa}=o(1)$。
* 在 $|w_2|\ge B$，可用
  $$
    \|V_s\|\lesssim_\kappa
       L B^{-3/2+\kappa}R^{\beta-3/2} H^{3/2-\beta-\kappa}.
                                                                    \tag{4}
  $$
  具体对每个右磁点，取到它的距离 $\ell\gtrsim B$ 的二幂环。左槽给 $R^{\beta-3/2}$，右梯度在略高于二的矩给 $H^{3/2-\beta-\kappa}\ell^{-2+\kappa}$。这些是单梯度稿 (4) 证明中的逐环估计，因 $H\ll B$ 可在环单位使用。对 $\ell\le1$，固定 $w$ 后右点可用面积至多 $C\ell L$，对右点作 Cauchy 再交换积分，右点总面积至多 $CL$，合得 $C L\sqrt\ell$。故得到 (4)。在 $|w_2|$ 超过固定大常数时改按首项的无角估计，以下只需有界位置。其余区域的 $J_g$ 在 $ds\,d\pi$ 二次范数中至多 $C\sqrt{RL}$，见下节。于是 (4) 对相对误差的贡献至多
  $$
       C_\kappa R^{\beta+1}\sqrt L\,
                      H^{3-\beta-\kappa} B^{-3/2+\kappa}
         \lesssim R^{\,2\beta-1+\nu/2-3\sigma/2+O(\delta+\kappa)}.
                                                                    \tag{5}
  $$
  由 $\sigma$ 的严格余量先取 $\nu$，再取 $\delta,\kappa>0$ 充分小，即得 $o(1)$。
* 在 $|w_2|<B$，用全域鞅上盖和下一节的联合截断。

## 两次非驻相

写 $\mathcal B_R=\{j/R\in S,\ |\lambda|\le cR^\sigma\}$。在固定有界的 $w_1\in J'$ 区，分别只限 $j$ 或另限 $|w_2|<B$，有
$$
 \begin{aligned}
   \|\mathbf1_{\{w_1\in J',\ |w_2|\le C_0\}}J_{g_{\theta,s}}\|_{L^2(ds\,d\pi)}
                    &\lesssim\sqrt{RL},\\
   \|\mathbf1_{\{w_1\in J',\ |w_2|<B\}}J_{g_{\theta,s}}\|_{L^2(ds\,d\pi)}
                    &\lesssim R\sqrt{L\mu(\mathcal B_R)}+O_N(R^{-N}) .
 \end{aligned}                                                       \tag{6}
$$
两份乘子反演时都可先限
$|p_1|\le 2R^{2\delta},\ |p_2-R|\le 2R^{1-\nu/2}$，用等于一的内半窗。按联合谱稿 (5) 的变换，上盖为
$$
      \int|\widehat g_{\theta,s}(p)|^2ds
       \lesssim_N\frac{R L^2}{1+R\sin\theta}
        \left(1+\frac{|p_1|}{1+R\sin\theta}+L|p_2-R|\right)^{-N}.
$$
乘 $x_1$ 同阶。故在全平面撤掉截断外只有任意逆幂。

按固定角带稿 (5)，对 $j/R\notin S$ 固定 $|p|$ 并对 $p_1$ 分部。相位导数仍为
$w_1-x_1-p_1(w_2-x_2)/p_2-j/p_2$，绝对值至少 $c'(1+|j|/R)$。每次分部至少支付一个 $R^{-2\delta}$ 的小因子，因为振幅的较窄截止为 $R^{2\delta}$，$p_2$ 截断沿圆弧变化更慢。保留的频带在 $\mu$ 下总质量为 $O(1/R)$，用角带首项稿 (2)。Plancherel 上盖平方为 $C R^2 L$ 乘该质量，得第一式。

再在 $j/R\in S,\ |\lambda|>cR^\sigma$ 中固定 $p_1$ 对 $p_2$ 分部。相位为
$p\cdot(w-x)-j\arctan(p_1/p_2)+\lambda\log|p|$，导数绝对值至少 $c'|\lambda|/R$。确实 $|w_2-x_2|\le B+O(L)$，角项贡献 $O(R^{-1+2\delta})$，均可按所选常数吸收。导数的各阶导数相对上盖为 $C_j R^{-j}$（这里的下标只计导数阶）。将原窗的空间积分留在外面，标量振幅每阶只付 $R^{-1+\nu/2}$，故每次至少省 $R^{-\sigma+\nu/2}$。所有剩余积分只有多项式体积，$\mu$ 总量有限。用 Plancherel 处理保留项得第二式。

## 合并

在 $L^2(E,d\pi)$ 中用 (3) 及 Fatou，去掉 (5) 等小量后有
$$
       c' L R^{-2}
         \le C H\sqrt L R^{2\beta-5/2}\,R\sqrt{L\mu(\mathcal B_R)} .
$$
从而 $\mu(\mathcal B_R)\gtrsim R^{1-4\beta-2\delta}$。可预先使 $2\delta<\eta$，证 (1)。这里没有获得 $|\lambda|$ 有界的下盖。

[start]: ../../20261211-tangent-uniqueness/field/wedge/aperture.md
[one]: ../../20261211-tangent-uniqueness/field/wedge/transverse.md
[band]: ../../20261211-tangent-uniqueness/field/wedge/band.md
[mellin]: ../../20261211-tangent-uniqueness/field/wedge/mellin.md
[shell]: ../../20261211-tangent-uniqueness/field/wedge/shell.md
[escape]: ../../20261211-tangent-uniqueness/field/wedge/escape.md
[cut]: ../../20261211-ising-c4-05/globe/frequency.md
