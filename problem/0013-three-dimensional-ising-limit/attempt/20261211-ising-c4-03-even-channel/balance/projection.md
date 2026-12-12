# 质量图的一维投影

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用[积分波的能量 (2)–(3)](energy.md)、[实轴加强](real.md)、[旋转稿 (5)–(6)](rotation.md)和[共同频率 (4)](frequency.md)的前提。目的在于从一阶质量图取出普通二次空间中的两个标量坐标。可以处理平衡轨道总质量无穷的情形，不用二阶质量域。

## 结论

令 $\delta=\|c\|^{2}>0$，$U=U_{1}$。实轴采用实内积。沿用 $a(\lambda)=\langle c,F(\lambda)\rangle$ 和 $u(\lambda)=\langle c,U(\lambda)\rangle$，置
$$
 \begin{gathered}
     b(\lambda)=\lambda\int_{\lambda}^{\infty}\frac{a(t)}{t^{2}}dt,\qquad
     r(\lambda)=\left(1-\frac{\lambda^{2}}2\right)b(\lambda)
                                                -\frac{\lambda}2 a'(\lambda).
 \end{gathered}
$$
则 $u,r$ 在普通 $L^{2}(d\lambda)$ 中，满足
$$
   \boxed{\begin{gathered}
       b(0)=\delta,\qquad \int b=B,\qquad
       a=b-\lambda b',\qquad r=b+\tfrac{\lambda^{2}}2(b''-b),\\
       u=r'+\frac{\delta+2b-3r}{\lambda},\\
       \|u\|^{2}\le\delta(2B-V),\qquad
       \|r\|^{2}\le\delta V .
   \end{gathered}}                                                  \tag{1}
$$
记 $C_{j}^{e}=(C_{+,j}+C_{-,j})/2$ 为[速度稿](speed.md)的偶部。对数坐标中定义 $P_{s}v(\lambda)=e^{s/2}v(e^{s}\lambda)$，则
$$
 \boxed{\qquad
     C_{0}^{e}(s)\succeq\delta^{-1}\langle P_{s}u,u\rangle,\qquad
     C_{1}^{e}(s)\succeq\delta^{-1}\langle P_{s}r,r\rangle .
  \qquad}                                                          \tag{2}
$$
$\succeq$ 表示差核正半定。把两个左侧补上各自的奇部后取 $s=0$，再乘 $\delta$，即给 (1) 的两条范数界。

## 质量行的坐标

由[能量稿 (2)](energy.md)，对紧支光滑 $\chi$ 有
$$
       \|M(\chi c)\|^{2}
             =\delta\|\chi'+\chi/\lambda\|^{2}.
$$
映射 $\chi'+\chi/\lambda\mapsto M(\chi c)/\sqrt\delta$ 延为从普通二次空间出发的等距嵌入 $\mathcal J$。确实若 $w$ 正交于左端全部输入，则 $-w'+w/\lambda=0$，故 $w$ 是 $\lambda$ 的常倍，只有零倍可积。因而 $\sqrt{\delta}\,\mathcal J^{*} M U$ 为一枚真正二次向量 $r_{*}$。用[能量稿 (3)](energy.md)即得
$$
    -r_{*}'+r_{*}/\lambda=\delta/\lambda+a'+\lambda b-u .
$$
另一方面 $2u=\lambda a-\lambda^{2}((a-\delta)/\lambda)''$，见[余弦稿 (6)](cosine.md)。代入 $r$ 的定义逐项微分，它满足同一方程。因此 $r-r_{*}$ 只可能为 $\lambda$ 的常倍。长端 $a$ 及其一阶导数有指数二次尾，故该常数为零。具体地，按[复参数稿 (7)–(8)](../strip.md)，$y=(a-\delta(1+\lambda)e^{-\lambda})/\lambda$ 在 $\lambda>1$ 上满足 $y-y''$ 为具有指数二次尾的函数，且无增长指数分量，故 $y,y'$ 均有略小的指数尾。此处也只需 $r$ 在无穷端平方可积。

$a$ 绝对可积且 $\int a=2B$，故 $\int|b|\le\frac12\int|a|$，$\int b=B$。又 $(a-\delta)/\lambda$ 在零附近二次可积，由[余弦稿 (6)–(8)](cosine.md)，故 $b(\lambda)-\delta=O(\sqrt\lambda)$，Cauchy 即可。由 $a=b-\lambda b'$ 和 $r$ 的一阶式得到 (1)。其中 $u$ 为 $U$ 的径向投影坐标，$r$ 是 $MU$ 的上述坐标，两份都是按偶方向投影。

两种嵌入都交织伸缩。第二种只需对 $M(\chi c)$ 伸缩，注意长度导数和质量有同一伸缩次数，故 $P_{s}$ 移过 $\mathcal J$ 正好是几何伸缩。$U_{p}$ 和 $M U_{p}$ 的实正倍数齐次因子分别为 $p^{1/2}$ 和 $p^{3/2}$，在 $p=e^{s/2},q=e^{-s/2}$ 时相消。由正交投影后取平移内积，即得 (2)。

## 一条不含角运算的逐频率条件

写 $z=3/2+i\xi$，$\mathcal F_{z}$ 取[旋转稿](rotation.md)的值，$R(z-1)=\int \lambda^{z-2} r(\lambda)d\lambda$。则
$$
 \boxed{\begin{aligned}
  R(z-1)={}&\delta\Gamma(z-1)
                       +\frac{4(B-\delta)\Gamma(z)}{z(z+2)}\\
     &+\int_{0}^{1}
        \left(\frac{2(z-2)t}{z(z+2)}
                      -\frac{z(z+1)}{z+2}t^{z+1}\right)
                          \langle c,\mathcal F_{z}(t)\rangle\,dt .
 \end{aligned}}                                                     \tag{3}
$$
在 (2) 的质量行上，$\widehat C_{1}^{e}(\xi)\ge |R(z-1)|^{2}/\delta$，可先按谱测度读取。这两侧均为普通实轴伸缩的谱密度，质量左侧用正质量坐标中的酉伸缩作对数 Fourier 变换。于是质量行受与 $\widehat H-\widehat K$ 完成平方时同一份 $\mathcal F_{z}$ 约束。

证明 (3)。先用 $r$ 的定义和 $b$ 的积分式，
$$
       R(z-1)=\left(\frac1z+\frac{z-1}{2}\right)\mathcal A(z)
                              -\frac{\mathcal A(z+2)}{2(z+2)} .
$$
$\mathcal A$ 如旋转稿 (5)。由 $2u=\lambda a-\lambda^{2}((a-\delta)/\lambda)''$ 的标量 Green 公式，$y=(a-\delta)/\lambda$ 在 $(0,1)$ 有 $y,\lambda y'\in L^{2}$。具体地，以 $2u-\lambda\delta$ 为右端，按[径向稿 (6)](radial.md)在短端的证明使用初值解，得到普通二次范数的上盖。因此 $a'=y+\lambda y'$ 在短端平方可积。长端已有指数尾。以上分部在 $\Re z=3/2$ 绝对合法。

令 $A_{z}=\mathcal F_{z}/\Gamma(z)$。按[共同频率末式](frequency.md#频率之间的联络)，$A_{z+2}=A_{z}-2J_{z+2}A_{z}$。由 $J_{z+2}$ 的定义，
$$
        \int_{0}^{1} t J_{z+2}A_{z}(t)dt
                  =\frac1z\int_{0}^{1}(t-t^{z+1})A_{z}(t)dt .
$$
代入旋转稿 (5)，得
$$
   \frac{\mathcal A(z+2)}{\Gamma(z+2)}
         -\frac{\mathcal A(z)}{\Gamma(z)}
      =-\frac{2\delta}{(z-1)(z+1)}
                       +2\int_{0}^{1}t^{z+1}\langle c,A_{z}(t)\rangle dt .
$$
回代即为 (3)。这个核算用的是全部 $z$ 上同一份投影，并没有将不同频率的余项当作独立参数。

## 实测试

还有不取 Fourier 变换的直接上盖。取实函数 $k$，先取正半轴光滑紧支，令
$$
  Qk=k+\tfrac12(\lambda^{2}k)''-\tfrac12\lambda^{2}k,\qquad
       \chi=\tfrac{\lambda}{2}(d-Qk),\qquad
       \ell=k+\chi'+3\chi/\lambda .
$$
紧支测试取 $d=0$。还允许 $k=-2\psi/\lambda$，此时取 $d=1$，这里 $\psi=(1-(1+\lambda)e^{-\lambda})/\lambda$。任意有限线性组合按线性取 $d$。则
$$
          \langle\chi,u\rangle+\langle\ell,r\rangle
                          =\delta\int_{0}^{\infty}\chi(\lambda)\frac{d\lambda}{\lambda}
                                              +dB.                  \tag{4}
$$
确实 (1) 先将左侧化为 $\int \chi(\delta+2b)/\lambda+\int k r$，再将 $r$ 代入并把 $b''$ 的两次导数移到 $\lambda^{2}k$。第二种 $k$ 在零端有界，$\chi=O(\lambda)$，无穷端 $\chi=O(\lambda^{-1})$。对数截断后短端误差由 $b$ 有界与 $r$ 二次可积消失，无穷端用 $b,r$ 的指数尾。由 (1) 和 (4)，
$$
   \left|\delta\int\chi(\lambda)\frac{d\lambda}{\lambda}+dB\right|
     \le \sqrt\delta\left(\sqrt{2B-V}\,\|\chi\|
                                     +\sqrt{V}\,\|\ell\|\right).
$$
例如第二种选择给 $\chi=\psi+\lambda e^{-\lambda}$、$\ell=(5-\lambda)e^{-\lambda}$。这是一个不涉及剪切总量的测试族。尚未从这些条件与 (2) 排除 $B>0$。
