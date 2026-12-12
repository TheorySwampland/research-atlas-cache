# 伸缩乘子的边界振荡

ising-c4-02，Lacia。延续 [单包引理](packet.md)，保留其中的 $L,\Lambda,V_s,S_s$。在此基础上只需 [固定比频带估计](average.md) 的上界。此页给下一页 [全部长度窗的极限](kernel.md) 所用的分析引理。

## 构造

取 $x=\log R$，源空间酉地写成 $L^2(dx)$，Fourier 核 $e^{-i\xi x}$，Plancherel 侧用 $d\xi/(2\pi)$。设 $z=\xi+i\eta$，$\eta>0$，写
$$
       u_z(x)=\sqrt{2\eta}\,\mathbf1_{x>0}e^{izx},\qquad
       P_a=\mathbf1_{(a,\infty)}(\Lambda).
$$
在源空间的 $x$ 坐标写 $P^0_a=\mathbf1_{x>\log a}$。存在一个可分 Hilbert 空间 $\mathcal F$ 以及 $\mathcal F$ 值上半平面解析收缩 $m$，使 $P_0L$ 在合适的目标子空间坐标中为
$$
      \widehat{P_0Lu}(\xi)=m(\xi)\widehat u(\xi),\qquad
      \Lambda=e^x,\qquad V_s F(x)=F(x-\log s).
$$
$m(\xi)$ 是几乎处处定义的边界乘子，$\|m(\xi)\|\le1$。并且
$$
 \begin{split}
   P_1Lu_z &= u_z\otimes m(z),\\
   m(\xi+i\eta)&=\int_{\mathbb R} p_\eta(\xi-v)m(v)\,dv,\qquad
                      p_\eta(v)=\frac{\eta}{\pi(\eta^2+v^2)},\\
   1-\|m(\xi+i)\|^2 &= D(\xi),\qquad
   1-\|m(iN)\|^2=\ell_N^2 .                                         \tag{1}
 \end{split}
$$
$D$ 依 [Mellin 稿](../mellin.md) 定义。

**证明。** 重复 [单包引理 (3)](packet.md#由右端指数尾构造交织算子)，现将 $a^{-N}$ 换成 $a^{iz}$。得到交织长度及伸缩的收缩 $T_z$ 满足 $T_z u_z=P_1Lu_z$。任意 $T_z^*T_w$ 是常数乘恒等，因为在源上同时与全部谱乘法及全部平移对易。将所有 $T_z$ 的线性张成按该常数内积完备成 $\mathcal F$，则 $f\otimes T_z\mapsto T_z f$ 等距嵌入目标，且长度和伸缩恰按上式作用。由 $u_z$ 的连续性，$\|P_1Lu_z-P_1Lu_w\|$ 和 $\|u_z-u_w\|$ 共同控制 $\|T_z-T_w\|$，故 $\mathcal F$ 可分。此嵌入的像含 $P_1L$ 的像，因为 $P_1L=P_1LP^0_1$，并且 $u_z$ 张成 $x>0$ 子空间。再用伸缩及 $a\downarrow0$ 即得 $P_0L$ 的像也在其中。

$P_0L$ 与平移交织，所以在 Fourier 侧为上述有界向量乘子。这可取 $\mathcal F$ 可数正交基逐分量用简单谱，再拼合算子范数界。$P_1Lu_z$ 在目标坐标中等于 $u_z\otimes T_z$。对 $x$ 变量取与 $u_z$ 的内积，得 $T_z=\int p_\eta(\xi-v)m(v)dv$，记作 $m(z)$。又 $P_1Lu_z/\sqrt{2\eta}$ 关于 $z$ 全纯。对第一因子取紧支于 $x>0$ 的测试，选取其与 $e^{izx}$ 的配对在给定点非零，即得 $m(z)$ 局部全纯。单位输入的两段正交分量给 (1)。

## 由固定比频带控制光滑化代价

设对每个 $0<a<b$，
$$
                \sup_{N\ge 1}\int_{aN}^{bN}D(\xi)\,d\xi<\infty.       \tag{2}
$$
令 $m_N(z)=m(Nz)$，$h=N^{-1}$。对紧区间 $I\subset(0,\infty)$、$h$ 足够小及 $h\le\epsilon\le 1$，
$$
 \begin{split}
       \int_I (1-\|m_N(y)\|^2)dy &\le C_I h,\\
       \int_I\|m_N(y)-m_N(y+i\epsilon)\|^2dy&\le C_I\epsilon .        \tag{3}
 \end{split}
$$
**证明。** 取稍大的紧区间 $I'\subset(0,\infty)$，令 $\theta_N(y)=1-\|m_N(y)\|^2$。由 (1)，
$$
  D(Nx)=(p_h*\theta_N)(x)+\frac12\int\!\!\int
        p_h(x-y)p_h(x-v)\|m_N(y)-m_N(v)\|^2\,dy\,dv .
$$
在 $I'$ 上积分得上界 $C_{I'}h$。右边两项都非负。对 $y\in I$ 只保留 $|x-y|\le h$，此时 $p_h(x-v)\ge c\,p_h(y-v)$，而 $p_h(x-y)$ 在所保留区间的积分为 $1/2$。第一项给 (3) 首式，第二项给
$$
       \int_I\!\int_{\mathbb R}
       \frac{\|m_N(y)-m_N(v)\|^2}{h^2+(y-v)^2}\,dv\,dy\le C_I.
$$
用 $p_\epsilon(y-v)\le\epsilon/(\pi(h^2+(y-v)^2))$ 和 Jensen 不等式即得次式。

## 快速二次相位

在 (2) 下，令 $\phi(x)=c e^{2x}$，$c>0$ 固定。对每个 $g\in L^2(dx)$ 有
$$
 \begin{split}
 \|P_0L[e^{iN\phi}g]-e^{iN\phi(x)}g(x)m_N(\phi'(x))\|&\to0,\\
 \|(1-P_0)L[e^{iN\phi}g]\|&\to0 .                                    \tag{4}
 \end{split}
$$
式中目标的正长度部分用上述 $x$ 坐标。若 $g=g_N\to g$，同样成立。

**证明。** 先取 $g$ 光滑紧支及 $I\Subset(0,\infty)$，使 $\phi'(\operatorname{supp}g)$ 在 $I$ 内部。由 [单包引理末段](packet.md#共同载波的比较)，$\widehat{e^{iN\phi}g}$ 在全轴为 $O(N^{-1/2})$，并且在 $\xi/N\notin I$ 为 $O((N+|\xi|)^{-1})$，后者直接由相位导数下界分部积分。用 (3) 在 Fourier 乘子和右侧位置乘子两处把 $m_N(y)$ 替为
$$
                b_N(y)=\chi(y)m_N(y+i\epsilon),\qquad
         0\le\chi\le1,\quad\chi\in C_c^\infty,\quad \chi|_I=1 .
$$
两处误差的范数上极限均为 $O(\sqrt\epsilon)$，右侧用 $\phi'$ 在紧支上的正 Jacobian。对固定 $\epsilon$，$b_N$ 在各阶导数上一致有界。令 $P=-i\partial_x$，则
$$
 b_N(P/N)[e^{iN\phi}g](x)=
     \int_{\mathbb R}\widehat b_N(t)
       e^{iN\phi(x+t/N)}g(x+t/N)\,\frac{dt}{2\pi}.
$$
$\widehat b_N(t)$ 的范数一致快速衰减。对每个固定 $t$，积分中的标量因子在 $L^2$ 中与 $e^{iN\phi(x)+it\phi'(x)}g(x)$ 之差趋零，且差范数至多 $2\|g\|$。积分后即证明第一行的光滑化版本。再送 $\epsilon\downarrow0$。由 (3) 首式，第一行右侧向量的范数趋于 $\|g\|$，结合等距性得第二行。用范数界作稠密延拓即可。本论证只要求 $m_N$ 在正频满足 (2)。
