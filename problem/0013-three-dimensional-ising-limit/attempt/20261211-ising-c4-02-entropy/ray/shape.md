# 按位置形状读取磁压力的全轴对角

ising-02，Lacia。采用[磁剩余方差 (1)–(4)](moment.md)、[质量输出 (1)–(5)](output.md)和 07 的[长度振荡 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/metric/front.md)、[天球角能流 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/metric/celestial.md)、[单位形状 (1)–(9)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)。所读 Git blob 依次为 c376ac80911d、d146db7143a1、1696d3b78ea3、00aacce1f884、cfdc1e922a72。固定同一临界 Ising 模型及磁二点加权概率，取增广网的 $c=2\mu<\infty$。保留各稿候选前提。本页涉及的第一阶差在实轴用光滑窗读取，没有用内角收敛速率代替边界导数。

## 位置读数和对角

正长度处写 $\mu_{\rm pos}$ 为真实内部位置概率，$\sigma(g)=\mu_{\rm pos}(g(\cdot/\Lambda))$ 为除去真长度的读数，在对数长度坐标为常角算子。取有限个实有界连续函数 $g_j$，令
$$
           F=\Psi(\sigma(g_1),\ldots,\sigma(g_n)),\qquad
           F_\infty=\Psi(\eta(g_1),\ldots,\eta(g_n)).
$$
$\Psi$ 在 $\prod_j[-\|g_j\|_\infty,\|g_j\|_\infty]$ 上实连续，$\eta$ 为 07 的标准部分静止标架天球读数。将 $F$ 在长度零上续成任意实常数。以 $Q$ 记整锥模伸缩减几何伸缩的内部余量，与 07 的 $L$ 同义。$v$ 是磁质量单位标签。令
$$
     \rho_F(I)=\langle v,F_\infty\mathbf1_I(Q)v\rangle,\qquad
     q_F=\int d\rho_F,\qquad
     \mu_F=\int \lambda\,d\rho_F(\lambda).
$$
当 $0\le\Psi\le1$ 时 $0\le\mu_F\le\mu$。特别一份读数 $F=\sigma(g)$ 给
$$
       \mu_F=\mu\,p_1(g),\qquad
                   p_1(g)=\int g(y)\frac{2\,dy}{\pi(1+y^2)^2}.
                                                                    \tag{1}
$$
多份乘积保留 $F_\infty$ 的联合谱。

用质量输出稿的对数质量表示，$Z=\kappa J-J\kappa_0$，输入质量 $u$，输出质量 $M$。令 $B_F$ 为
$$
       J^*F Z u^2=J^*F\kappa J u^2-(J^*FJ)L(p-i)
$$
的卷积核，$L(t)=t^2+\nu^2,\ \nu=3/2-d,\ p=-i\partial_{\log u}$。$s=\log(M/u)$。在整条实轴按温和分布有
$$
   \boxed{\qquad
       N^{-2} B_F(s/N)\longrightarrow
                 \frac{2\mu_F}{\pi}\,\operatorname{fp}\frac1{s^2}.
          \qquad}                                                   \tag{2}
$$
这里 $\operatorname{fp}(1/s^2)=-\partial_s\operatorname{pv}(1/s)$，没有在原点另留待定接触。减项保持**精确的** $J^*FJ$，未把它换为 $q_F$。该式没有推出 $\mu_F=0$，也未使用任意不变测度代替此磁权。

## 两频极限的输入

天球读数与 $Q$、整锥模共轭 $J_+$ 交换。由磁列的 Tomita 关系，共同磁标签满足 $J_+ e^{-\pi Q} v$ 等于 $v$ 乘单位相位，按固定速度去掉外坐标后读。具体用磁剩余谱稿中的正时间实窗，将几何模伸缩延到 $i\pi$，频率函数变为共轭乘 $e^{i\pi d}$，再由平移闭张成取内部标签即可。因此
$$
              \rho_F(-d\lambda)=e^{-2\pi\lambda}\rho_F(d\lambda).
                                                                    \tag{3}
$$
当 $0\le\Psi\le1$ 时 $0\le\rho_F\le\rho$，连同 (3) 给出首段的非负性。$v$ 为静止自旋零，$Q$ 与静止转动对易，故 07 单自旋读数给 (1)。

由 07 单位形状稿的证明，实轴上的弱星极限为
$$
    \langle m_0(Nx),F m_0(Ny)\rangle\longrightarrow
       B^F(x,y)=\int\overline{(x+i0)^{i\lambda}}
                              (y+i0)^{i\lambda}d\rho_F(\lambda).
                                                                    \tag{4}
$$
说明用于磁列的改动。几何换元酉有磁权的正密度平方根，仍保持相同的实空间和截锥公式。天球稿用的递增图、正荷和真空支撑逐纤维成立，中心换元只用这些图和单位的相容性。此处只取标准部分，$v$ 已在其中。07 长度振荡稿 (7) 的半轴变换换成参考磁标量的 $\mathcal B$。对 $f(r)=r^{d-1}e^{-h r^2}$，$h>0,\ \gamma>0$，
$$
    \sqrt N\,\mathcal B\left[
          e^{-iNM^2/(4\gamma)}(2\gamma)^{-1/2}f(M/(2\gamma))
                          \right](Nr)
      =\left(\frac{N\gamma}{h+iN\gamma}\right)^{d-1/2}
          r^{d-1} e^{-N^2\gamma^2r^2/(h+iN\gamma)} .
$$
去掉 $e^{iN\gamma r^2}$ 后在二次空间趋于 $f(r)$ 乘固定单位相位。由稠密性和等距得一般输入。两份同列的相位消去。其余独立参数平均、剖面强收敛、两频比较与有界解析核边值按 07 (5)–(9) 不变，得到 (4)，对有限乘积同样。一般 $\Psi$ 用紧盒上的一致多项式逼近。

## Poisson 二次差没有额外损失

先取 $0\le\Psi\le1$，记 $h_{s,F}(x)=\langle m_s(x),F m_s(x)\rangle$。由 (4) 在实轴上
$$
                       h_{0,F}(Nx)\longrightarrow q_F
                                      \quad\text{弱星}.
$$
确实对任意紧支光滑测试 $w$，以一组标准正交系取 $w(x)F^{1/2}m_0(Nx)$ 的有限个 Fourier 系数之范数平方和，由 (4) 和 Parseval 给总范数平方的下极限至少为 $q_F\|w\|^2$。这里两端实轴的对角 $B^F(x,x)$ 同为 $q_F$，用了 (3)。对 $I-F$ 也这样做，由 $h_{0,I}\le1$ 得等号。再由有界性得到弱星收敛。每个固定 $s>0$ 可替换 $0$，因
$$
                   \int\|m_s-m_0\|^2<\infty .
$$
这由[高度和式 (3)–(4)](sum.md)对 $s=2$ 的结果及任意两正高度间的可积差得到。

令 $p_s$ 为高度 $s$ 的 Poisson 核，$s>0$ 固定。考察非负量
$$
   E_{F,N}(x)=N\big((p_s*h_{0,F})(Nx)-h_{s,F}(Nx)\big)
      =N\int p_{s/N}(x-y)
               \|F^{1/2}(m_0(Ny)-m_s(Nx))\|^2dy .
$$
则在 $x>0$ 上
$$
          E_{F,N}(x)\longrightarrow \frac{2s\mu_F}x
                                 \quad\text{按分布}.                 \tag{5}
$$
对非负内紧光滑测试，先在右端去掉 $x=y$ 邻域，并将 $y$ 截到紧段。可用 (4) 和刚证的单频结论取极限。再穷尽得下极限至少为测试与
$$
    \frac{s}{\pi}\int\frac{\|b_F(x)-b_F(y)\|^2}{(x-y)^2}dy,
               \qquad b_F(z)=z^{iQ}F_\infty^{1/2}v
$$
的积分。$b_F$ 在上半平面有界全纯，两段实轴的平方范数均为 $q_F$。对上式先将分母加 $\epsilon^2$，则积分含前因子恰为
$$
    \frac{2s}{\epsilon}
         (q_F-\Re\langle b_F(x),b_F(x+i\epsilon)\rangle)
                   \longrightarrow \frac{2s\mu_F}x .
$$
用 Poisson 表示、(3) 和 $\rho$ 的有限一阶矩即可。

为说明没有缺项，$F=I$ 时 $E_{I,N}\le N D_s(Nx)$，后者局部一次趋于 $2s\mu/x$。具体 $s=1$ 由逐点大端极限，对于其余固定 $s$，两高度 $D_s/s-D_1$ 绝对可积，见和式稿 (5) 后的论证。对 $F,I-F$ 分别取下极限即得 (5)。此外
$$
       N(h_{0,F}-p_s*h_{0,F})(Nx)\longrightarrow0
$$
按分布。将卷积搬到测试，$N(1-p_{s/N}*)$ 作用于 Schwartz 测试在一次空间中趋于 $s|p|$ 的作用，极限积分为零。可用实变量二次对称差验证一次收敛，平移 $y$ 的二次差一次范数至多 $C\min(y^2,1)$，与 $1/y^2$ 相乘可积。再用 $h_{0,F}(N\cdot)$ 的弱星极限即可。合并得 $N(h_{0,F}-h_{s,F})(Nx)\to2s\mu_F/x$。

## 一阶交叉与全轴

令
$$
                   W(z)=\langle m(\bar z+i),F m(z+i)\rangle .
$$
在 $|\Im z|<1$ 有界全纯，实轴取实值。由二次差公式，
$$
   2\Re(h_{0,F}(t)-W(t+i))=h_{0,F}(t)-h_{2,F}(t)
                            +\|F^{1/2}(m_2(t)-m_0(t))\|^2 .
$$
最后一项在大端积分趋零，故按 (5) 及后式，对 $x>0$ 有
$$
    \boxed{\displaystyle
       N\langle m_0(Nx),F(m_0(Nx)-m_2(Nx))\rangle
                    \longrightarrow \frac{2\mu_F}x .}               \tag{6}
$$
虚部确实趋零。把 $W(Nx+i)$ 沿虚向展开至一次，二阶余项在测试上两次分部后为 $O(N^{-2})$，先在内部再取边值。虚部乘 $N$ 的首项为 $\partial_x h_{1,F}(Nx)$，按分布趋零。一般实 $\Psi$ 由仿射归一和线性得到。

在对数质量上令 $b_F(t)$ 为 $J^*F$ 作用在质量输出稿的 $Y_0$ 卷积后的乘子，本节不再将该字母用于天球向量。则 $\widehat B_F(t)=L(t-i)b_F(t)$。由该稿的长度表示，
$$
     b_F(t)=\langle m_0(-t),F(m_2(-t)-m_0(-t))\rangle
                           -F|_{\Lambda=0}D_0(-t).
$$
此处 $F$ 可在正长度角空间上直接使用，其零长延拓项单列。由实结构和 $D_0$ 可积，(6) 给 $N b_F(Nx)\to-2\mu_F/|x|$ 于离零实轴。该收敛在 $1\le|x|\le2$ 的稍大闭带上有统一分布阶数，因测试上的收敛和一致有界原理。于是
$$
                 N^{-1}\widehat B_F(Nx)\to-2\mu_F|x|
$$
在全轴 Schwartz 测试上成立。具体在 $|x|\asymp l$ 的二幂带，若 $Nl\ge1$，换 $x=ly$，该段上盖为 $C l^2$ 乘测试在 $y$ 固定带上的固定阶半范数。若 $Nl<1$，直接用 $b_F$ 有界，费用 $O(l/N)$。大端由测试快降求和，小端一致可去。因 $\operatorname{fp}(1/s^2)$ 的 Fourier 变换为 $-\pi|x|$，反演即得 (2)。
