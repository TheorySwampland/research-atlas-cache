# 实角权与统一相位区间

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[标准部分](current.md#磁质量的标准部分)、[时间轴外函数](outer.md)及[能量内函数](hardy.md)的候选输入。固定任意单位距离二点为一的实际切线 $X$，用磁场自身的未来锥图。以下给出[双测试](pair.md)中同一枚预先固定的实角权。全文不假设整锥真空分离。

## 一枚有界函数

单磁质量 $m$，能量 $E$，取整数 $n\ge2$，$z=m/E$。在 $0<z\le1$ 定义

$$
 h_n(z)=\left(1-z\sum_{j=0}^n\frac{(-\log z)^j}{j!}\right)^{1/2},
                  \qquad h_n(0)=1 .
$$

它在 $[0,1]$ 连续，$0\le h_n\le1$，除 $z=1$ 外处处严格正。令

$$
   W_{n,X}(E)=2\pi\int_{m\le E} h_n(m/E)^2\,d\rho_X(m),\qquad
   l_{n,X}(x)=\log W_{n,X}(e^x).
$$

则存在只依赖严格滑动幂及其常数的 $n_0$，对每个 $n\ge n_0$，有共同常数 $0<d_-<d_+<1$，使

$$
      \boxed{\qquad
           d_-\le l_{n,X}'(x)\le d_+
                  \quad(x\in\mathbb R,\ X\text{ 任意}).
                  \qquad}                                           \tag{1}
$$

$n$ 取定后，$W_{n,X}(E)\asymp_n S_X(E)$，其中 $S_X(E)=2\pi\rho_X([0,E])$。对数谱的一、二阶导数统一有界且在紧段随切线连续。

为证，写 $S(x)=S_X(e^x)$，$a=2\delta_-,\ b=2\delta_+$。按[累计量 (2)](outer.md#质量累计量)，对 $v>0$ 有
$c e^{-b v}\le S(x-v)/S(x)\le C e^{-a v}$，$0<a\le b<1/2$。记 $W_n(x)=W_{n,X}(e^x)$，则

$$
    W_n(x)=\int_0^\infty e^{-t}\frac{t^n}{n!} S(x-t)\,dt,\qquad
    W_n'(x)=W_{n-1}(x)-W_n(x).
$$

第一式由 Gamma 积分换序，第二式对 $n\ge1$ 作卷积微分。核的卷积规则给出

$$
     c(1+b)^{-k}\le W_{n+k}(x)/W_n(x)
                          \le C(1+a)^{-k}\qquad(k\ge1).
$$

另一方面 $I_j=j!W_j(x)$ 为同一正测度的矩，$I_j/I_{j-1}$ 随 $j$ 非减。置 $r_n=W_n(x)/W_{n-1}(x)$。取 $1\le k<n$，则

$$
 \left(\frac{n}{n+k}r_n\right)^k
       \le\frac{W_{n+k}}{W_n},\qquad
 \frac{W_n}{W_{n-k}}\le
             \left(\frac{n}{n-k+1}r_n\right)^k .
$$

令 $k=\lfloor\sqrt n\rfloor$，由 $l'_{n,X}=r_n^{-1}-1$ 得该导数下界 $a-o(1)$，上界 $b+o(1)$，均一致。取例如 $d_-=a/2,\ d_+=(1+b)/2$，从而 (1) 对充分大整数成立。连续性用 $h_j^2$ 在质量上截到 $m\le E$ 后的连续性，及零端一致质量尾。对二阶导数用上面两次卷积微分，取 $n_0\ge3$ 即可。

## 保持整锥实图

令 $\mathcal L_h$ 为单磁波 $h_n(m/E)f(E)$ 的空间，$I_h$ 表由 $L^2(W_{n,X}(E)dE)$ 到物理空间的等距嵌入。给定任意实有界 Borel 函数 $h(m/E)$，在零能量上赋任一固定实值。它在整个真空图上按两槽同时作用而保持图。理由如下。

* 未来锥实空间 $H$ 的复部分 $N=H\cap iH$ 约化全部平移，故此函数保持 $N$。$N$ 中两槽可分别独立取值。
* $H\cap N^\perp$ 是标准实空间，Borchers 关系使模酉同时伸缩全部物理平移生成元，模共轭保持它们的实谱投影。因此 $h$ 的乘法与模酉和模共轭对易，保持半模算子域且与 Tomita 对合作用对易。

这只证明对**整未来锥**闭图的作用，没有将角权当成有支撑的局部场，也没有断言它保持截锥。由此对正时间测试 $f$，整锥图含有 $I_h\widehat f$ 和 $I_h\widehat{\bar f}$ 对应的两槽，因未加权的测试对本已在图中。

以下取 $h=h_n$ 和固定 $n\ge n_0$，简写 $W_X=W_{n,X}$、$l_X=l_{n,X}$。上半平面外函数 $O_X$ 满足 $|O_X(E)|^2=W_X(|E|)$，规定其在正虚轴取正值。因 $W_X\asymp_n S_X$，本端[外函数稿的图逼近](outer.md#比较图的包含)逐式适用。特别，乘 $O_X$ 后的正时间测试对稠密于普通未加权时间轴图。若 $\Pi$ 为[能量稿](hardy.md#结论)的正时间 Fourier 投影，$F=O_X f$ 在负轴补零，则

$$
          \langle I_h f,R_X I_h f\rangle
                              \ge \|\Pi F\|^2 .                       \tag{2}
$$

更准确地这是第一块的算子序 $R_X\ge R_h$，其中 $R_h$ 是在该等距像内由压缩 $\Pi$ 搬回的算子，在正交补上取零。等号给 $(R_X-R_h)I_h f=0$。

## 相位

在正实能量上写 $O_X(e^x)=\exp(l_X(x)/2+i\varphi_X(x))$。相位取

$$
       \varphi_X(x)=-\tfrac12
                   \int_0^{\pi/2} (P_y*l_X')(x)\,dy ,
$$

其中 $P_y$ 为[条带概率](outer.md#结论)。确实 $\log O_X(e^{x+iy})$ 的实部为 $P_y*l_X/2$，虚部在中线为零。对 $y$ 积分 Cauchy–Riemann 式即得此式。由 (1) 和概率性，

$$
       \boxed{\qquad
      -\pi/4<-\pi d_+/4\le\varphi_X(x)
                 \le-\pi d_-/4<0 .\qquad}                          \tag{3}
$$

相位及其一阶导数有统一界，在紧段随切线连续。换元 $W_{\sigma_t X}(E)=W_X(e^{-t}E)/(e^t G_X(e^t))$ 只改变对数谱的平移及常数，故 $\varphi_{\sigma_t X}(x)=\varphi_X(x-t)$。这些结论也直接由相位积分和前两阶导数上盖得到。

## 全部单磁波属于标准部分时

若 $P$ 为标准部分投影，且 $\rho_{\rm s}=\rho_X$，则[能量稿 (1)](hardy.md#结论)给出

$$
  \langle I_h f,(2R_X-1)I_h f\rangle
           =\langle F,(2\Pi-1)F\rangle
                             +2\|[\Pi,N_h]F\|^2 .                    \tag{4}
$$

这里 $N_h$ 为以下能量内函数。能量稿的解析向量 $V(z)$ 中，将 $z^2(1-c^{-2})$ 改为 $h_n(1/c)$，$c=E/m$ 是关于 $\eta$ 的无量纲变量。此时实轴上 $\|V(E)\|^2=W_X(E)$，上半平面内 $\|V(z)\|\le |O_X(z)|$。证明只需在该稿 (2) 的积分中将 $e^{4x}(1-e^{-2t})^2$ 换成 $h_n(e^{-t})^2$，仍用归一后的几何平均。置 $N_h(z)=V(z)/O_X(z)$，有 $\|N_h(E)\|=1$ 几乎处处，故得 (4)。

若 $N_h$ 为常向量，因 $h_n(1/c)>0$ 于 $c>1$，同[能量稿末节](hardy.md#常向量的后果)有 $w(x-t)=W_X(e^x)Q(t)$，从而 $w$ 为纯指数，$G_X(r)=r^{-2d}$。$D$ 的模酉在 $I_h[e^{-rE}]$ 上按 $d$ 伸缩。因角权与该群对易，在 $h_n\ge\epsilon$ 的谱带上去掉角权，再送 $\epsilon\downarrow0$，即得 $e^{itD}\psi_r=e^{dt}\psi_{e^t r}$。单磁波在零空间动量没有质量，所以去带不损失。按 02 [时间轴图末段](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)恢复整场尺度律。
