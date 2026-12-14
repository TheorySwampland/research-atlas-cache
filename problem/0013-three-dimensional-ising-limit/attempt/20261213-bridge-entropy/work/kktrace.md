# 三球曲率系数去掉光面紧剖面的一切固定幂损失

接 02 [四分之一阶 (1)–(8)][quarter]、[分离横窗 (4)–(9)][disjoint]、[有限段与逐条适用范围][orbit]的候选前提。采用其光坐标 $2\,du\,dv-dy^2$。下面仍在其能使用应力谱及 Tomita 恢复的表示中工作。具体可取实际切线某一有限对数区间的直积分，允许有界中心权。另假设同一应力的迹满足
$$
                 J=\int_0^\infty r^4
                         \langle\Theta(0)\Theta(re_1)\rangle dr
                               <\infty .                           \tag{1}
$$
在[三球系数 (1)](jrradius.md)的情形，$J=\kappa_X/(\pi V)$，随换尺乘长度，因而有限区间平均也有限。总的充分条件包括小端 $O_X(r^{-2h})$、$h<5/2$，大端 $O_X(r^{-6})$。不声称一般切线均满足 (1)。

## 1　紧剖面一阶型的新域

任给 $g\in C_c^\infty(\mathbb R)$ 实值，$H_g$ 为光面荷，$a=P_u$。$x$ 取 02 四分之一阶稿 (1) 中的任一实际高斯 boost 测试。则对任意 $p>0$，
$$
 \boxed{\quad H_gx\in{\rm Dom}\,(1+a)^{1-p},\qquad
        |\langle w,i[a,H_g]x\rangle|
             \le C_{x,g,p}\|(1+a)^p w\| .\quad}                    \tag{2}
$$
常数可用 $g$ 的固定紧支及有限半范数共同控制。所比的旧结果要求 $p>1/4$。本页不涵盖全抛物线，且不取 $p=0$。

## 2　一个守恒替换

取能量门槛 $N\gg1$，令 $\delta=N^{-8}$，$s=\delta^{2\gamma}$，$0<\gamma<1/100$ 可任意小。按 02 四分之一阶稿 (4)–(6) 作 $R=1$ 的紧剖面版本，$g_R$ 改为 $g$。取 $\rho(v)$ 为从零到一的 Gevrey 阶跃，变化于 $[c s,2c s]$，$c$ 为固定足够小的正常数。$\theta'=\lambda_\delta-\lambda_s^-$，其中 $\lambda_s^-$ 支于 $(-2s,-s)$，$\lambda_\delta$ 支于 $(-\delta,\delta)$，均为质量一固定形状的缩放。记
$$
                 j_\delta=-\int\lambda_\delta\rho g'T_{yv}\Omega .
$$
$A_\delta,D_\delta'$ 为该稿两份有界代表，$A_{0,\delta}$ 为高斯轨道截到 $\gamma\log(1/\delta)$ 的代表。以下写 $\simeq$ 表示作用 $D_\delta'-A_\delta$ 后相差 $O_L(\delta^L)$ 对所有固定 $L$ 成立。按旧稿 (5)–(6)，整份法向导数的向量估计只需处理
$$
      j_\delta\simeq j_s^- -\int\theta\rho g'' T_{yy}\Omega .
$$
旧第二项的阶跃导数部分已按 02 的类空论证去掉。粗窗 $\|j_s^-\|\le C s^{-3/2}$。现在用
$$
  \Theta=2T_{uv}-T_{yy},\qquad
  T_{uv}=\partial_u(uT_{uv})-\partial_y(uT_{yu})
                                    +\partial_v(uT_{uu}).
$$
后式是 $\partial_u T_{uv}=\partial_y T_{yu}-\partial_v T_{uu}$ 的直接后果。故
$$
 \begin{aligned}
 j_\delta \simeq j_s^-
       &+\int\theta\rho g''\Theta\,\Omega
        +2\int u\theta'\rho g'' T_{uv}\Omega\\
       &-2\int u\theta\rho g''' T_{yu}\Omega .                     \tag{3}
 \end{aligned}
$$
含有 $\rho'$ 的新项仍紧含扩楔且与 $A_{0,\delta}$ 类空，沿用旧 (6) 的交换和误差界即可。变换在 $b>0$ 中先作 Fourier 计算，以下的普通向量上盖及无零光动量原子给出等式。式 (3) 的关键在于只须为法向端点的 $u\lambda_\delta$ 付**有限输出带**的费用。

## 3　体积与端点

以旧谱测度 $db\,dk\,dM/b$ 作上盖，$2ab=M^2+k^2=:D$。对应三项应力 $T_{uv},T_{yu},\Theta$ 的谱振幅分别至多
$$
             C D,\quad Ca\sqrt D,\quad C M^2 |w(M)|,
             \qquad\int_0^\infty |w(M)|^2 dM\le C J .
$$
前两项来自横向守恒偏振的二次乘积。确实横偏振的 $u,v,y$ 成分乘上质量后范数分别为 $a,b,\sqrt{M^2+k^2}$，取二次张量并用有限段谱上盖即可。末项因迹为标量，三维质量表示给分离二点 $c\,r^{-1}\int e^{-rM} M^4 |w(M)|^2 dM$，代入 (1) 即得。若直接使用谱测度，末一行可等价以 $M^{-4}d\rho_\Theta(M)$ 表示。

对任意固定大 $l$ 有
$$
 \begin{aligned}
 |\widehat\rho(b)|&\lesssim b^{-1}(1+sb)^{-l},\\
 |\widehat\theta(a)|&\lesssim a^{-1}(1+\delta a)^{-l},\\
 |\widehat{u\theta}(a)|&\lesssim \min(s^2,a^{-2})(1+\delta a)^{-l}.
 \end{aligned}
$$
第三式用 $u\theta$ 二阶导数的一次范数有统一界，更高阶导数每步至多损失 $1/\delta$。横窗给 $C_l(1+|k|)^{-l}$。于是 (3) 的迹和最后一项的振幅合计至多
$$
   C_l\big(|w(M)|+\min\{ D^{-1/2},\,s a D^{-1/2}\}\big)
                   (1+|k|)^{-l}(1+\delta a+sb)^{-l}. 
$$
在 $D<1$ 的原点区域不能直接积 $1/D$。此处保留更强因子 $\min(1,s^2 a^2)$，并在横窗 $g'''$ 上留一个 $|k|$，就可将第二项换成 $C(1+M)^{-1}$，代价只是减小 $l$。对 $b$ 积分的损失至多为
$$
      \int_0^\infty (1+\delta D/(2b)+s b)^{-2}\frac{db}b
                 \le C(1+|\log(\delta s)|+\log_+(1/D)).
$$
$\log_+(1/D)$ 对 $k$ 的积分一致有界。故上述两项真空范数合计为 $O((1+\sqrt J)\sqrt{1+|\log\delta|})$。

端点分两份。$u\lambda_s^-$ 的 Fourier 界为 $C_l s(1+sa)^{-l}$，应力乘阶跃部分上盖为 $Ca(1+sb)^{-l}$，改用 $a$ 代 $b$ 积分，$M\lesssim\sqrt{a/s}$ 外有迅降。故此项平方范数至多 $C s^2\int_0^\infty a\sqrt{a/s}(1+sa)^{-l}da\le C/s$。$\lambda_\delta$ 端在 $a\le N^2$ 上同样至多
$$
        C\delta^2\int_0^{N^2} a\sqrt{a/s}\,da
                                        \le C\delta^2 N^5 s^{-1/2}.
$$
无带限时可用 $C(\delta s)^{-1/2}$ 上盖平方范数。$a>N^2$ 投到 $a\le N$ 的交叉块在 $D_\delta'-A_\delta$ 上有 $O_L(N^{-L})$ 算子范数，因为其各固定阶 $u$ 平移对易子一致有界。后者由 02 [两份有界代表 (7)–(8)][disjoint] 的高斯积分，核有任意固定指数矩，$J$ 的楔反射保持所需平移方向。交叉块估计例如用分离谱的 Sylvester 方程逐次除以间距。于是
$$
   \|\mathbf1_{a\le N}(D_\delta'-A_\delta)j_\delta\|
                   \le C_{g,x,\gamma,J} N^{24\gamma} .              \tag{4}
$$

## 4　返回未磨光荷

02 四分之一阶稿由 (5) 到 (8) 的换窗误差在投影后只减不增。紧剖面可直接用 $|H_g|\le\|g\|_\infty b$ 和两代表在 $b$ 图下的 $O(\delta)$ 差。$\widehat\lambda(\delta a)$ 在 $a\le N$ 上一致离零，故
$$
                   \|\mathbf1_{a\le N}\,a H_g x\|
                            \le C_{g,x,\gamma,J} N^{24\gamma}.
$$
任给 $p>0$ 取 $24\gamma<p$，按二幂求和并用 $H_g a x$ 的普通域得 (2)。

这里得到了三球曲率系数与光面一阶导数的联系。两个余下问题有不同来源。第一，式 (3) 的体积上盖仍容许长纵向区间上 $db/b$ 的对数损失。第二，$g(y)=y^2$ 的大横壳不能用紧剖面上盖直接累加，例如 (3) 的迹项在横宽 $R$ 上可有 $\sqrt R$ 的范数代价。这两点分别影响真正的一阶向量和全径向通道，不从 (2) 中推断任一结论。

[quarter]: ../../20261211-ising-c4-02-entropy/audit/quarter.md
[disjoint]: ../../20261211-ising-c4-02-entropy/audit/disjoint.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
