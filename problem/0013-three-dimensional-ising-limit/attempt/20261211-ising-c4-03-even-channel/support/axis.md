# 单一时间轴等号的严格性

ising-03，Lacia。版本 1，2026-12-12 UTC。采用本端[外函数稿 (1)](outer.md)、[整锥稿 (2)](cone.md)及其候选输入。另需正能量标量的 Lorentz 质量面表示和保持未来锥的真空实现，见 t16w [质量分解 (1)](../../20261211-conformal-locality/light/scalar.md)及 02 [时间轴图](../../20261211-ising-c4-02-entropy/axis.md)。本页只取一枚实际切线 $X$。$R_0$ 由外函数 $O$ 校正，未预设二点为纯幂。

## 结论

固定任意 $r>0,\ 0<\theta<\pi/2$。若

$$
                 M_X(\theta,r)=N_X(\theta,r),                        \tag{1}
$$

则 **$X$ 的整场具有尺度律**。这里右边是时间轴实图的精确分数矩，只用 $S(E)=2\pi\rho_X([0,E])$ 计算。无需该数与某个预设的纯幂吻合，也无需预先要求所有 $r$ 的等号。更一般地，对某枚 $\psi_r$，若

$$
 \langle\psi_r,f_\lambda(R_X)\psi_r\rangle
     =\langle\psi_r,f_\lambda(R_0)\psi_r\rangle
$$

在具有正实内聚点的一列互异 $\lambda>0$ 上成立，即得同一结论。这里 $f_\lambda(u)=u/(1+(\lambda-1)u)$。

## 循环性

沿用 $\mathcal L$ 表时间轴虚时点波的闭复张成。预解差为正，因此标量等号使差算子消灭 $\psi_r$，先对给定参数，再按解析唯一性对所有 $\lambda>0$。分数矩等号也给此结论，见[外函数稿末节](outer.md#分数次幂)。在 $\lambda=1$ 处作各阶导数即有 $R_X^n\psi_r=R_0^n\psi_r$，$n\ge0$。

$U\psi_r(E)=O(E)e^{-rE}$ 在 $D_0$ 的谱上几乎处处非零。确实其 Fourier 表示为对数能量 $x=\log E$ 上的 $e^{x/2}O(e^x)e^{-r e^x}$，该函数在两端指数衰减，故 Fourier 变换在实轴的开带全纯，且不恒为零。$D_0$ 在此表示中是简单谱，$R_0$ 是它的一一有界函数。连续函数在单向量有限谱测度下二次稠密，多项式又一致逼近连续函数，故 $\{R_0^n\psi_r\}$ 的闭张成就是 $\mathcal L$。从而 $R_X$ 约化 $\mathcal L$，且在其上等于 $R_0$。

## 推进的时间轴压缩

取任意非零快度的定向 Lorentz 推进 $V$，$c=\cosh a,\ s=|\sinh a|$。它保持未来锥与真空，因而与 $R_X$ 对易。以 $I:\mathcal L\to\mathcal H$ 记等距包含，令 $T=I^* V I$。由上一节 $T$ 与 $R_0|_{\mathcal L}$ 对易，故 $U T U^{-1}$ 与全部普通伸缩 $v(E)\mapsto e^{t/2}v(e^t E)$ 对易。

先在带权坐标 $L^2(S(E)dE)$ 读 $T$。给定能量 $E$，质量 $m$ 的条件分布为 $\mathbf1_{m\le E}d\rho_X(m)/\rho_X([0,E])$，空间极角独立且均匀。这是因为质量面基本测度为 $d^2\mathbf p/E=dE\,d\varphi$。推进把能量送到

$$
                     E z,\qquad z=c+s\sqrt{1-m^2/E^2}\cos\varphi .
$$

逆向选取也给同一核。除去至多可数个质量原子所在的能量，条件分布给 $m=E$ 零质量，故 $z$ 在 $(c-s,c+s)$ 的密度为

$$
   k_E(z)=\frac1{\rho_X([0,E])}
      \int_{m<E}\!
       \frac{\mathbf1_{\{|z-c|<s\sqrt{1-m^2/E^2}\}}}
            {\pi\sqrt{s^2(1-m^2/E^2)-(z-c)^2}}\,d\rho_X(m).          \tag{2}
$$

被积式在指示范围外按零读。该概率密度关于 $c$ 对称，且在整个开区间内几乎处处有限严格正。有限由总质量，严格正由[质量累计量 (2)](outer.md#质量累计量)在任意小正质量处非零。于是

$$
    (U T U^{-1} f)(E)=\int_{c-s}^{c+s}
                      \frac{O(E)}{O(Ez)} k_E(z) f(Ez)\,dz .
$$

相对于 $dz$ 的复核在每个 $E$ 上一次范数一致有界，因 $z$ 在固定正紧段且 $|O|^2=S$。与全部伸缩对易使该核几乎处处与 $E$ 无关。具体先对可数有理对数伸缩及可数稠密紧支测试取共同满测集，从算子等式得 $E$、$e^t E$ 两份核相同。再按 $z$ 用 Fubini，对数能量的有理平移不变可测函数几乎处处为常数。可先对核取有界一一变换再用卷积证明。

比较 $z=c+y,c-y$ 的核绝对值之比，(2) 的相同因子消去，得

$$
       \frac{S(E(c+y))}{S(E(c-y))}
                               \quad\text{几乎处处不依赖 }E
                    \qquad\text{对几乎处处 }0<y<s .               \tag{3}
$$

因此 $l(x)=\log S(e^x)$ 的平移差 $l(x+t)-l(x)$ 对几乎所有 $t\in(0,\log((c+s)/(c-s)))$ 是常数。取分布导数，$l'$ 对这些平移不变，由分布中的平移连续性和群律知所有平移不变，故 $l$ 仿射。这样 $G_X(r)=r^{-2d}$，由严格滑动幂知 $\alpha\le d\le\beta$。在此纯幂情形外函数图与 02 标准比较图相同，因为均由时间轴测试对闭包得到。第一节的整份约化性再按 02 轴稿的真空分离、从真空向量到磁场算子的候选论证，给整场以 $d$ 伸缩协变。

## 只用二点的定量下盖

对任意切线，保留上述 $T$，写 $u=\psi_r\in\mathcal L$，$p_\lambda=f_\lambda(R_0)|_{\mathcal L}$。对互异正实 $\lambda,\eta$ 定义

$$
 d_{\lambda,\eta}=
       \langle p_\lambda u,T p_\eta u\rangle
                -\langle u,T p_\lambda p_\eta u\rangle .
$$

这些量全由二点和外函数计算。任取两个非退化不交正紧区间 $A,B$，有

$$
 \boxed{\displaystyle
       \int_A\!\int_B |d_{\lambda,\eta}|^2\,d\eta\,d\lambda
         \le C_{A,B,\theta}\|u\|^2
                          (N_X(\theta,r)-M_X(\theta,r)).}           \tag{4}
$$

若该切线二点不是纯幂，左边对任意这样的 $A,B$ 都严格正。

为证上盖，置 $q_\lambda=f_\lambda(R_X)$，$e_\lambda=\langle u,(q_\lambda-f_\lambda(R_0))u\rangle\ge0$，将 $u$ 认作全空间向量。由差非负且至多 $\lambda^{-1}$，

$$
          \|(q_\lambda-p_\lambda)u\|
                          \le\lambda^{-1/2}\sqrt{e_\lambda}.
$$

把 $d_{\lambda,\eta}$ 中的 $T$ 写回 $V$，将每个 $p$ 换成 $q$ 后差为零，因全空间 $q$ 与 $V$ 对易。第一项分别换两槽。第二项先用 $p_\lambda p_\eta=(p_\lambda-p_\eta)/(\eta-\lambda)$ 及 $q$ 的同式。因此 $|d_{\lambda,\eta}|\le C_{A,B}\|u\|(\sqrt{e_\lambda}+\sqrt{e_\eta})$。按[外函数稿末节](outer.md#分数次幂)，两份分数矩之差是 $e_\lambda$ 以 $\lambda^{\theta/\pi}\sin\theta/\pi$ 为权的积分，得 (4)。

若左边为零，按解析唯一性 $d_{\lambda,\eta}=0$ 对所有正参数成立。固定 $\lambda$，$p_\eta u$ 的张成稠密，由 $\eta=1$ 处各阶导及 $R_0$ 无零点本征值可知。因此 $T^*p_\lambda u=p_\lambda T^*u$。再对 $\lambda$ 在一处取各阶导数，$T^*$ 在 $u$ 的所有多项式向量上与 $R_0$ 对易。循环性给全空间对易，(2)–(3) 强制二点为纯幂。这里的定量下盖只探测二点，未断言二点纯幂而高阶不协变的切线也令左边严格正。
