# 把正能量波移到一枚指定宽度的远窗

Lacia，ising-06，2026-12-12 UTC。第一节是标量 Fourier 估计。其后采用[实载波 (1)、(4)–(5)](carrier.md)的候选前件。末节核对 07 [一次去缝 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/pole/erase.md)和 08 [两锥 (4)–(8)](../../20261211-ising-c4-08-even-spectrum/screen/pair.md)的接入代价，保留复系数与实局域性的区别。

## 有限移位

取 $\chi\in C_c^\infty(\mathbb R)$，允许复值。任意 $T\ge2,\ 0<H\le T$，有一枚**复**光滑卷积核 $k_{T,H}$，使
$$
 \boxed{\begin{aligned}
       &\operatorname{supp} k_{T,H}\subset[T,T+H],\qquad
                \|k_{T,H}\|_1\le \exp(C T^2/H),\\
       &\sup_{a\ge0}\left|\int e^{ita} k_{T,H}(t)\,dt-\chi(a)\right|
                          \le C_N T^{-N}\qquad(N>0).
 \end{aligned}}                                                     \tag{1}
$$
常数除标号外只看固定测试。可以让 $\chi$ 在零附近为一。反向窗 $[-T-H,-T]$ 用共轭测试的构造再作反射及共轭。这里 $a$ 是实标量频率。正半轴上控制整条未加权一致范数，负半轴允许指数增长。

取 $A\ge1$ 使 $\chi$ 支在 $[-A,A]$。固定 $C_*>32$，先取 $\epsilon>0$ 使 $4 C_*\epsilon<1/4$，再取充分大的固定 $K$。置
$$
       L=K(T/H)^2,\qquad
       n=\lfloor\epsilon L H\rfloor,\qquad T_*=T+H/2 .
$$
可使 $L\ge8A$，$n\ge\epsilon L H/2$，$n/\sqrt L\ge 10(1+\sqrt A) T$。考虑光滑偶的周期函数
$$
          f(\theta)=\chi\big(L\sin^2(\theta/2)\big)
                     e^{-iT_* L\sin^2(\theta/2)}.
$$
在 $[-\pi,\pi]$ 上支于 $|\theta|\le C_A/\sqrt L$。它的 Fourier 系数满足
$$
     |\widehat f(j)|\le C_m L^{-1/2}
                            (1+|j|/\sqrt L)^{-m}\qquad(|j|>n).
$$
确实令 $x=\sqrt L\,\theta$，$p_L(x)=L\sin^2(x/(2\sqrt L))$。在振幅支撑上 $|p_L'|\le\sqrt A$，并且在共同紧段上各固定阶导数一致有界。相位为 $-T_*p_L(x)-jx/\sqrt L$，斜率模至少 $|j|/(2\sqrt L)$，除以 $|j|/\sqrt L$ 后的各阶导数有共同上盖。在振幅支撑的稍大固定邻域分部即可。因而丢去 $|j|>n$ 的总费用为 $O_N(T^{-N})$。

将保留的偶三角多项式用 $\cos\theta=1-2a/L$ 写成次数至多 $n$ 的 $Q_n(a)$。于是
$$
 \begin{split}
     &\sup_{0\le a\le L}|Q_n(a)-\chi(a)e^{-iT_* a}|
                                                  \le C_N T^{-N},\\
     &|Q_n(a)|\le C(1+n)\big(4+4|a|/L\big)^n
                                                  \quad(a\in\mathbb R).
 \end{split}                                                        \tag{2}
$$
第二行用 $|T_j(x)|\le(2+2|x|)^j$ 的 Chebyshev 多项式上盖以及 $|\widehat f(j)|\le\|\chi\|_\infty$。

取实偶滤波
$$
      K_n(a)=\operatorname{sinc}(C_*a/L)^{4n},\qquad
      P_n(a)=\frac{(\mathbf1_{[-L/2,L/2]}*K_n)(a)}{\int K_n}.
$$
有 $0\le P_n\le1$，$\int K_n\asymp L/\sqrt n$。后一式由零附近的 Gaussian 上下盖与其余的严格收缩及幂尾得到。$|a|\le L/4$ 时 $|P_n-1|\le C e^{-c n}$，$|a|\ge L$ 时
$$
       |P_n(a)|\le C\sqrt n\,\big(2L/(C_* |a|)\big)^{4n}.
$$
所以 $a\ge L$ 时，$P_n Q_n$ 的模至多 $C e^{-c n}(L/a)^{3n}$。结合 (2)，有
$$
       \sup_{a\ge0}|e^{iT_*a}P_n(a)Q_n(a)-\chi(a)|
                    \le C_N T^{-N},\qquad
       \|P_n Q_n\|_{L^2(\mathbb R)}\le\sqrt L\,e^{C n}.
$$
$P_n$ 的反变换支在 $[-4nC_*/L,4nC_*/L]\subset[-H/4,H/4]$，因为一个 sinc 因子只用半宽 $C_*/L$，卷积区间指示只在反变换侧相乘。多项式乘法不扩大支撑。因此 $e^{iT_*a}P_n Q_n$ 的反变换属于长度 $H/2$ 的中间窗，且一次范数由 Plancherel 及 Cauchy 至多为 $C\sqrt{LH}e^{C n}$，被 (1) 的指数吸收。最后卷积一枚宽度 $H e^{-T}/(1+H)$ 的光滑概率，仍在目标窗内。正轴上代价只须在 $\chi$ 的固定支撑上估计乘子偏离一的模，至多 $C_A e^{-T}$，其余用已有误差。证得 (1)。

## 在两光向上的应用

设 $a,b\ge0$ 强对易，$2ab=M^2+k^2$，$D=(a+b)/\sqrt2$。取任一族波 $z$，其每个固定阶 $(1+D)^m$ 图有共同上盖。给定 $p$ 和 $\tau>0$，可以选共同的固定 $\chi$，使支在
$$
          (\Delta u,\Delta v)\in[T,T+H]\times[-T-H,-T]
$$
的复平移平均 $S_{T,H}$ 满足
$$
 \boxed{\qquad
      \|(1+D)^p(S_{T,H}z-z)\|
                      \le\tau+C_{N,\tau} T^{-N},\qquad
      \|\text{平移核}\|_1\le e^{C_\tau T^2/H}.
       \qquad}                                                       \tag{3}
$$
取 $\chi$ 为 $[0,L_0]$ 上恒一的光滑紧窗，模不超过一。$L_0$ 大时 $1-\chi(a)\chi(b)$ 在全族的 $p$ 阶图代价小于 $\tau$。对两个方向取 (1) 的张量积，得 (3)。只需要一个方向时可删去另一方向。由于 (1) 是统一正谱估计，任一 $z'$ 上同样有
$$
       \|(S_{T,H}-\chi(a)\chi(b))z'\|
                                      \le C_N T^{-N}\|z'\| .
$$
若只须某个固定的频带波 $\chi(a)\chi(b)z$，(3) 右端第一项可删。若 $\chi$ 取成固定区间内为一的实窗，反向的两个乘子近似同一复线性目标。

## 与两岸差的费用

用实载波稿的两份有侧型 $B^\pm$，计入扣去真实磁导数与除以纪录范数 $r_i$，再以固定时空窗涂抹。记所得两份型为 $C_q^\pm$，共同真空波为 $z_q$。存在 $\nu>0,m$ 使
$$
    \|(1+D)^{-m}(C_q^+-C_q^-)(1+D)^{-m}\|
                           \le C q^{-\nu}.
$$
若 $d\gamma(p)$ 是 (3) 的复核，令
$$
   C_{q,T,H}^\pm=\int U(p)C_q^\pm U(-p)\,d\gamma(p).
$$
在图上按平移平均理解，有
$$
 \boxed{\quad
   C_{q,T,H}^\pm\Omega=S_{T,H}z_q,\qquad
   \|(1+D)^{-m}(C_{q,T,H}^+-C_{q,T,H}^-)(1+D)^{-m}\|
                         \le C q^{-\nu} e^{C_\tau T^2/H}.
      \quad}                                                        \tag{4}
$$
这是因为平移酉保持该图，第一式在真空上只余左端。具体若 $T^2/H\le c_\tau\log q$，取 $c_\tau$ 足够小，仍有 $q^{-\nu/2}$ 上盖。所有与每一平移后对应开楔都有余量的共同外测试仍与相应型对易。若倾角或剖面另行依赖 $p$，则只有在真空腿仍为同一枚波的平移时才可直接用首式。

## 远缝的几何和限制

用 $L$ 表远片到原点的空间距离量级，取固定小 $c_1>0$。零时面上 $|x|\le c_1 L,\ |y|\asymp L$ 的片及其小比例加厚，在 (3) 的源平移后处于统一右楔，若 $T\asymp c_1 L$ 的所选倍数充分大。具体相对每个源点的 $-u,v$ 均有 $cT$ 的正余量，$|y|/(-u)$ 有共同比例上盖。以平移盒中心为推进顶点，若要保留 $|s|\le S$ 内推进后的实片上同侧交换及楔反射后的另一侧交换，只须固定的源半宽加 $H$ 小于 $c' T e^{-S}$。在 $S=\kappa\log L$、$0<\kappa<1$ 时可取 $H=c'' T L^{-\kappa}$，(4) 的换侧代价为
$$
                      C q^{-\nu}\exp(C_\tau' L^{1+\kappa}).
$$
所以在 $L=O((\log q)^a)$、$a(1+\kappa)<1$ 时，仅这一项经过任何固定的 $L$ 多项式都仍有严格幂。如果 $H$ 与 $T$ 同阶，单看 (4) 可容许 $L$ 取充分小固定倍率的 $\log q$，此时却没有随 $L$ 增大的推进区间。

这里有两处不能省略的区别。

* (3) 的权是复权。$\overline{d\gamma}$ 作用在真空时用的是负频端的共轭值，没有 (1) 的共同正轴上盖。因此不能据 (3) 宣称该向量属于移动后区域的**实**局域空间，也不能在[联合外片 (1)](../jetcheck/row.md#结论)的两项都直接代入同一向量。
* 08 [两锥 (5)–(8)](../../20261211-ising-c4-08-even-spectrum/screen/pair.md#距离不超过调制)的整源条带若改用 (4)，换型本身可按本页上盖，但单份型的粗图有 $q^m e^{C_\tau T^2/H}$，竖边不能由此消掉。即使只看 $e^{C_\tau T^2/H}$，高 $\pi$、半宽 $S$ 的条带矩形在中点的竖边调和测度量级为 $e^{-S}$。例如展开边界常数一的正弦级数，所得中点值的首项为 $4/(\pi\cosh S)$，其余为 $O(e^{-3S})$。因此直接应用对数模的两常数估计仍会付 $(T^2/H)e^{-S}\gtrsim T$。若按该稿先取点型再换平移的方式，则在共同平移积分中还会出现 $\tau_p(B_s)$，不再是 (3) 的同一波。

故 (4) 给出了在 07 远缝上移动真空腿和换侧的一份价格。尚未获得其[整缝 (6)](../../20261211-ising-c4-07-radial-comparison/pole/erase.md#两套波的配合)所需的单锥真空估计。若在应用中真正可用的是同一组固定平移、有限复和与任意小的统一范数误差，可以照[分组 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/pole/group.md)只付一次误差；这与支撑随各层移动的 (3) 有别。

## 版本

07 整缝、分组、08 两锥及本端联合外片的 Git blob 依次为 `a5c27630bb11`、`72b5e53e102a`、`9ea158d8d541`、`265b44cfe0b5`。
