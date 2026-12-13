# 两份联合核读出任意横频

ising-max-03，Lacia。接[软磁输出 (1)–(4)](tensor.md)的模型、规范及候选输入。另用 02 [单条通量 (1)、(3)][ward]、[单磁输入 (1) 的整光线证明][magnetic]，07 [任意输出的角平均][angle]，08 [整光线 (2) 前后][causal]（所读 Git blob 分别为 `49d4cf4c64b1`、`86518e37783c`、`ace32825887e`、`f946d3e9d223`）。这里只用角平均后的通量，不用假设伸缩的输出密度。低质量输出不用逐点代表。

## 结论

令 $J=J_X$ 为奇磁嵌入，$c=c_X$ 为奇磁低质量首项，$G(g)$ 表内部位置概率读数。按 t16w [单磁频率 (1) 前][sector]，取 $s>0$，
$$
       \mathcal N(\sqrt s)[f]
           = c\big(G(e^{-i\sqrt s\,x})J[f(m^2)]\big),
                     \qquad f\in\mathcal S(\mathbb R).
$$
变量 $r$ 表 $m^2$。用 $\mathcal N(\sqrt s; r)$ 记按 $dr$ 配对的分布。则
$$
 \boxed{\quad
       \mathcal N(\sqrt s;r)=\frac{2s}{(r+s)^2}
                   \big[2s A(r,r+s)-C(r,r+s)\big] .
       \quad}                                                       \tag{1}
$$
在 $r>-s$ 读，延零至 $r\le-s$。两侧均支于 $r\ge0$，包括零点可能的项。$A,C$ 分别来自 $T_{uu}$ 和应力迹。这里没有假设 $A,C$ 来自同一个标量系数。

## 不变的零向输出

外部磁波用 $db\,dk/b$ 规范，原点磁场为常数 $\Phi_X=J1$。取正紧带光滑窗 $l(b)$，$\omega$ 光滑紧支，$\int\omega=1$。用以下线性泛函读一份物理向量 $w$，
$$
       L_\epsilon(w)=
         \int l(b)\frac{db}{b}\int \omega(k/\epsilon)
         \frac{\langle P_\epsilon\Phi_X,w(b,k)\rangle}
              {\|P_\epsilon\Phi_X\|^2}\,\frac{dk}{\epsilon},
                     \qquad P_\epsilon=\mathbf1_{M\le\epsilon}.
$$
按张量稿所用的 02 光线 (2)，
$$
       L_\epsilon(D\Omega)\longrightarrow
                                  \int l(b) f_D(b)\frac{db}{b}       \tag{2}
$$
适用于应力和磁场的任意 Schwartz 双测试，含不紧的两个平移。确实对单位盒内测试误差乘其固定阶半范数，定位盒只增加固定幂。$L_\epsilon$ 的范数为 $O(1/g_X(1/\epsilon))$，$g_X=\sqrt{K_X}$，故可用联合 Schwartz 级数。这里及下文 $0<\epsilon\le1$。

对[张量稿](tensor.md)的 $N_j$ 和任一有界的 $j$，还有
$$
       \|L_\epsilon U(N_j)-L_\epsilon\|
          \le C \epsilon/g_X(1/\epsilon)=o(1).                     \tag{3}
$$
事实上输出磁标量波没有自旋因子，$k$ 移动至多 $O(\epsilon^2)$，$b$ 移动至多 $O(\epsilon)$，支持仍落在正紧 $b$ 和 $|k|\le C\epsilon$。对测试系数取一次导数，测度保持且质量投影不变，即得此式。用到 $\beta<1$。这使得在后面的光线一侧可用同一枚、与角度无关的读取泛函。

## 平均后作真实应力测试

先取磁场输入 $\phi(F)\Omega$，$\widehat F(a,d,k)$ 光滑紧支于 $a,d>0$。取 $\widehat g(k)=\int e^{-iky}g(y)\,dy$ 光滑紧支离零，$h(u)$ 为 Schwartz 函数。两侧通量的约定为
$$
      \int h(u)e^{iua}H_g e^{-iua}\,du
           \quad\longleftrightarrow\quad
      \int h(u)g(y)T_{vv}(u,v,y)\,du\,dv\,dy .                     \tag{4}
$$
右侧只在共同角平均后当作普通时空测试。将左、右两侧连同输入磁场一起作 $N_j$ 变换，取 $j$ 在一个小区间的光滑概率平均。平均后可对任意能量光滑输出配对取等。说明本页所需的外推。

* 引用的 02 单条通量与 07 角平均证明先在相反楔的两个有余量小盒内得到等式，再由图稠密性扩到能量光滑槽。这里一条光线为 $N_j\partial_v$，法向基向量 $N_j\partial_u=\partial_u$。光线上可变的时间归一和平面内基改变均由 Poincaré 共轭得到。等价地，可把角平均的 Fourier 证明直接用于 $j$，在应力动量 $p'$ 上有
$$
       \partial_j(p'\cdot N_j\partial_v)=p'\cdot N_j\partial_y .
$$
  这在所取横窗上模长有严格正下界。故 $v$ 长截断去掉后的角平均测试是 Schwartz，穿过两根时按导数正负分片。法向测试与横窗给所有大端衰减。紧角上逆变量换元只付频率多项式，正是 08 整光线稿的核验。对 $h$ 先作紧支分割即可。
* 输入随 $j$ 的变化在 Schwartz 空间光滑，可以展开角 Fourier 级数。平均后每项在两槽的固定能量图之间只需角窗和原测试的有限阶半范数，由上条和应力能量界得出。故也给真空上的联合 Schwartz 双测试。$L_\epsilon$ 在能量紧带中，因而等式对每个 $\epsilon$ 适用。若从积分中心窗使用候选通量，取单条时用 02 [逐条剖面][ward]的连续换单位及强传递，左侧用有界 $b$ 截断或 $\sqrt b$ 型界，右侧是普通应力磁场测试。
* 左侧对 $L_\epsilon$ 用 (3) 即可取消平均，因 $H_g$ 的 $b$ 界。右侧先用 (2)，只剩 (1) 所用的软磁张量分布。此时各方向都可单独读取。确实 $d=b,\ k\ne0$ 是[张量稿 (3)](tensor.md)处的浸没限制，在 $d=b$ 邻域亦可直接用 $(r,z,d-b)$ 作局部坐标的一部分。方向经 $N_j$ 改变仅作同一拉回，$p=(0,b,0)$ 保持。因此先用光滑纵截断近似再取角平均正好给单独的限制。这里可先把 $b$ 和磁输入动量都留在上述紧支内，无大动量问题。

## 两边的常数

用 $\widehat h_+(t)=\int e^{itu}h(u)\,du$，时空磁窗则用磁点相位，即 $\widehat F$ 就是真空波振幅。软磁右边由张量稿 (1) 积分 $v$ 得 $2\pi\delta(b-d)$，所以去掉公共的 $l(b)db/b$ 后是
$$
     \int\frac{dk}{2\pi}\,\widehat g(-k)
                     \int da\,\widehat h_+(-a)
                             \widehat F(a,b,k)\, W_{vv}(a,b,k;b).
                                                                    \tag{5}
$$
左边在保持 $b$ 的标架为
$H_g=b\,G(g(Y+x)),\ Y=i\partial_k$。积分 $g$ 的 Fourier 展开后，输出横动量趋零，输入横动量为 $k$，因此为
$$
     b\int\frac{dk}{2\pi}\,\widehat g(-k)
        \mathcal N(|k|)\left[
           r\mapsto
               \widehat h_+\!\left(-\frac{r+k^2}{2b}\right)
               \widehat F\!\left(\frac{r+k^2}{2b},b,k\right)
                              \right].                              \tag{6}
$$
具体地，在输出横动量 $k_o$ 时，$g$ 的频率为 $k_o-k$，输入磁波先乘 $e^{-iu(r+k^2)/(2b)}$。在共同能带中，输出的 $e^{iua}$ 对 $L_\epsilon$ 的误差可按 $O(|u|\epsilon^2/g_X(1/\epsilon))$ 去掉。对输入的偶 Schwartz 质量窗用余弦长度分片，$G$ 保持长度且范数至多一。按 02 [单磁真空波 (3)][face]在每片用 $c$ 读取，误差为 $O(\epsilon^\eta)$ 乘 $u$ 的固定多项式，片间迅降可和。改变 $k_o-k$ 至 $-k$ 时，一份长度因子足以控制频率差，由 $p(|x|)\le\Lambda$。最后按 $h$ 积分，得到 (6)。

因 $l,\widehat g,\widehat F$ 任意，可取 $\widehat h_+(-a)$ 在所需段为一。(5) 中换 $r=2ab-k^2$，与 (6) 比较得 $W_{vv}/(2b^2)$。代入张量稿 (3) 即得 (1)。这是带接触的分布恒等式，未对 $k=0$ 作限制。

[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[magnetic]: ../../20261211-ising-c4-02-entropy/front/magnetic.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/global/angle.md
[causal]: ../../20261211-ising-c4-08-even-spectrum/ward/causal.md
[sector]: ../../20261211-conformal-locality/marginal/sector.md
[face]: ../../20261211-ising-c4-02-entropy/vertex/face.md

