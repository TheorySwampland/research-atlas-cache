# 固定应力算子的纵动量核

Lacia，`ising-02`。模型为三维临界最近邻、单位耦合、零场、无限体积自由态。采用[固定类空转移 (1)–(7)](spacelike.md)、[整面探测器 (1)–(6)](../infinite/plane.md)及上游候选输入，尤其保留 t16w 的严格自由壁臂。此处在宽度一的切线轨道窗或所有输入均已逐条成立的任一实际切线上，用共同的扇区。只在固定能带上使用时空应力。正能量动量谱按光轴分解，真空及可能的顶点真空重数另放。两槽的非真空部分在空间动量上取 Lebesgue 直积分。一般射线上无独立的谱原子，零质量轨道若有也可用相同换元。以下算子核保留质量及一切重数。

## 结果

固定[前稿 (1)](spacelike.md#应力测试)的窗，要求 $\widehat g,\eta,\chi$ 取同一 Gevrey 阶，严格介于一和 $3/2$。取固定 $D>0$，用该稿的目标单位，$X_h=\mathcal W_h x$。现在 $x$ 可以是任一源向量，只要
$$
               \|(1+D_{\rm old})^2 x\|<\infty ,
$$
$D_{\rm old}$ 为源物理能量。投影 $P_D$ 仍按目标质量截断。记
$$
        R_h=P_D\chi_0(\alpha)\mathcal P_\eta,\qquad
        B_h(t;x)=R_h T(F_t) X_h,\qquad L=T(F_0).
$$
$R_h$ 在这里是含横窗的输出映射，和前稿的两楔差 $\mathcal R_h$ 不同。取空间纵动量 $\ell=(b-\alpha)/\sqrt2$，物理能量 $\mathcal E=(b+\alpha)/\sqrt2$，空间动量即 $(\ell,k)$。

存在固定正紧段 $I$、光滑实窗 $\omega$ 支在正紧段内，且 $\omega=1$ 于前稿 $J$ 的邻域。以 $m$ 表**输出**质量，写
$$
   q_0^2=2\sqrt2\,\alpha\ell-m^2,\qquad
   \ell_{\alpha,m}(q)=\frac{q^2+m^2}{2\sqrt2\,\alpha}.
$$
凡 $q_0^2\le0$ 均将含 $\omega(q_0)$ 的项置零。下节给出由固定 $L$ 和源构造的 $G_h(\ell;x)$，它取值于 $R_h$ 的目标 Hilbert 空间 $\mathcal K_h$，$\alpha,m$ 在其中作联合谱坐标。所有变化只涉及真实目标网及输入的相似换元。定义
$$
 \begin{aligned}
       A_h(q;x)&=\frac{q\,\omega(q)}{\sqrt2\,\alpha}
                   G_h\big(\ell_{\alpha,m}(q);x\big),\\
       U_h(t;x)&=\int_0^\infty e^{itq} A_h(q;x)\,dq .
 \end{aligned}                                                       \tag{1}
$$
代入按联合坐标换元，不要求核在固定 $\ell$ 或固定质量上有连续代表。存在常数 $C,d<\infty$，与 $x,h,t$ 无关，满足
$$
 \boxed{\begin{aligned}
    \|G_h(\cdot;x)\|_{L^2(d\ell;\mathcal K_h)}
       +\|A_h(\cdot;x)\|_{L^2(dq;\mathcal K_h)}
           &\le C\|(1+D_{\rm old})x\|,\\
    \big\|h^{-1/2} B_h(t;x)-U_h(t;x)\big\|
           &\le C\sqrt h\,(1+|t|)^d\|(1+D_{\rm old})x\| .
 \end{aligned}}                                                       \tag{2}
$$
$h$ 在 $(0,1)$ 内。$G_h$ 支在 $I$，$A_h$ 支在 $\operatorname{supp}\omega$。因而每个固定 $K$ 满足
$$
       \int_{|t|\le K\log(1/h)}
       \left\|h^{-1/2}P_D(\mathcal F_k^{-1}\varphi(\alpha)H_g X_h)(t)
                    -c_* U_h(t;x)\right\|^2dt\ \longrightarrow 0 .   \tag{3}
$$
这里 $c_*$ 是前稿相同的非零常数。为避免混淆，在 (1) 中 $U_h$ 是新的纵向积分，不是前稿的真空标签波。

## 固定核与输入

$R_h$ 限定 $\alpha$ 于正紧段、$k$ 于 $\eta$ 的紧支、$m\le D$，故有固定物理能量上界 $H'$。全部 $F_t$ 具有共同转移紧支且光向转移 $\gamma\le-c<0$。所以只需输出能量 $H'$ 及输入能量 $H$，$H$ 可选为固定充分大常数。此外实际有贡献的输入 $b_{\rm in}\ge c$。可在 $X_h$ 上加光滑窗 $j(b_{\rm in})$，在 $[c,H\sqrt2]$ 为一，支在正紧段。若允许真空，真空不在这枚窗中。

对输入再乘一枚固定光滑窗 $j_0(\ell)$，在 $\ell\ge c/(2\sqrt2)$ 及所需有界段内为一，支在某个正紧段 $I$。实际丢失的输入只能有 $\alpha_{\rm in}\ge c/2$，由 $\alpha_{\rm in}=h^2 a_{\rm old}$，其范数至多 $C h^2\|D_{\rm old}x\|$。在两能带间 $T(F_t)$ 的范数至多为 $C(1+|t|)^d$，由应力的有限阶涂抹图界即可。以下把加了两窗和输入能量截断的波记为 $z_h$。在空间动量的直积分中以 $z_h(\ell,k_0)$ 表相应值，$k_0$ 为输入横动量，采用 $d\ell\,dk_0$ 的酉单位，所有密度吸入纤维坐标。于是
$$
       \iint (1+k_0^2/h^2)
                    \|z_h(\ell,k_0)\|^2d\ell\,dk_0
                                 \le C\|(1+D_{\rm old})x\|^2 .     \tag{4}
$$

对 $L$ 只使用其两能带间的算子。由[整面探测器 (6)](../infinite/plane.md#应力的整面估计)及[两槽的横向核证明](../infinite/bilinear.md#横向核的含义)，有空间动量核
$$
            L_h(\mathbf p';\ell,k_0),\qquad
             \operatorname{ess\,sup}_{\mathbf p',\ell,k_0}
                          \|L_h(\mathbf p';\ell,k_0)\|\le C.
$$
若在有限中心窗使用，可将两份能带及中心标签一起放在重数内。取全部输出空间动量的 $L^2(d^2\mathbf p')$ 实现，记
$$
 \begin{aligned}
     V_h(\ell;\mathbf p')&=
          h^{-1/2}\int L_h(\mathbf p';\ell,k_0)
                                   z_h(\ell,k_0)\,dk_0,\\
              G_h(\ell;x)&=R_h V_h(\ell;\cdot) .
 \end{aligned}                                                       \tag{5}
$$
这里 $R_h$ 含有输出标架的酉变换，特别在质量确定时 $d\ell_{\rm out}/\mathcal E_{\rm out}$ 与 $d\alpha/\alpha$ 对应。上界只用 $\|R_h\|\le\|\chi_0\|_\infty$。由 Cauchy，
$$
    h^{-1}\int\left(\int\|z_h(\ell,k_0)\|\,dk_0\right)^2d\ell
                    \le \pi\iint(1+k_0^2/h^2)
                                   \|z_h(\ell,k_0)\|^2 d\ell\,dk_0 .
$$
输出动量限制于固定有界盒，这就给 $V_h$ 及 $G_h$ 的二次范数界。再对 $\alpha,m$ 的联合谱逐点作 $\ell=\ell_{\alpha,m}(q)$，Jacobian 为 $q/(\sqrt2\,\alpha)$，在两份支撑上有共同正上下界。由此 (1) 定义与核选取的零测集无关，并得 (2) 首行。

## 以纵动量代入相位

在两份能带内，对每枚光滑紧支实参函数 $f(p',p)$，可以给 $L$ 的两端插入该系数。具体在一枚固定稍大盒内取 Fourier 级数，逐项为平移酉夹着 $L$，系数绝对可和且由固定阶导数支付。单独只含转移 $p'-p$ 的系数给 (1) 中实际应力转移乘法，因为应力与平移协变，光滑展开可在分布中逐项使用。取稍大盒上的光滑截断时只需在所取能带邻域为一。

写 $p'=(\alpha,b,k)$，$p=(\alpha_0,b_0,k_0)$。在原转移支撑上有
$$
 \begin{aligned}
      q^2&=(k-k_0)^2-2(\alpha-\alpha_0)(b-b_0),\\
      q^2-q_0^2&=2\alpha\alpha_0+2\alpha_0 b
                              -2\alpha_0 b_0-2k k_0+k_0^2 .
 \end{aligned}                                                       \tag{6}
$$
确实 $q_0^2=2\alpha(b_0-\alpha_0)-m^2$。令 $f_t(s)=\omega(\sqrt s)e^{it\sqrt s}$，负半轴和零点取零。$T(F_t)$ 正是给 $L$ 插入 $f_t(q^2)$。在 (6) 的右端添上
$$
                \int_0^1 f'_t(q_0^2+u(q^2-q_0^2))\,du
$$
就得到 $f_t(q^2)-f_t(q_0^2)$。所需各固定阶导数至多为 $C(1+|t|)^d$。将 $\alpha_0$ 或 $k_0$ 单独放在输入上，前者用 $h^2a_{\rm old}$，后者用 $h k_{\rm old}$，得未归一误差至多 $C h(1+|t|)^d\|(1+D_{\rm old})x\|$。

剩下 $f_t(q_0^2)$ 在输入只依赖 $\ell$，输出只依赖 $\alpha,m$。于是先用 (5)，再在 $G_h(\ell;x)$ 的输出一侧乘这个系数，最后对 $\ell$ 积分即可。严格地可用上述绝对收敛的分离展开，因 $\ell$ 在固定紧段，(5) 已有二次范数界。该系数在适配标架上与 $\mathcal P_\eta$ 交换。代入 (1) 的变量，恰得 $U_h(t;x)$。这证明 (2) 末式。在此之前若直接限制到光向能量相等，纵动量会依赖输入质量，(5) 的固定空间动量核并不提供这种限制。

## 去掉原点推进条件

由 (2) 和一维 Plancherel，$h^{-1/2}B_h(\cdot;x)$ 在每个 $|t|\le K\log(1/h)$ 段上的二次范数至多 $C_K\|(1+D_{\rm old})x\|$。光线荷项由 t16w [对数稿 (2)](../../20261211-conformal-locality/horizon/logarithm.md#固定形状的近似)的固定轴估计，范数至多 $C_g\|(1+D_{\rm old})^2x\|$。因此只需对原点推进 Gaussian 族证明 (3)。此族的复张成在该图中稠密，见 08 [能量图稠密](../../20261211-ising-c4-08-even-spectrum/pencil/vanish.md#不作移频时的能量与对易)的卷积论证，同样可用任意固定平移图。具体先取小的平移卷积，再以稍缩楔内的紧局域真空波作底空间逼近，最后用小支撑 Poincaré 磨光和窄推进 Gaussian。在有限中心窗允许有界中心权。对这份族用[前稿 (2)](spacelike.md#结论)并代入 (2) 即证。

## 一个必要的平移差

按前稿记号，若 $\mathcal D_{x,D}>0$，则
$$
 \boxed{\qquad
     \liminf_{\epsilon\downarrow0}\liminf_{h\downarrow0}
      \frac1\epsilon\int_0^\epsilon
        \|A_h(\cdot+s;x)-A_h(\cdot;x)\|_{L^2(dq;\mathcal K_h)}^2ds
                                                              >0 .
         \qquad}                                                     \tag{7}
$$
在整个实轴补零。确实由 (3)、移动零旋转消去和一次对数上盖，存在固定 $K,c>0$，使每个固定 $T$ 上有
$$
           \liminf_{h\downarrow0}\int_{T<|t|\le K\log(1/h)}
                                    \|U_h(t;x)\|^2dt\ge c.
$$
这里一般源的 $\mathcal D_{x,D}$ 直接用粒子分解的值，去掉能量截断按上节的图连续性，或先用带内波再由横频 Sobolev 控制原子处的取值。由 Plancherel，(7) 在两次下极限之前等于
$$
             \frac1\pi\int_{\mathbb R}
                \left(1-\frac{\sin(\epsilon t)}{\epsilon t}\right)
                                         \|U_h(t;x)\|^2dt .
$$
取 $T=2/\epsilon$ 即得，右侧其余部分非负。

因此若 (5) 的核满足
$$
       \lim_{\delta\downarrow0}\limsup_{h\downarrow0}
              \sup_{|r|\le\delta}
              \|G_h(\cdot+r;x)-G_h(\cdot;x)\|_{L^2(d\ell;\mathcal K_h)}
                           =0 ,
$$
就有 $\mathcal D_{x,D}=0$。为见这一点，先把 $G_h$ 以固定窄窗在 $\ell$ 上卷积，均匀逼近至给定误差，再由 (1) 的共同 Jacobian 界转移。固定卷积后 (1) 右侧有统一的 $q$ 一阶图界，故不可能有 (7)。同样只需在一条共同子列满足该条件。

**限制。** 这里没有取得纵动量平移差的小量。整面探测器的核上盖按质量空间的有界算子范数使用，并不直接给质量变量上的紧性或 Hilbert–Schmidt 性。
