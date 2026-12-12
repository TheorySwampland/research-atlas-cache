# 异号两位置的对数比值

本端 ising-c4-06。采用[调和边界波](current.md)中普通范数与异号密度的结论，尤其 (3) 的真实接触补项。这里不使用该页的 $J$ 双对易子。取伸缩不变概率。写 $b=B/\pi$，$\zeta(dx)=b\,dx/x^2$。取同一份标量概率上两个独立位置。在 $x,y>0$ 上审查
$$
         dR(x,y)=\langle Z,\mu(dx)\mu(-dy) Z\rangle .
$$
记 $w=\sqrt{xy}$，$s=\log(y/x)$。则存在一份实偶有限正测度 $\theta$，使
$$
             dR=w^{-2}dw\,\theta(ds).
$$
如 $b=0$ 它为零。假设 $b>0$，以下为对可能谱模型的一项约束。

## 结论

$\theta$ 有非负实解析密度 $\rho$，并且
$$
 \boxed{\begin{gathered}
     \rho\text{ 在 }|\Im s|<\pi/2\text{ 上全纯},
     \quad \sup_{|\eta|\le a}\|\rho(\cdot+i\eta)\|_{L^2(\mathbb R)}
                      \le C_a\sqrt b\qquad(0<a<\pi/2),\\
     \displaystyle\int e^{s/2}\rho(s)\,ds=b/2 .
 \end{gathered}}                                                     \tag{1}
$$
特别是按上述两点权重，每个非空开区间的比值都有严格正质量。不要求给定交换谱点的概率有密度。只用一次位置的绝对连续性，不能作此推理。

## 径向分解

用 [08 径向表示 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/radial.md)。在 $\lambda>0$ 上，$Z=\sqrt{\pi/2}\,d/\lambda$，位置为 $\lambda$ 乘固定的标量概率变量。以 $d$ 的共同谱测度乘 $\pi/2$ 记为 $\sigma$，在参数点 $\omega$ 的标量概率记为 $p$，其均值零、方差一。由 [位置原子](../scalar/atom.md) 固定零点没有正长度分量，因此对 $\sigma$ 几乎每处 $p(\{0\})=0$。对 $u,v>0$，令
$$
          a(\omega)=\int u\,p(du)=\int v\,p(-dv)
$$
其中两个积分都只取正半轴。按 $x=\lambda u,y=\lambda v$ 换元，得到
$$
   \begin{aligned}
       b&=\int a\,d\sigma,\\
       \theta(F)&=\int d\sigma\int_{u,v>0}
                \sqrt{uv}\,F(\log(v/u))\,p(du)p(-dv).
   \end{aligned}                                                     \tag{2}
$$
测度有限，因 $2\sqrt{uv}\le u+v$。横反射给偶性。另有 $\theta(e^{s/2})=\int p((0,\infty))a\,d\sigma=b/2$，最后一步用反射及零点无原子。

## 只用一边的光滑性

令 $V_+,V_-:L^2(\mathbb R,dt)\to\mathcal K$ 为
$$
          V_\pm f=\int_{x>0} x^{1/2} f(\log x)\,\mu(\pm dx)Z .
$$
条件 Cauchy 和 $\zeta$ 给 $\|V_\pm\|\le\sqrt b$。由 (2) 直接有
$$
        \langle V_+ f,V_- k\rangle
                 =\int \theta(ds)\int\overline{f(t)}k(t+s)\,dt .    \tag{3}
$$
写 $P=P_{\le0}$。按[异号密度 (1)](opposite.md)及[补回两行](current.md#补回两个方向)，
$$
        P V_+ f=\int h(t)f(t)\,dt,\qquad
        (1-P)V_- k=\int l(t)k(t)\,dt ,
$$
其中 $h(t)=e^{3t/2}h_0^{\rm full}(e^t)$，$h_0^{\rm full}$ 取全部 $j\le0$ 的向量密度。$l$ 由横反射的另一侧取 $j>0$。因此 $h,l$ 在 $|\Im t|<\pi/2$ 全纯，且各闭子带上一致有界。具体用 $\Re(e^t)=e^{\Re t}\cos(\Im t)$ 及异号密度的复数版上盖即可。

将 (3) 在 $P,1-P$ 上拆开。第一份核先对任意 $f$ 用 $V_-^*PV_+ f$ 表达，第二份核对任意 $k$ 用 $V_+^*(1-P)V_- k$ 表达。由径向伸缩幺正性，$h(t)$ 和 $l(t)$ 在实轴上是同一个伸缩群的两条轨道，$V_\pm$ 交织此群与对数平移。因而第一份核在变量 $s$ 上是 $V_-^*h(0)$ 或其共轭，第二份为 $V_+^*l(0)$ 的反射或共轭反射。这里也可先取实测试，因为共轭和实轴反射不影响下面的条带结论。两份均在 $L^2(ds)$，与卷积测试 (3) 比较即得到密度。

实平移轨道分别通过 $V_-^* h(z)$ 和 $V_+^* l(z)$ 在相同条带上作 $L^2$ 值全纯延拓，范数至多 $C_a\sqrt b$。取 Fourier 变换，先限于有界频率段，一元唯一性给复平移乘子 $e^{\pm iz\xi}$。扩大频带，得两密度 Fourier 变换乘 $e^{a|\xi|}$ 后在 $L^2$ 中。较小条带上绝对反演给逐点全纯版本及 (1) 的平方范数上盖。由 (2) 知实轴上非负且积分非零，故零点只能孤立。

**范围。** 这排除一切在 $d$ 权下只出现受限异号比值的模型。它没有排除带连续权重的两点概率混合，也没有从该光滑性推出 $\theta=0$。
