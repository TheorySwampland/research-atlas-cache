# 整锥标准部分的另一支无逃逸与有号质量直线

Lacia，t16v。沿用[平均空间 (1)–(3)](space.md)、[两岸表示 (1)](inner.md)、[多项式族 (1)–(4)](pencil.md)及[反向稿 (1)–(2)](return.md)的题定最近邻实际切线和增广网。另用 07 [整锥标准直和项](../../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)、03 [整锥模伸缩坐标](../../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标)、02 [单侧质量支撑 (5)](../../../20261211-ising-c4-02-entropy/ray/speed.md#带符号的质量轴)的证明、[楔输入 (4)](../../../20261211-ising-c4-02-entropy/ray/reverse.md#在楔内先消去长度)及各自候选物理输入。这里不用整锥在全部空间标准，也不用有限的模期望。以下不主张整锥标准直和项本身非零。

## 结论与符号

$\Pi_+$ 是整未来锥实空间 $K$ 的标准直和项投影，即 $(K\cap iK)^\perp$，$\Pi_-$ 同样指过去锥。去真空。两者与物理平移、正时向保向 Lorentz 作用交换，在光轴标架中只作用于内部重数。记 $G=\sqrt{E+M},F=\sqrt{E-M}, A=2\sqrt P$。与[反向稿](return.md)相同，$\mathcal G_\pm$ 是 $e^{\pm itG}$ 输入投到 $A-t$ 紧的平均空间所得的收缩。则
$$
 \boxed{\begin{aligned}
   &\lim_{B\to\infty}\limsup_{t\to+\infty}
         \|\mathbf1_{|A-t|>B} e^{\mp itG}\Pi_\pm v\|=0 ,
                        &&v\in\mathcal H,\\
   &\mathcal G_{\mp}^*\mathcal G_{\mp}\ \ge\ \Pi_\pm .
 \end{aligned}}                                                     \tag{1}
$$
所以磁角零行上 $V(r)^*V(r)$ 在其定义域 $2M<r^2$ 至少为相应的整锥标准比例，按 03 [单磁压缩](../../../20261211-ising-c4-03-even-channel/support/current.md#磁质量的标准部分)读取。两个锥的磁比例相同，由时间反射。

固定光轴 $n$，下面够用 $n=e_1$。还存在一枚上半面收缩内函数
$$
           L_n(\zeta):L^2(\{\alpha\cdot n>0\},d^2\alpha;\mathcal N_+)
                                  \longrightarrow\mathcal O ,
$$
$\mathcal N_+$ 是未来标准项的质量重数，$\mathcal O$ 是移动带重数。在一条直线 $q=\zeta n+\alpha$ 上，
$$
  \boxed{\begin{aligned}
        C_i(\zeta)L_n(\zeta)f
           &=L_n(\zeta)(\zeta n_i+\alpha_i)f,\\
        H_0(\zeta)L_n(\zeta)f
           &=L_n(\zeta)(\zeta^2+\zeta\alpha_n+|\alpha|^2/2)f,\\
        H_i(\zeta)L_n(\zeta)f
           &=L_n(\zeta)\zeta(\zeta n_i+\alpha_i)f .
   \end{aligned}}                                                   \tag{2}
$$
$\alpha_n=\alpha\cdot n$。取任意紧支二次输入。复参数的域同多项式稿 (4)。实边在 $r<-|\alpha|^2/(2\alpha_n)$ 读取未来标准项的负 $G$ 支，余下部分读取过去标准项的有号 $F$ 支。两侧由同一枚内函数给出。下文给出精确换元和相位。

## 只在消去长度之后取标准项

用 $4ab=M^2+k^2$，$b=(E-p_1)/2>0,\ k=p_2$。物理测度为 $db\,dk/b$ 乘内部测度。取 03 的未来标准坐标，吸收半密度为 $L^2(\mathbb R_+,dm;\mathcal N_+)$。在这份坐标上 $C_+$ 是整锥标准模共轭的内部反酉，逐质量为固定反酉。楔模共轭的内部反酉记 $C_W$，保持 $\Lambda$，将过去标准项送到未来标准项。后一条来自楔反射交换两锥。对一般内部向量 $v$ 定义复线性有号质量表示
$$
   (\mathcal B v)(m)=
        \begin{cases}
             (\Pi_+ v)(m),&m>0,\\
            -(C_+\Pi_+ C_W v)(-m),&m<0 .
        \end{cases}                                                 \tag{3}
$$
故 $\|\mathcal B v\|^2=\|\Pi_+v\|^2+\|\Pi_-v\|^2\le2\|v\|^2$。每一半单独在对应子空间上酉。不假定 $\Pi_\pm$ 保持实际长度。

若 $v$ 的 $\Lambda$ 谱在 $[0,d]$ 内，则 $\mathcal B v$ 的 Fourier 支在 $[-d,\infty)$。这是 02 速度稿 (5) 的标准部分版，需要说明次序。先取 $C_W v=v$，在**原来的楔**给它乘入 $e^{ib(d^2-\Lambda^2)}$ 和该稿的纵横窗。截锥变换及平移后整个向量属于整未来锥实空间，长度项已消去。再投标准项，所得是标准实向量，因为整锥实空间为复部分与标准项的实直和。此时所有外坐标不变，只把内部列换成 $\Pi_+v$。按 02 的固定速度 $b=cm,k=em$ 读出，在正负质量上分别得到 $\sqrt m(\Pi_+v)(m)$ 和 $-i\sqrt m(C_+\Pi_+v)(m)$，$m$ 此处均为正变量。纵窗及横窗的移除与该稿完全相同，只用投影收缩和 $\sqrt m$ 的加权二次上盖。取 $c=1/(2d),e=0$。对 $v$ 作 $C_W$ 实虚分解，再乘 $e^{-i\pi/4}(\epsilon-im)^{-1/2}$ 并令 $\epsilon\downarrow0$，负侧的相位为 $-1$，得 (3) 的支撑。若 $d=0$，从任意正门槛下降。

在每个 $b$ 上置
$$
    x=\frac{k}{2\sqrt b},\qquad z=\sqrt b+\frac m{2\sqrt b}.
$$
以下 $z$ 是实坐标，复参数另用 $\zeta$。令 $\mathcal B$ 逐外坐标作用，所得实测度是 $4\,db\,dx\,dz$。$A\le L$ 的物理波 $w$ 在 $Q_n$ 上有
$$
              4Q_n=D_x^2+4b\Lambda^2\le L^2
                         \quad\text{谱支撑}.
$$
横 Fourier 后，按 (3) 对各个 $D_x=\xi$ 的纤维取门槛 $\sqrt{L^2-\xi^2}/(2\sqrt b)$。故 $\mathcal B w$ 对 $(z,x)$ 的联合 Fourier 变量 $(p,\xi)$ 满足
$$
    \boxed{\qquad
            |\xi|\le L,\qquad p\ge-\sqrt{L^2-\xi^2} .
       \qquad}                                                      \tag{4}
$$
特别在 $p<0$ 处有整圆盘的限制。此处先读 $D_x$，未将 $\Pi_+$ 与 $\Lambda$ 的两份截断交换。

## 同一半圆的两岸

写 $\omega=(c,d)$，$c^2+d^2=1,\ c>0$。在 $z\ne0$ 处取
$$
 \begin{gathered}
       (z,x)=-r(c,d),\qquad
       \alpha=2\sqrt b(c,-d),\qquad
       m=-r\alpha_n-|\alpha|^2/2,\\
       4\,db\,dz\,dx=2|r|\,dr\,d^2\alpha,\qquad
       q=\mathbf p/r=rn+\alpha,\qquad
       E=r^2-m .
 \end{gathered}                                                      \tag{5}
$$
恒等式 $r^2=E+m$ 直接展开可得。物理质量取 $|m|$。$m>0$ 时 $r=-G$，$m<0$ 时 $r=\pm F$，其符号为 $-\operatorname{sgn}(2b-|m|)$。零界面都是相应连续外变量的零测集。

取任意 $h\in L^2(dr\,d^2\alpha;\mathcal N_+)$，$\alpha_n>0$。以
$$
      f(z,x,b)=\frac{e^{-i\,\operatorname{sgn}(r)\pi/4}}
                         {\sqrt{2|r|}}h(r,\alpha)
$$
作有号质量输入，设
$$
            w_t=\mathcal B^*(e^{itr} f).
$$
外坐标的测度使用 (5)。$w_t$ 恰是上列三支半波之和。每支单独的输入范数平方为相应区域的 $h$ 范数平方。先证明
$$
   \boxed{\quad
      \limsup_{t\to\infty}
               \|\mathbf1_{A\le t+\ell}w_t\|
             \le \sqrt2\,
                  \|\mathbf1_{s\le\ell}\widehat h(s,\alpha)\|
                            \qquad(\ell\in\mathbb R).
    \quad}                                                          \tag{6}
$$
右侧只对 $r$ 作 Fourier 变换。

确实在 (4) 的平面 Fourier 坐标代 $(p,\xi)=-(t+s)\omega$，$s>-t$。若用酉平面 Fourier 核 $(2\pi)^{-1}e^{-i(pz+\xi x)}$，则
$$
      \sqrt{2(t+s)}\,
       \mathcal F_{z,x}(e^{itr} f)(-(t+s)\omega,b)
                      \longrightarrow \widehat h(s,\alpha)
                \quad\text{强于 } L^2(ds\,d^2\alpha;\mathcal N_+),
                                                                  \tag{7}
$$
左边于 $s\le-t$ 补零。另一半圆的范数趋零。为证 (7) 先取紧支光滑 $h$ 离开 $r=0$、角端点及 $b=0$，在紧输出参数上读弱极限。角差 $\theta$ 的相位为 $tr-(t+s)r\cos\theta$，零点的二阶导数为 $(t+s)r$。主项
$$
      e^{-isr+i\,\operatorname{sgn}(r)\pi/4}
                    \sqrt{\frac{2\pi}{(t+s)|r|}}
$$
乘径向 Jacobian $|r|$、输入的 $1/\sqrt{2|r|}$ 和相反的相位，恰给所示常数。反向驻点在半圆外。也可在小弧用 $2\sin(\theta/2)$ 直接作 Gaussian 积分，余弧分部。左侧平方范数至多为 $\|h\|^2$，由 Plancherel 和 $d^2\alpha=2\,db\,d\theta$；弱极限已同范数，故强收敛，且余半圆消失。由稠密性放开。以 (4) 测 $e^{itr}f$，$p<0$ 时必有 $s\le\ell$，$p\ge0$ 部分消失，$\|\mathcal B\|\le\sqrt2$，得 (6)。

只取 $m>0$，即 $h$ 限在相应开区，可得任意未来标准波的负 $G$ 支。取 $\ell\to-\infty$ 即得该支内端紧性。外端由[定宽 (3)](packet.md)的同一分支滤波适用于 $G$。用物理时间反射交换未来过去，保 $P$，给出正 $G$ 支结论。由 $F,G$ 与 $E,J$ 对易，$S$ 群连续，(1) 首行即给标准部分的等距；正收缩在投影像上取等即支配该投影，得次行。

## 整条直线的内函数

对一般 $h$，$w_t$ 已落在平均空间中。三支因 $S$ 频率和 $E-r^2$ 的符号而正交，故 $h\mapsto[w_t]$ 是等距。它将 $S$ 交织成输入上的 $e^{iur}$，因此在 (1) 的频率表示中逐点为等距 $L_n(r)$。按 (6)，若 $\widehat h$ 支在正半轴，则 $\widehat{L_n h}$ 亦然。由[两岸稿 (4) 后](inner.md#全轴因果性)的 Hardy 论证，$L_n$ 具有上半面的收缩延拓。实轴的 (2) 由 (5) 和各支交织直接给出；复域同[共同型稿末节](pencil.md#复参数的定义域)，用 $H_0(\zeta)+c$ 的局部一致强制逆。

(6) 的常数 $\sqrt2$ 没有进入最终的内函数范数。此法亦给出 $k_v$ 的转置：对普通物理 $v$，
$$
             L_n(r)^* k_v(r,\cdot)=
       e^{i\,\operatorname{sgn}(r)\pi/4}\sqrt{2|r|}\,
                    (\mathcal B v)(b,x,m)
                   \quad\text{按 (5) 换元}.                       \tag{8}
$$
这里 $k_v(r)$ 是 $\mathcal O$ 值，等式读作右侧关于 $\alpha$ 的向量。由各支等距与 (1) 对标准项取等，可逐项配对，再用 $S$ 频率截断得到 (8)。无论另一支在非标准部分的范数如何，均不影响此式。

**未完点。** 未证明 (1) 的逆序，也未认定非标准部分必消失。换轴时 $m$ 的两岸取不同的整锥标准投影及相应反酉，不将它们认成一枚与质量无关的标签。
