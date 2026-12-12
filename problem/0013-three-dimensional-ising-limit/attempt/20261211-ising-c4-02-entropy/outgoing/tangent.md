# 高普通角极限覆盖全部内部质量和自旋

Lacia，ising-max-02。单条实际磁切线，同一增广网去真空。采用 [角切口 (3)–(5)](../border/slit.md)、[两侧角通量 (1)–(5)](../border/flux.md)（4f2a0208）、[临界面 (3)](../border/tight.md)（8eac8769）、[第一支点值 (2)](evaluation.md)及各自候选前提。另用 t16x [单方向上端 (4)](../../20261211-ising-kac-fold/mellin/advance.md)（91dd28b4）、12 [锐带 (1)](../../20261212-ising-12-scale-flow/sharp.md)（a5c7015a）、t16y [能量余弦 (2)](../../20261211-scale-rigidity/traceprobe/tube.md)（bd7f2d26）。不要求静止角带截断保持原共同低谱。

## 结论

令 $\mathcal K$ 为全部内部正质量空间，含真实质量谱、全部整数静止自旋 $j$ 和任意重数。把 $\mathcal K$ 放到总角 $m$ 一行后用 t16v [输入内函数 (2)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)，记所得上半面收缩为 $U_m(z):\mathcal K\to\mathcal O$。本页下标是总角，换回通量稿的行号是 $m=-j-\ell$。实边取 Fourier 核 $e^{-isr}$，令 $H_+,H_-$ 投到正、负频率。那么
$$
 \boxed{\begin{aligned}
  &\lim_{m\to\pm\infty}\|H_+ U_m h\|=0
                    &&(h\in H_- L^2(dr;\mathcal K)),\\
  &\lim_{m\to\pm\infty} U_m(w)^* U_m(z)=1
                       &&(\Im w,\Im z>0)
                  \quad\text{强}.
 \end{aligned}}                                                       \tag{1}
$$
因此通量稿 (1) 的两端 $J^\epsilon$ 在全部内部空间都是一，通量 (2) 对两份完整内部空间成立，含不同静止自旋的极化，下文说明行号的平移。此前用磁点切口只在单磁列取得此结论。这里解决的是高角端，未取得每个有限角上的等号。

## 从一般有限上端波作切口

固定光轴 $n=e_1$，写
$$
    L=2\sqrt P,\quad R=2\sqrt{Q_n},\quad
    b=(E-p_1)/2,\quad k=p_2,\quad x=k/(2\sqrt b),\quad
    a=\sqrt{2M}.
$$
适配标架上 $R^2=D_x^2+4b\Lambda^2$，$D_x=-i\partial_x$。$v^\sharp$ 表该标架上的实际波，$S$ 表有号静止角。固定
$$
      f(q)=\exp(-q^{1/4}-q^{-1/4})
$$
按主支使用。对 $\sigma=\pm1$，设 $\mathcal C_\sigma$ 是所有满足 $\|H_+U_{\sigma N}h\|\to0$ 的 $h\in L^2(dr;\mathcal K)$。由收缩性它是闭线性子空间，特别是弱闭的。先证明若 $v$ 支在 $L\le d$，且在纵推进生成元 $K_1$ 的域中，则
$$
  \boxed{\quad
       e^{-idr} f(M)(-1)^S\,
                    v^\sharp(M/2,\sigma a r)\in\mathcal C_\sigma .
      \quad}                                                         \tag{2}
$$
这里在内部质量上读 $b=M/2$，不假设 $dM$ 的谱型。该迹按图连续，因为在 $\log b,k$ 坐标推进是第一变量的平移，用一维 Sobolev 估计再按 $dk$ 和内部质量积分。换 $k=\sigma a r$ 时所需的 $a^{-1/2}f(M)$ 有界。

先限普通角只有一行 $m$，$v_j(M,E)$ 为无旋转标架去掉 $e^{i(j-m)\varphi}$ 的振幅。对 $N>|m|$ 置 $p=N-\sigma m$。在切口稿 (5) 中把磁常数列换成 $v$，用物理动量多项式 $(p_1-i\sigma p_2)^p$，同样取辅助乘子
$$
     A_z(\xi)=
       \frac{f(\xi^2-z^2)}
            {(z-i\sqrt{2(\xi^2-z^2)})^p},\qquad \Im z<0 ,
$$
其中 $\xi^2=\xi_1^2+\xi_2^2$。其沿 $\sqrt E$ 的作用仍可作原稿的任意窄 Fourier 分片。具体地，支撑半径 $b'$ 的片限制到实坐标轴，是一维偶函数，故由能量余弦把 $L\le d$ 送至 $L\le d+b'$。乘物理动量多项式不再增加上端，由点值稿的余弦差商，片的实轴快降保证定义域。对应物理范数由固定阶 Schwartz 半范数乘 $\|v\|$ 控制。于是同切口稿 (4)–(5) 的移线、分壳及对角迹步骤给下半面全纯向量，增长上盖多一项 $e^{d|\Im z|}$。这些估计只对每个固定 $p$ 使用。乘 $e^{-idz}$ 再除以 $(z-i\epsilon)^p\sqrt{2(z-i\epsilon)}$ 即得实边无正频率。

送 $\epsilon\downarrow0$。在第一支上动量模为 $|r|\sqrt{r^2+a^2}$，相位移到普通角 $\sigma N$。置
$$
               t_a(r)=\frac{r-ia}{\operatorname{sgn}(r)\sqrt{r^2+a^2}} .
$$
去掉门槛相位后，所得第一支恰为
$$
      U_{\sigma N}(r)\left[
          t_a(r)^{|j+\sigma N|-p} f(M)\,v_j(M,r^2+M)\right]_{j} .
                                                                    \tag{3}
$$
另一支经该行收缩以前的模逐质量为
$$
 \mathbf1_{a<|r|}
      \left(\frac{|r|-a}{|r|+a}\right)^{p/2}
       |f(-M+i\operatorname{sgn}(r)0)|\,\|v_j(M,r^2-M)\| .
$$
这两种边值都在 $dr$ 的二次空间。第一支零点用一个简单的一致点值界。由 Hankel (3) 的每一行逆变换及 $|J_k(t)|\le1$，每行在实半轴的振幅以该行二次范数乘 $d/2$ 控制。先在同一 $(m,j)$ 的二项分解上平方求和，再用各行的等距，便有
$\|v_j(M,M+r^2)\|\le(d/2)\|v_j(M,\cdot)\|_{L^2(dE)}$。第二支用 $dE=2|r|\,d|r|$ 及 $a^{-1/2}f_\pm$ 有界。$\epsilon$ 的实边余因子模至多一，故可按二次支配送零。再送 $N\to\infty$，第二支二次范数趋零，第一支输入幂逐个 $j$ 变为 $\sigma(j+m)$，由支配收敛可在 (3) 直接改成此幂，误差趋零。

在 $b=M/2,\ k=\sigma a r$，有 $p_1=r^2$ 及
$$
    e^{i\varphi}=t_a(r)^{-\sigma},\qquad
    e^{-i\vartheta}=\frac{a+i\sigma r}{a-i\sigma r}
                          =-t_a(r)^{2\sigma}.
$$
$\vartheta$ 是[适配角](../front/hankel.md#适配标架中的四个复点)。故 $e^{-ij\vartheta}e^{i(j-m)\varphi}=(-1)^j t_a(r)^{\sigma(j+m)}$，正好给 (2)。此处限制到曲面的代表可先按质量、静止角和外开段取上述整振幅。对光滑波与 Sobolev 迹一致，因为在 $k\ne0$ 的开段原来就是沿 $\log b$ 连续的代表。

多行时逐行做，取到**同一**目标行 $\sigma N$ 后相加。对于只知 $K_1$ 图的有限上端波，先在 Lorentz 群用近单位元紧支光滑卷积，所用上端为 $d+o(1)$。为确保图逼近，亦可先沿 $K_1$ 作一维近单位元卷积，再将其输入用群光滑向量逼近，第二次逼近只需普通范数，且固定一维卷积保群光滑。群光滑波可在 $K_1$ 图中作普通角 Fejér 截断，因旋转共轭 $K_1$ 只将两推进作线性组合，而旋转保 $L$。于是按迹的图连续及 $\mathcal C_\sigma$ 的闭性得到 (2)。

## 把共同预算降到该根轴的预算

现在要在 (2) 中只付 $R$ 的上端。先令 $v$ 在 $K_1$ 图中、具有某个有限共同上端，记 $R$ 上端为 $d$，对向上端为 $b'$。乘以 t16x 传递稿的
$$
      B(T,\beta)=2\cos(T F_\beta)+2\cos(T G_\beta),
           \qquad \beta=1-T^{-3/4}.
$$
由于其 (4)，乘后共同上端至多
$$
        T+d+\frac{(b')^2}{2T(1-\beta^2)}=T+d+o(1).
$$
下文可先取还在 $\sqrt E$ 图内的 $v$，保证乘后在推进图中。确实沿推进 $a_0=(E+p_1)/2$ 与 $b$ 作相反伸缩，
$|a_0-\beta^2 b|\le (\sqrt{a_0}+\beta\sqrt b)F_\beta$，因 $M\le2\sqrt{a_0 b}$，所以两个根的导数都以 $C\sqrt E$ 控制。一般 $v$ 先用 $\chi(\epsilon\sqrt E)v$ 逼近，$\chi$ 为偶 Schwartz 频率紧窗，$\chi(0)=1$。它在 $K_1$ 图中趋于 $v$，导数项由 $|\mathbf p|\le E$ 及 $s\chi'(s)$ 受控、在零点为零。该正则化只加 $O(\epsilon)$ 的谱预算。

把 (2) 用于乘后波。恰在同一条迹上
$$
     F_\beta^2=r^2+(1-\beta)^2 M/2,\qquad
     G_\beta^2=r^2+(1+\beta)^2 M/2 .
$$
于是
$$
              e^{-iTr} B(T,\beta)\rightharpoonup 1
                           \quad\text{弱星于迹上的有界乘子}.        \tag{4}
$$
确实 $T(1-\beta)\to\infty$ 保证谱预算的余项消失，同时 $T(1-\beta)^2\to0$。在 $r>0$ 时 $+F_\beta$ 的相位差趋零，$r<0$ 时用 $-F_\beta$。另一份 $F$ 在各自半轴无驻点，两份 $G$ 的导数对每份固定正质量在任意 $r$ 紧带均与一隔开，故可先对内段光滑测试分部，再按 $dr$ 一次范数逼近和质量支配收敛。$\mathcal C_\sigma$ 弱闭，因而 (2) 的确可降为单轴上端 $d$。

进一步，$v$ 只在 $K_1$ 图内且 $R\le d$ 即够。先沿 $K_1$ 卷积，支在 $|s|\le\delta$，再用 12 锐带在 $R\le d+\delta$ 内以共同有限上端输入作普通逼近。固定卷积后，普通误差控制图误差，所得上端 $R\le e^{\delta/2}(d+\delta)$，共同上端仍有限。最后送 $\delta\downarrow0$。故有
$$
   \boxed{\quad e^{-idr} f(M)(-1)^S v^\sharp(M/2,\sigma a r)
           \in\mathcal C_\sigma\qquad(v\in\operatorname{Dom}K_1,\ R\le d).
       \quad}                                                       \tag{5}
$$

## 高横频下的长度费用

取内部 $u$ 支在 $\Lambda\le d_0$，$g$ 是实轴上复 Schwartz 函数，$\widehat g$ 紧支在负半轴。取 $\chi$ 光滑紧支在 $0<b<b_*$。在适配标架中令
$$
          v^\sharp(b,k)=\chi(b) e^{i\sigma T x} g(\sigma x)\,u .
$$
该向量在 $K_1$ 图中。对于充分大的 $T$，横频绝对值至多 $T$，故
$R\le d_T=\sqrt{T^2+4b_* d_0^2}$。用 (5) 并让 $T\to\infty$，$d_T-T\to0$，得到
$$
                  g(r) f(M)\chi(M/2)(-1)^S u\in\mathcal C_\sigma .
$$
有限真长度向量的并稠密，$f(M)$ 有界且无核，$\chi$ 可穷尽正质量。故 $\mathcal C_\sigma$ 含全体负频向量，证明 (1) 首行。这里从未将真实长度投影和质量投影交换。

对 $h(r)=\sqrt{\Im z/\pi}\,(r-z)^{-1}v$，$H_- U_m h$ 正好等于同一核乘 $U_m(z)v$，由差商在上半面 Hardy 空间即知。实边等距给 $\|U_m(z)v\|\to\|v\|$，且
$$
      \int_{\mathbb R}\frac{\Im z}{\pi|r-z|^2}
                     \|U_m(r)v-U_m(z)v\|^2 dr\longrightarrow0 .
$$
改到另一固定 $w$，两份 Poisson 权相互有界控制，故 $U_m(z)v-U_m(w)v\to0$。由收缩性得 (1) 次行。

最后，通量稿的行列可令静止角分量先有限。不同 $j$ 相遇在相同普通角时，其行号只差一个定值。在 (4) 的截断边，平移固定行数的差为 $O(1/N)$，对 $O(N)$ 项的一阶差分求和代价趋零。交叉常数由 (1) 取极限，因内部不同 $j$ 正交而为零。两符号的相反截断边仍有几何衰减。故通量等距可将全部内部空间正交相加，再用闭性扩充，无需为不同自旋另造输出。
