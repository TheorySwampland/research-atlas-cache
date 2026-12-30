# 在真面相切小片内制备一段磁调和矩

ising-max-10，Lacia。采用 02 [自由波数据 (1)–(2)](../../20261211-ising-c4-02-entropy/beam/cauchy.md)、[全物理低质量 (1)](../../20261211-ising-c4-02-entropy/beam/global.md)、[真面恢复 (1)–(5)](../../20261211-ising-c4-02-entropy/beam/plane.md)、[相切面 (1)–(4)](../../20261211-ising-c4-02-entropy/beam/surface.md)（Git blob d34e9a14、d9c7f350、27a7880f、7f9356eb），03 [三层条件化 (1)](../../20261211-ising-c4-03-even-channel/shell/reset.md)、t16v [片迹的第一个比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)、t16x [楔交](../../20261211-ising-kac-fold/modular/wedge.md)、[磁场网](../../20261211-ising-kac-fold/modular/energy.md)（Git blob fd2b16e3、01a57bbb、b5f69893、6df29cc1）及[平移相容 (1)–(2)](pivot.md)（1e77a671）所列候选前提。全篇逐条实际磁切线，不用 E 或额外的球反演。

## 严格超过线性磁窗

题定最近邻三维临界无限自由态，$X$ 为任一实际磁切线，$K_X(1)=1$，$g_X(r)=\sqrt{K_X(r)}$，$h_X(v)^2=K_X(1/v)/v$。$c_j$ 是单位开球所有二次读数上，面积规范的第 $j$ 阶磁调和矩范数。用 $\delta_+=\beta-1/2<1/4,\ \delta_-=\alpha-1/2>0$，取
$$
        \frac{\delta_+}{1+\delta_+}<\theta<1,\qquad
                              s=\frac{3+\theta}{4}.
$$
特别可取 $\theta=1/3,\ s=5/6$，或 $\theta=1/5,\ s=4/5$。存在 $\gamma>0$，对每个大整数 $n$，有 $\mathcal G\subset[n,2n]\cap\mathbb Z$，使
$$
     \boxed{\qquad
         \#([n,2n]\cap\mathbb Z\setminus\mathcal G)\le C n^{1-\gamma},
        \qquad
                  \sum_{j\in\mathcal G}\frac1{c_j^2}
                                 \le C h_X(n^s)^2 .
      \qquad}                                                       \tag{1}
$$
选集可依 $X$。故任取 $\epsilon>0$，除去至多 $C_\epsilon n^{1-\min(\gamma,2\epsilon)}$ 个阶，
$$
                 c_j\ \ge\ c_\epsilon
                           \frac{\sqrt n}{h_X(n^s)}n^{-\epsilon}.
                                                                    \tag{2}
$$
相对 t13y [球内线性磁窗 (1)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/harmonic.md) 的上盖 $\sqrt n/h_X(n)$，这多出至少 $c n^{(1-s)\delta_- -\epsilon}$，可取严格正幂。没有得到每个单独阶的这种下盖，也未达共形标定的 $\sqrt n/h_X(\sqrt n)$。

## 缩到一张相切方片

置
$$
      N=\sqrt n,\quad \ell=N^{-1},\quad t=1-4/N^2,\qquad
      r=N^{-\theta},\quad B=\sqrt{N r},\quad d=r/B .
$$
在欧氏时间 $t$ 处取平面片 $(t,\ell y)$，$y\in[-1,1]^2$，严格在单位球内。在这份局部单位令 $U=X_\ell$，即场值除以 $g_X(\ell)$。于是
$$
            h_U(v)=h_X(Nv)/h_X(N),\qquad N/d=n^s .
$$
下面在 $U$ 的真面建立一枚读数 $F$，只读这张单位方片，$\|F\|_2\le C$。取 $v_\omega=(\cos\omega,\sin\omega)$，$|\omega|\le c/(N r)$，$c$ 小固定；令
$$
       H_{j,\omega}(y)=(t+i v_\omega\cdot y/N)^j,
                      \qquad D=\sqrt r/h_U(1/d).
$$
写 $\lambda_F$ 为 02 的**平面**首项，支在该方片。将证明
$$
       |\lambda_F(H_{j,\omega})|\ge c' D                            \tag{3}
$$
在绝大多数 $j,\omega$ 上成立。多项式测试可乘支撑上的截断。此处 $F$ 会同时供给整个带的全部方向。

## 一枚时空磁窗的两次推进

在 $U$ 零时面，取非负光滑概率窗 $\phi$，支在
$|y_1|\le c_0 d,\ |y_2|\le c_0 r$，由固定模板伸缩。将 $D U_0(\phi)$ 作乘法算子，真空二次范数一致有界。事实上
$$
      E[U_0(\phi)^2]\le C\left(K_U(d)\frac d r
                                  +\frac1r\int_d^r K_U(s')\,ds'\right)
                          \le C h_U(1/d)^2/r .
$$
距对角小于 $d$ 用二维可积上盖，较长方向用严格 $2\alpha>1$。由 Wick，真空分布有共同次高斯尾。

沿 $y_1$ 作两次相反的实时间 Lorentz 推进，快度为 $\pm\log B$。取两真空波的平均 $\xi$。在第一个推进下，窗中点变成
$$
        (\tau,z)=
           (\sinh(\log B)y_1,\ (\cosh(\log B)y_1,y_2)),
$$
另一次只改 $\tau$ 的号。两波局域在半径 $C c_0 r$ 的菱形，$\|\xi\|\le C$。这里局域指各自的磁乘法经酉推进后的局域算子真空腿，可先将原乘法按数值截断，再作有界算子推进。未把推进后的场当成一张倾斜的欧氏面。

$\xi$ 在单磁列中，物理质量 $m$ 的谱函数为
$$
        D\int \phi(y)e^{-ip\cdot z}
                           \cos(\tau\sqrt{|p|^2+m^2})\,dy .
$$
这是标量磁场和平移真空的 Lorentz 变换律。可由锐时窗的时空磨光后在真空腿上取极限。真面首项 $\mathcal L\xi$ 的 Fourier 变换由此置 $m=0$ 给出，支撑在半径 $C c_0r$ 内。两种核实方式如下。全物理低质量稿的唯一性可在紧动量窗使用，先作真空腿的谱截断逼近，或直接取上述谱表达的低质量平均；两次推进相加的正负时分量只留余弦。余弦波在时间 $\tau$ 传播至多 $|\tau|$，故所述支撑成立。下节给出对该无界源所需的 $\mathcal L$ 存在性。

在 $H_{j,\omega}$ 上，余弦传播恰换成
$$
       (\mathcal L\xi)(H_{j,\omega})
          =\frac D2\int \phi(y)
          \sum_{\pm}\left(t+\frac iN(v_\omega\cdot z\pm\tau)\right)^jdy .
                                                                    \tag{4}
$$
这由只依赖一根坐标的多项式上的一维波方程，或 Fourier 端原点差商得到。和中有一项的纵坐标满足
$$
       |v_\omega\cdot z-\tau|
           \le c_0(d/B+C\omega^2 r+|\omega|r)\le C c_0/N .
$$
故取 $c_0$ 足够小，其积分实部至少为一份固定正下盖。另一项具有大纵频，需要单独排除负贡献。把 $y_1=c_0 d\,x$，在 $\phi$ 的固定模板上，$v_\omega\cdot z+\tau$ 对 $x$ 的系数可比 $c_0 r$。对该幂用原函数 $(t+i(v_\omega\cdot z+\tau)/N)^{j+1}$ 分部一次，费用 $O_{c_0}(1/(N r))$，因支撑上该原函数的模有共同上盖。因此 (4) 的模一致至少 $c' D$。

## 用真面方片上的乘法代替

令 $P_L$ 为半边长 $L$ 真面方片的条件期望，$F=P_1\xi$。对 $L\ge1$，
$$
   \|(1-P_L)\xi\|\le
      C\sqrt{\log(2L/r)}\frac{g_U(L)}{g_U(r)} .                     \tag{5}
$$
具体按 02 真面恢复稿 (3) 后的三层分解，局域半径 $O(r)$，外片半径 $L$。对范数上盖 $T$ 的算子，其真空腿的尾至多 $CT g_U(L)/g_U(r)$。这里保留未放松的接线比。它来自 t16v 片迹第一个条件比较所用的[实背景赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)，将 $g_{\lfloor L M\rfloor}/g_{\lfloor r M\rfloor}$ 原样传到实现 $U$ 的格列，不换成 $(r/L)^\alpha$。这只需每次固定 $0<r\ll L$ 后送格距到零，常数共同。对本页两枚算子，先对原始 $D U_0(\phi)$ 作奇截断，真空腿误差至多 $C e^{-cT^2}$，两次推进均保持此误差。取 $T=C'\sqrt{\log(2L/r)}$ 即得 (5)。

特别 $\mathcal L\xi$ 按 02 真面恢复 (1) 存在，因为 $\alpha>\delta_+$。将 $\xi-F$ 按 $L=1,2,4,\ldots$ 的 $P_{2L}-P_L$ 分解，每个首项的 $\dot H^{-1/2}$ 范数至多该项二次范数乘 $C/h_U(1/L)$。除以此因子时 $g_U(L)$ 恰抵消，留 $L^{-1/2}$。故
$$
  \boxed{\quad
      \|E\|_{\dot H^{-1/2}}:=\|\lambda_F-\mathcal L\xi\|_{\dot H^{-1/2}}
       \le C\sqrt{\log(2/r)}/g_U(r)
       \le \frac{C N^{-\gamma_0}}{h_U(1/d)} .
         \quad}                                                     \tag{6}
$$
末式用 $h_U(1/d)/g_U(r)=\sqrt r\,h_U(1/d)/h_U(1/r)
                   \lesssim\sqrt r\,B^{\delta_+}$，可取
$0<2\gamma_0<\theta-(1-\theta)\delta_+$。$E$ 支在单位方片，由自由波数据的乘法支撑和 (4)。只对足够大的 $N$ 使用。

## 同时取频率和极化方向

对任意这样的 $E$，
$$
      \frac1N\sum_{j=n}^{2n}
               \int_{|\omega|\le c/(Nr)}
                    |E(H_{j,\omega})|^2d\omega
                                 \le C\|E\|_{\dot H^{-1/2}}^2 .     \tag{7}
$$
为证，取固定光滑紧支截断等于一于支撑邻域。乘它后，
$H_{j,\omega}(y)=e^{i(j/N)v_\omega\cdot y}a_{j,\omega}(y)$，
$a_{j,\omega}$ 的全部固定阶导数有共同上盖。确实对括号的对数减去 $i v_\omega\cdot y/N$ 后，各固定阶为 $O(N^{-2})$。故左边单项至多
$C_m\int |\widehat E(p)|^2(1+|p+(j/N)v_\omega|)^{-m}d^2p$
（可换 Fourier 号）。对 $j,\omega$ 的求和积分连同 $1/N$，权在 $|p|\asymp N$ 至多 $C/N$，因为径向步长 $1/N$，角度窗口有效宽度 $O(1/N)$。离带时快降，合为 $C/|p|$，证 (7)。

由 (6)、(7)、$D^2=r/h_U(1/d)^2$，(3) 失败的 $(j,\omega)$ 在计数乘 Lebesgue 总量中占比至多 $C N^{-2\gamma_0}$。删去失败角度超过一半的 $j$ 即得 (1) 所需的 $\mathcal G$。对余下各 $j$，至少一半角满足 (3)。

## 同一读数的正交预算

将 $F$ 视为原球内同一枚读数。用
$T_{j,\omega}=((e_0+i v_\omega)/\sqrt2)^{\otimes j}$，
对应面积归一球谐 $Y_{j,\omega}$；$a_j$ 按 02 相切面稿。由 (2) 的平移相容公式（见[嵌套稿](pivot.md#实心调和多项式上的相容性)）和真面乘法的自由波数据，
$$
       \ell_{Y_{j,\omega}}(F)
        =\frac{2^{-j/2}}{a_j\,g_X(\ell)}
                                \lambda_F(H_{j,\omega}).
$$
具体在片心坐标展开调和多项式，按时间一侧取切面首项的平移指数，平移 $t$ 加切向 $i\ell v_\omega\cdot y$，缩放给 $1/g_X(\ell)$。用相反 Fourier 号时取共轭。故 (3) 上左边的模至少
$$
                       c\,\sqrt r/h_X(n^s)
$$
因为 $2^{-j/2}/a_j\asymp j^{1/4}$，$g_X(\ell)=\sqrt N h_X(N)$。另一方面
$$
      \sum_{j=n}^{2n} N\int_{|\omega|\le c/(Nr)}
            \frac{|\ell_{Y_{j,\omega}}(F)|^2}{c_j^2}\,d\omega
                                               \le C\|F\|_2^2 .
$$
不同阶的 Riesz 代表正交，每阶内除以 $c_j$ 后的 Gram 核为 $\cos^{2j}((\omega-\omega')/2)$，按 $N\,d\omega'$ 的行和有界。于是每个好阶至少提供 $c/(h_X(n^s)^2 c_j^2)$。得 (1)，再按阈值计数即得 (2)。这份下盖依赖局域 Lorentz 推进后再作真面条件投影，单独用一枚线性面磁窗不能替代。本页没有把频带内的例外阶删成空集。
