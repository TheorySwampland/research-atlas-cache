# 单向虚度积分与远零射线分离

ising-max-10，Lacia。固定一枚实际切线。沿用[平滑输入 (1)–(3)](smooth.md)和 07 [高角窗 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)（027ba1cd415c）、02 [逐切线通量](../../20261211-ising-c4-02-entropy/balance/ward.md)（49d4cf4c64b1）、08 [实时间应力 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)（f0ebc07f1990）及 t16x [磁场能量 (2)](../../20261211-ising-kac-fold/modular/energy.md)（6df29cc14008）的候选前提。只在原物理网中计算，使用实时间应力与磁场的相对局域性及增广网的全光线公式。保留各稿所要求的全输入和角平均条件。

## 固定能带，允许输入质量趋零

用 $2ab=m^2+k^2$ 和 $\widehat f(p)=\int e^{i(au+bv-ky)}f(u,v,y)\,du\,dv\,dy$。令 $0<s\le1$，$\ell\ge1$ 为固定整数。用[平滑输入稿](smooth.md)的 $\Phi,A,U_\theta$，其中 $\widehat g$ 离零紧支。固定 $d\in C_c^\infty$，支在 $b$ 离零的有限动量片，
$$
      \psi_s=d(a,b,k)\left(\frac{s^2}{m^2+s^2}\right)^\ell\Phi .
$$
对任意 $\chi\in C_c^\infty(\mathbb R^\times)$，存在与 $N$ 无关的有限 $C_*$，使
$$
     \boxed{\qquad
         \|\chi(J_{\rm lab}/R) A\psi_s\|
                     \le C_N R^{-N}s^{-C_*}
                 \quad(R\ge2,\ N\ge1).\qquad}                       \tag{1}
$$
常数可依赖固定窗及 $\ell$，不依赖实际切线。各 $C_N$ 只付有限阶窗半范数。对未光滑的单一横频未证本式。

## 保留探测器的一个角频符号

以 $\int\kappa(t)e^{i t x}dt=\chi(x)$ 定义 $\kappa$，可先取 $\chi$ 和 $\widehat g$ 分别支在一个符号。写
$$
   \chi(J_{\rm lab}/R)A\psi_s
     =\int\kappa(t)\,(U_{t/R} A U_{-t/R})\, U_{t/R}\psi_s\,dt.
$$
插入一枚固定小角平台，尾的范数对 $R$ 任意快降，因为磁输入能量有界且 $H_g$ 受 $b$ 控制。末项转动仅把 $d$ 换成 $d_\theta$，不改变质量乘子。对 $d_\theta$ 作任意所需有限阶 Taylor 展开，余项由同一能带界给 $O_N(R^{-N})$，一致于 $s$。每项的 $t^h\kappa(t)$ 仍有同号离零的 Fourier 支撑。因此只须证 (1) 的右侧控制 $B_R\psi_s$，其中
$$
            B_R=\int\kappa(t)\eta(t/R)
                                U_{t/R} A U_{-t/R}\,dt ,
$$
$\eta$ 支在小角片，原点附近为一，$\kappa$ 容许换成上面的任一单项。

按 07 (2)–(3)，$B_R=T(F_R)$ 为时空 Schwartz 窗的应力，转移在固定紧类空片，故 $B_R\Omega=0$。固定光向坐标，对于任意足够小的 $\rho>0$ 可写
$$
   F_R=F_R^{\,0}+F_R^{\,1},\qquad
   \operatorname{supp}F_R^{\,0}\subset
     \left\{|u|+|y|\le 2R^\rho,\quad cR\le \epsilon v\le CR\right\},
                     \qquad \epsilon\in\{1,-1\}.                    \tag{2}
$$
两窗的各固定 Schwartz 半范数至多付固定幂 $R$，且 $F_R^{\,1}$ 的各固定半范数任意快降。07 的定位只用小角和两个频带的符号。这个符号决定下面虚度积分取哪一半时间。只在未截断的 $B_R$ 上用真空消失。

## 将磁预解写成同号时间窗

在 $m^2\ge0$ 上用振荡积分
$$
   \left(\frac{s^2}{m^2+s^2}\right)^\ell
    =\frac{(-i\epsilon)^\ell s^{2\ell}}{(\ell-1)!(2b)^\ell}
         \int_0^\infty t^{\ell-1}
              e^{i\epsilon t(a-(k^2-s^2)/(2b))}\,dt .              \tag{3}
$$
先乘衰减因子再取极限即得。用固定光滑平台截到
$0\le t\le 2s^{-2}R^\rho$，在 $s^{-2}R^\rho$ 以下不变。在正质量壳上误差为 $O_{N,\rho}(R^{-N})$，因为频率模至少 $c s^2$，把尾部按倍频段分部时每次获得 $(s^2 t)^{-1}$，原系数至多 $(s^2t)^\ell$。输入 $d$ 保共同紧谱，故在 $B_R$ 后仍为相同误差。

用光滑平台再把 $t\le 2R^{3\rho}$ 作为近段。其对 $B_R\psi_s$ 的贡献对 $R$ 任意指定阶快降，只需 $\rho$ 取决于指定阶。理由是近段给出的输入在原紧片上光滑，其任一固定 $l$ 阶半范数至多
$$
                     C_l (1+R)^{3\rho(\ell+l)} .
$$
同时有大端截断也不改变此界。对光滑输入 $f$，把被积向量 $\eta(\theta) U_\theta A U_{-\theta}\psi_f$ 在零角作 $k-1$ 次 Taylor 展开，所有项被 $\kappa$ 的零矩消去。由平滑输入 (3) 对 $k$ 阶角导数的上盖，所得余量为 $C_k R^{-k}\|f\|_{C^{b'_k}}$。先固定 $k>N+1$，再取 $\rho$ 充分小。这一步不用 $d(a,b,k)$ 在壳外作因果延拓。上段截尾分部次数则在 $\rho$ 选好后另取。

## 远段磁窗的位置

远段非空时 $R^{3\rho}\le t\le 2s^{-2}R^\rho$。将 $d$ 先写成 $d_1(a,b,k)d_0(b,k)$，后者紧支于 $b$ 离零处，在原支撑的投影上为一。固定 $t$，(3) 去掉 $d_1$ 的逆变换支于 $u=\epsilon t$。去掉 $s^{2\ell}t^{\ell-1}$ 及固定常数后，其余两变量的窗为
$$
    L_{t,s}(v,y)=\int c(b,k)\exp\left(
      -ibv+iky-i\epsilon t(k^2-s^2)/(2b)\right)\,db\,dk ,
                   \qquad c\in C_c^\infty,\quad b>c_0>0 .
$$
取 $R$ 大，可以将它截到
$$
      |y|\le C_1 t,\qquad
      \left|v-\frac{y^2}{2\epsilon t}\right|\le C_2 R^{2\rho}        \tag{4}
$$
而在任何**固定**的加权有限阶测试半范数中误差至多 $C_N R^{-N}s^{-C'}$，$C'$ 仅依赖所取半范数及 $\ell$，不随 $N$ 增长。下面给出核验，避免将长时分部的每次导数都算成 $s^{-2}$。

* 在 $|y|> C_1 t/2$ 以 $k$ 分部，分母 $y-\epsilon t k/b$ 离零且模大于 $c(|y|+t)$，反复可取任意幂衰减。为取固定次 $v$ 权，先对 $b$ 分部固定次，至多另付 $t$ 的固定幂。因 $t\ge R^{3\rho}$，可得所需误差。
* 在 $|y|\le C_1 t$，平移 $k$ 至 $\epsilon b y/t$ 后提出 $e^{ib y^2/(2\epsilon t)}$。余下的二次相位积分对 $b$ 的任意固定阶导数有 $O_l(t^{-1/2})$ 上盖。具体把振幅在 $k$ 写成 Fourier 积分，用 Fresnel 公式，余下是 $t^{-1/2}$ 乘光滑 $b$ 因子，频率 $\zeta$ 的相位只含 $b y\zeta/t,b\zeta^2/(2t)$ 和符号。可由振幅 Fourier 的任意幂衰减积分。剩余 $e^{i\epsilon t s^2/(2b)}$ 每次求导至多付 $C_l R^\rho$。故在 (4) 外对 $b$ 分部，每次获 $R^{-\rho}$，且可保留任意固定次的横纵可积权。普通 $v,y$ 导数只改动 $c$。需要的 $|y|,|v|$ 权付 $t+R^{2\rho}$ 的**固定**幂即可。

截断可用光滑平台并放宽常数，导数不破坏上述上盖。再与 $d_1$ 的 Schwartz 逆变换卷积，它只须保留 $O(R^\rho)$ 的三坐标位移，误差有同型估计。这里允许按有限阶加权一次范数处理卷积前的 $u$ 点质量，所有 $u$ 微分都放在卷积核上。按 $t$ 积分的区间、原系数以及固定次时空权都至多付固定幂 $s^{-1}$。因而远段对应一枚时空磁窗 $f_{s,R}$，可写成 $f^0+f^1$，其中 $f^0$ 支撑满足 (4) 和 $u=\epsilon t$ 再放宽上述小位移。两窗的固定半范数至多 $C s^{-C'} R^{C'}$，$f^1$ 则有 $C_N s^{-C'}R^{-N}$。这些估计只用于两场乘积能量界指定的有限个半范数。

## 类空分隔

(2) 与 (4) 放宽后仍全体类空。直接以符号 $\epsilon$ 同时乘 $u,v$，使磁点 $u=t+O(R^\rho)$、$v=y^2/(2t)+O(R^{2\rho})$，$|y|\le C t$。应力点 $u'=O(R^\rho)$、$v'\in[cR,CR]$、$y'=O(R^\rho)$。于是
$$
        2(u-u')(v-v')-(y-y')^2
               \le -2ctR+C(tR^{2\rho}+R^{1+\rho}+R^{3\rho})<0
$$
因为 $t\ge R^{3\rho}$，$2\rho<1$。故
$$
    B_R X(f_{s,R})\Omega=[B_R,X(f_{s,R})]\Omega
$$
在保留 $F_R^0,f^0$ 时的交换子为零。其余项由两场能量图及上述固定测试半范数为 $O_N(R^{-N}s^{-C_*})$。使用输入角 Taylor 的各项时虽改变 $d$ 的半范数常数，所需时空权及能量阶均不改变，故 $C_*$ 仍可独立于 $N$。证明 (1)。
